# 07: Preemption — How the OS Takes the CPU Back (Timer Interrupts, Context Switches, the Scheduler)

> **One line:** a user program cannot keep the CPU, because a hardware [timer interrupts](../../../notes/GLOSSARY.md#timer-interrupt-tick) it every few milliseconds and the kernel decides — not the program — who runs next.

Related notes: [01 — privilege rings & syscalls](01-what-is-an-operating-system.md) · [03 — protection rings](03-protection-rings.md) · [05 — virtual memory](05-virtual-memory-and-page-tables.md) · [06 — the kernel](06-what-is-the-kernel-actually.md)

---

## 1. Problem

Several programs share a small number of CPU cores. What stops one program from running forever and starving everything else?

Concrete failure: a program runs `while (1) { }`. It never calls the OS, never waits for anything, never "gives up" the CPU. If nothing outside the program can [interrupt](../../../notes/GLOSSARY.md#interrupt-irq) it, every other program on that core waits forever.

**My prediction (2026-12-21):** "The running program will consume all the resources — CPU, memory, everything — and everything else has to wait."

**Verdict:**
- ✅ Correct for a machine with **no OS**, and for old **cooperative** OSes (Windows 3.1, classic Mac OS ≤ 9) — those really froze this way.
- ❌ Wrong for a modern **preemptive** OS (Linux, macOS, Windows NT+): the loop gets at most 100% of **one core**, other programs keep running.
- ❌ "Memory" is wrong: an empty loop allocates nothing; its memory ([RSS](../../../notes/GLOSSARY.md#rss-resident-set-size)) stays flat. A spin loop is a **CPU-only** hog.

---

## 2. Prerequisites (terms this topic silently assumes)

| Term | Meaning |
|---|---|
| **Core** | One independent instruction-executing unit. A 10-core chip can truly run 10 instruction streams at the same instant. |
| **[Register](../../../notes/GLOSSARY.md#register)** | A tiny, ultra-fast storage slot *inside* the core (ARM64 has 31 general-purpose ones: `x0`–`x30`, plus `sp`, `pc`, `pstate`). Whatever a program is "in the middle of" lives in registers. |
| **[Program counter](../../../notes/GLOSSARY.md#program-counter-pc) (PC)** | The register holding the address of the next instruction to execute. "Where the program is." |
| **Privilege level** | The CPU's current mode. ARM64: **[EL0](../../../notes/GLOSSARY.md#exception-level-el0el3)** = user programs, **EL1** = kernel, EL2 = hypervisor, EL3 = firmware. x86: ring 3 = user, ring 0 = kernel. Some instructions only work at EL1/ring 0. |
| **Interrupt** | A hardware signal that forces the core to stop the current instruction stream and jump to a handler the kernel registered in advance. The running program has no say. |
| **Process / thread** | A thread = one stream of execution (its own registers + stack). A process = one or more threads + an address space. The scheduler schedules *threads*. |

---

## 3. First principles — building it up

### Step 1: Without help, a core just keeps going
A core does one thing forever: fetch the instruction at `PC`, execute it, advance `PC`. `while(1){}` compiles to a single branch instruction that jumps to itself (`b .` on ARM64, `jmp .` on x86). The core will execute it billions of times per second until something external intervenes.

### Step 2: Cooperative multitasking — trust the program (fails)
Early systems asked programs to call `yield()` now and then to hand the CPU back. One buggy or greedy program that never yields → whole machine frozen. That is exactly my prediction above.

### Step 3: The hardware timer — an external alarm clock
Every core has a **programmable timer** wired to the interrupt system:
- ARM64: the **Generic Timer** (registers `CNTV_TVAL_EL0`, `CNTV_CTL_EL0`), delivered through the **GIC** (Generic Interrupt Controller).
- x86: the **Local APIC timer**.

At boot, the kernel (running at EL1) programs it: "interrupt me in N microseconds." Linux's driver: `drivers/clocksource/arm_arch_timer.c`.

### Step 4: Why the program can't switch the alarm off
To ignore interrupts a program would need to mask them:
- ARM64: set the `I` bit in `PSTATE.DAIF` (`msr daifset, #2`). At EL0 this is not permitted (Linux keeps `SCTLR_EL1.UMA = 0`), so the CPU raises an exception instead.
- x86: `cli` at ring 3 → **#GP (general protection fault)**.
Reprogramming the timer's EL1 registers is likewise forbidden at EL0. **Hardware**, not politeness, enforces it. This is the whole point of privilege levels.

### Step 5: What the CPU does when the timer fires (in hardware, no software yet)
On ARM64, when an IRQ arrives while `spin` is executing at EL0:
1. Saves the interrupted `PC` into [`ELR_EL1`](../../../notes/GLOSSARY.md#elr_el1--spsr_el1) (Exception Link Register).
2. Saves `PSTATE` (flags + current EL) into `SPSR_EL1`.
3. Switches to EL1 and masks further IRQs.
4. Jumps to `VBAR_EL1 + offset` — the kernel's **exception vector table** (Linux: `vectors` in `arch/arm64/kernel/entry.S`), entry "IRQ from lower EL, AArch64" → `el0t_64_irq`.

(x86 equivalent: CPU loads the kernel stack from the TSS, pushes `SS, RSP, RFLAGS, CS, RIP`, jumps through the IDT.)

### Step 6: Kernel entry — save the rest of the registers
The handler's first job (`kernel_entry` macro in `entry.S`) is to store `x0`–`x30`, `sp_el0`, `ELR_EL1`, `SPSR_EL1` into a **[`struct pt_regs`](../../../notes/GLOSSARY.md#pt_regs)** on that thread's **kernel stack**. Now `spin`'s entire CPU state is frozen in memory. It does not know it was stopped.

### Step 7: The tick — does someone else deserve the core?
The timer handler calls the scheduler's tick (`sched_tick()`, called `scheduler_tick()` before Linux 6.10, in `kernel/sched/core.c`). The fair scheduler (**[EEVDF](../../../notes/GLOSSARY.md#eevdf)** since Linux 6.6; **CFS** before) updates how much CPU time `spin` has consumed (its *virtual runtime*). If `spin` has used its slice (default `base_slice` 0.75 ms, scaled by CPU count — a few ms) and another thread is runnable, it sets the flag **`TIF_NEED_RESCHED`** on `spin`.

### Step 8: Context switch
On the way back to user mode the kernel checks that flag (`exit_to_user_mode` path). Set → it calls `schedule()` → `__schedule()` → `context_switch()`:
1. Switch address space (page-table base register [`TTBR0_EL1`](../../../notes/GLOSSARY.md#ttbr0_el1)) if the next thread is in another process.
2. `__switch_to()` (`arch/arm64/kernel/process.c`) → `cpu_switch_to` (`entry.S`): store `spin`'s callee-saved registers + kernel stack pointer into its **[`task_struct`](../../../notes/GLOSSARY.md#task_struct)**, load the next thread's.
3. Return from exception with `eret`: restores `PC` from `ELR_EL1` and `PSTATE` from `SPSR_EL1` — of the **other** thread. It resumes mid-instruction-stream exactly where it was paused.

Later, `spin` gets picked again, its registers are reloaded, and it continues the loop as if nothing happened.

### Step 9: Consequences
- A single-threaded spin shows **~100% CPU** (100% of one core), never 800% on an 8-core box.
- With N cores, you need **N** spinners to make the machine feel slow — and even then everything still runs, just slower, because the timer keeps slicing.
- Each forced switch is an **involuntary (non-voluntary) [context switch](../../../notes/GLOSSARY.md#context-switch)**. A thread that blocks (e.g. `read()` waiting for the network) makes a **voluntary** one.

---

## 4. Mental model

```text
 time ──────────────────────────────────────────────────────────────────▶

 core 0   [ spin (EL0) ][K][ bash (EL0) ][K][ spin (EL0) ][K][ top (EL0) ]...
                        ▲               ▲               ▲
                 timer IRQ        timer IRQ        timer IRQ
                 (~ms apart)

 [K] = kernel at EL1:
   1. hardware: PC→ELR_EL1, PSTATE→SPSR_EL1, jump to vector table
   2. kernel_entry: x0..x30 → pt_regs (kernel stack)
   3. sched_tick(): spin used its slice? → set TIF_NEED_RESCHED
   4. schedule() → context_switch(): save spin's regs in task_struct,
      load next thread's regs, switch TTBR0 if other process
   5. eret → next thread resumes at EL0
```

```text
 Cooperative (no timer preemption)        Preemptive (timer IRQ)
 ─────────────────────────────────        ─────────────────────────
 [ spin spin spin spin spin spin ...  ]   [spin][bash][spin][top][spin]
   everything else waits forever            everyone gets slices
```

---

## 5. What I built

`code/07_spin.c` — runs on macOS directly (no Docker needed).

```c
#include <stdio.h>    // gives us printf (print text to the terminal)
#include <unistd.h>   // gives us getpid (ask the OS: what is my process id?)

int main(void) {                        // the OS starts every C program at main()
    printf("my pid: %d\n", getpid());   // %d is replaced by the number getpid() returns; \n = newline
    while (1) { }                       // 1 means "true" → loop forever, doing nothing
}
```

C basics used here:
- `#include <...>` pulls in declarations from the system so we can call library functions.
- `int main(void)` — a function named `main`, takes no input, returns an integer exit code.
- `{ }` — a block; an empty block means "do nothing".
- `;` ends a statement.

**How to run (macOS Terminal):**
```bash
mkdir -p ~/oslab && cd ~/oslab     # make a scratch folder and enter it
nano spin.c                        # type the code; Ctrl+O, Enter to save; Ctrl+X to exit
cc spin.c -o spin                  # compile: C source text → machine-code executable named "spin"
./spin &                           # run it in the background (&) so the prompt comes back; note the pid
```

---

## 6. Run, measure, break

| Step | Command (macOS) | What to look at |
|---|---|---|
| CPU share & memory | `ps -o pid,%cpu,rss,command -p <pid>` (repeat 2–3×) | `%cpu` ≈ 100 (one core). `rss` (KB) should stay constant. |
| Cores available | `sysctl -n hw.ncpu` | N cores |
| Context switches | `top -l 2 -pid <pid> -stats pid,command,cpu,csw` | `CSW` keeps rising even though `spin` never calls the OS → those are **forced** switches. |
| Kernel tick rate (legacy BSD clock) | `sysctl kern.clockrate` | `hz` value |
| Saturate the machine | start N more `./spin &` | Does the Mac stay responsive? |
| Clean up | `pkill spin` | kills every process named `spin` |

**Linux equivalents (for later, in the lab container):**
```bash
grep ctxt /proc/<pid>/status           # voluntary_ctxt_switches vs nonvoluntary_ctxt_switches
grep -i -E 'arch_timer|LOC' /proc/interrupts   # timer interrupts per CPU, rising every second
grep 'CONFIG_HZ=' /boot/config-$(uname -r)     # tick frequency the kernel was built with (on a real host)
taskset -c 0 ./spin & taskset -c 0 ./spin &    # pin two spinners to ONE core → each gets ~50%
```

**Predict before running:** pinning two spinners to one core → each shows ~50% `%cpu`, and `nonvoluntary_ctxt_switches` climbs fast.

---

## 7. What I observed

> _Fill in after running — my real numbers._

- `%cpu` of one spinner: …
- `rss` over time: …
- `hw.ncpu`: …
- `CSW` growth: …
- Mac responsiveness with N spinners: …
- What surprised me: …

---

## 8. Real-system mapping

| Concept | Linux | macOS (XNU) |
|---|---|---|
| Timer hardware | ARM Generic Timer / x86 LAPIC timer | same hardware |
| Exception vectors | `arch/arm64/kernel/entry.S` (`vectors`) | `osfmk/arm64/` |
| Saved user registers | `struct pt_regs` | `arm_saved_state` |
| Per-thread record | `struct task_struct` (`include/linux/sched.h`) | `struct thread` (Mach) |
| Scheduler | EEVDF (6.6+), `kernel/sched/fair.c` | Mach scheduler, priority-decay + quantum |
| Tick handler | `sched_tick()` | `thread_quantum_expire` |
| Switch code | `context_switch()` → `__switch_to()` → `cpu_switch_to` | `machine_switch_context` |
| Idle cores | tickless idle (`CONFIG_NO_HZ_IDLE`) stops the tick | timer coalescing |

---

## 9. Why it matters in production / interviews

- **"Why is CPU at 100% but the box is fine?"** — `%CPU` is per core. 100% = one core busy. Check load average vs core count.
- **High `nonvoluntary_ctxt_switches`** → threads are being preempted: CPU contention, too many busy threads, or a container hitting its CPU quota (cgroup CPU throttling — a later lesson).
- **Busy-waiting** (spinning while waiting for something) wastes a whole core; real code blocks (`epoll`, futex, `sleep`) so it makes voluntary switches and frees the CPU.
- **Context switches cost** ~1–several µs directly plus cache/TLB pollution — why thread-per-request servers with thousands of threads degrade, and why event loops exist.
- **Interview question:** *Voluntary vs [involuntary context switch](../../../notes/GLOSSARY.md#involuntary-context-switch)?* Voluntary = thread blocked/yielded itself. Involuntary = timer tick + scheduler preempted it.
- **Interview question:** *How can the OS stop an infinite loop if the loop never calls the OS?* Timer interrupt → hardware forces entry into the kernel → scheduler → context switch. User mode can't mask interrupts.

---

## 10. Gotchas

- Preemption needs the **timer interrupt + privilege levels together**: a timer that user code could disable would be useless.
- The kernel itself can be non-preemptible in places (`CONFIG_PREEMPT_NONE` vs `PREEMPT_VOLUNTARY` vs `PREEMPT`) — that's about preempting *kernel* code, not user code. User code is always preemptible.
- Real-time scheduling classes (`SCHED_FIFO`) *can* starve others — a spinner at RT priority on one core can hang that core. Linux keeps a safety valve (`sched_rt_runtime_us`, 95% by default).
- On a laptop, an idle core may not tick at all (tickless) — the timer is programmed only when there is work to slice.

---

## 11. Questions I still have

- …
