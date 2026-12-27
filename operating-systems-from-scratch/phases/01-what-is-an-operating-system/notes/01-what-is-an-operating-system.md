# 01: What is an Operating System? (The First-Principles Deconstruction)

> **"An operating system is an illusionist and an arbitrator."**

---

## 1. The Bare-Metal Reality: Life Without an OS

Imagine a computer with **no operating system** (like a raw microcontroller or early 1970s mainframe):

```
┌────────────────────────────────────────────────────────┐
│                   YOUR PROGRAM                         │
│  (Direct access to Physical RAM, Disk, CPU Registers)   │
└───────────────────────────┬────────────────────────────┘
                            │ Raw Memory Addresses (0x0000 to 0xFFFF)
┌───────────────────────────▼────────────────────────────┐
│                    PHYSICAL HARDWARE                   │
│         CPU, RAM Chips, Disk Platters, NIC             │
└────────────────────────────────────────────────────────┘
```

If you run software on bare metal:
1. **No Concurrency**: Only one program runs at a time. If it enters an infinite loop `while(1);`, the physical computer is frozen forever until power-cycled.
2. **No Memory Safety**: Your program accesses raw physical memory addresses (`0x0010_0000`). If Program B starts, whose data is at `0x0010_0000`? They overwrite each other. A single rogue pointer corrupts the entire machine.
3. **No Hardware Abstraction**: To save a byte to disk, you must talk directly to the disk controller via Memory-Mapped I/O ([MMIO](08-mmio-memory-mapped-io.md)), compute cylinder/head/sector geometry, wait for the platter to spin, and handle drive motor timeouts manually.

---

## 2. What an Operating System Actually Is

An Operating System (OS) is not just "a piece of software." It is a **[Kernel](./06-what-is-the-kernel-actually.md) running in privileged hardware mode** that does two fundamental things:

### A. The Three Great Illusions (Virtualization)
The OS creates three software illusions so programmers don't lose their sanity:

| Physical Reality | The OS Illusion | The Abstraction |
|---|---|---|
| 8 CPU cores shared by 500 apps | Every program feels like it has a dedicated CPU running uninterrupted | **The Process & Scheduler** |
| A shared, fragmented stick of physical RAM | Every program thinks it has a private, clean address space from `0x0` to `0x7fff...` | **Virtual Memory & [Page Tables](../../../notes/GLOSSARY.md#page-table)** |
| Raw magnetic platters / NAND flash blocks & Ethernet electrical pulses | Everything is a clean, byte-stream named entity you can `open()`, `read()`, `write()` | **The File System & Sockets (File Descriptors)** |

### B. The Arbitrator (Protection & Resource Management)
When 50 programs run concurrently, they all compete for the CPU, RAM, disk, and network. The OS acts as the supreme court:
* It decides who gets CPU time (Preemptive Scheduling).
* It ensures Process A cannot read or write Process B's memory (Address Isolation).
* It prevents any single program from hogging 100% of memory or network bandwidth (Limits & Quotas).

---

## 3. How the Hardware Enforces It: CPU Privilege Rings

How does the OS stop a user program from simply turning off the scheduler or peeking into another app's memory?

**The CPU itself enforces it at the silicon level.**

Modern CPUs (ARM64 and x86_64) implement **Hardware Privilege Levels**:

```
           ┌──────────────────────────────────────────────┐
           │   User Space (Ring 3 / ARM EL0)              │
           │   - Python, Java, Web Browsers, Databases    │
           │   - CANNOT execute privileged instructions   │
           └──────────────────────┬───────────────────────┘
                                  │ System Call (`svc #0` / `syscall`)
                                  │ OR Hardware Interrupt / Exception
           ┌──────────────────────▼───────────────────────┐
           │   Kernel Space (Ring 0 / ARM EL1)            │
           │   - OS Kernel: Linux, macOS XNU, Windows NT  │
           │   - Has full, unrestricted hardware access   │
           └──────────────────────────────────────────────┘
```

### The Forbidden Instructions
When the CPU is in **User Mode (Ring 3 / [EL0](../../../notes/GLOSSARY.md#exception-level-el0el3))**, the silicon circuits physically reject certain CPU instructions:
* Modifying the Page Table Base [Register](../../../notes/GLOSSARY.md#register) (`CR3` in x86_64, [`TTBR0_EL1`](../../../notes/GLOSSARY.md#ttbr0_el1) in ARM64) -> **Forbidden**.
* Disabling hardware [interrupts](../../../notes/GLOSSARY.md#interrupt-irq) (`cli`) -> **Forbidden**.
* Directly executing I/O port instructions (`in`, `out`) -> **Forbidden**.

If a user program tries to execute any of these, the CPU triggers a **Hardware Fault (Trap)**, halts the user program, and forcibly switches to the kernel's fault handler.

---

## 4. The Gateway: How User Code Crosses into the Kernel

Since user programs are locked in a sandbox, how do they print to the screen, read a file, or open a network connection?

Through the **System Call (Syscall)**:

```mermaid
sequenceDiagram
    participant User as User App (Ring 3 / EL0)
    participant CPU as CPU Silicon Hardware
    participant Kernel as OS Kernel (Ring 0 / EL1)

    User->>User: Prepares args in registers (x0..x7 or rdi..r8)
    User->>CPU: Executes `svc #0` (ARM) or `syscall` (x86)
    Note over CPU: CPU switches privilege bit: EL0 -> EL1.<br/>Saves program counter (PC).<br/>Jumps to Kernel Exception Vector Table.
    CPU->>Kernel: Kernel Dispatcher inspects Syscall Number
    Kernel->>Kernel: Verifies permissions & runs kernel driver
    Kernel->>CPU: Writes return value in x0 / rax
    Kernel->>CPU: Executes `eret` (ARM) or `sysret` (x86)
    Note over CPU: CPU restores privilege bit: EL1 -> EL0.<br/>Restores user PC.
    CPU->>User: User program resumes execution
```

---

## 5. Live Demonstration: Proving the Hardware Enforces the Boundary

What happens when user code attempts to read an unmapped physical address or write to protected memory?
The [MMU](../../../notes/GLOSSARY.md#mmu-memory-management-unit) (Memory Management Unit) rejects the memory cycle and signals a **[Page Fault](../../../notes/GLOSSARY.md#page-fault)** to the CPU, which notifies the kernel, generating a [`SIGSEGV`](../../../notes/GLOSSARY.md#sigsegv-segfault) (Segmentation Fault).

### Concrete C Code: Catching the Memory Trap
```c
#include <stdio.h>
#include <signal.h>
#include <stdlib.h>

void segfault_handler(int sig) {
    printf("[KERNEL SIGNAL] Caught signal %d (SIGSEGV)!\n", sig);
    printf("The CPU MMU caught our attempt to touch protected memory.\n");
    printf("The OS prevented a catastrophic machine crash.\n");
    exit(0);
}

int main(void) {
    signal(SIGSEGV, segfault_handler);

    printf("Attempting to dereference NULL pointer (0x0)...\n");
    int *bad_ptr = NULL;
    
    // The CPU MMU checks the Page Table.
    // Address 0x0 is marked NOT PRESENT / NO PERMISSION.
    // The CPU generates a Page Fault Exception -> Kernel -> SIGSEGV!
    *bad_ptr = 42; 

    return 0;
}
```

---

## 6. Summary: The Super Engineer Mental Model

1. **A program is passive text** (machine code instructions sitting dead on an SSD).
2. **A process is an active organism** (allocated virtual memory, open file descriptor tables, register state, stack, and heap).
3. **The OS is the referee and puppet-master**:
   - It maintains **Process Control Blocks (PCB)** and **Page Tables**.
   - It coordinates hardware [timer interrupts](../../../notes/GLOSSARY.md#timer-interrupt-tick) (typically firing 100 to 1000 times per second) to yank control away from running processes and switch between them (preemption).
4. **Everything you do in backend/distributed engineering is constrained by this layer**:
   - High latency? You are doing too many syscalls or page faults.
   - High memory? Your process still has [physical frames](../../../notes/GLOSSARY.md#frame-physical-frame) mapped ([RSS](../../../notes/GLOSSARY.md#rss-resident-set-size)) — e.g. `free()` kept memory inside malloc's heap instead of returning it to the kernel's free-frame pool (see Q&A below).
   - App crash? The CPU trapped an illegal instruction, address violation, or integer divide-by-zero.


---

## Q&A — questions I asked while reading (2026-12-21)

### Q1. "What's the virtual page table that the process creates?"

**Correction: the process never creates or touches its page table. The kernel does.** Writing the page-table base register (`TTBR0_EL1` / `CR3`) is forbidden at EL0 (see §3), so a process can't even see its own table.

- A **page table** is a data structure in physical RAM, **one per process**, owned by the kernel (Linux: [`mm_struct->pgd`](../../../notes/GLOSSARY.md#mm_struct)). Each entry ([PTE](../../../notes/GLOSSARY.md#pte-page-table-entry)) maps one **virtual page → one physical frame**, plus permission bits (present, writable, user-accessible, executable).
- **Created** by the kernel when the process is born: `fork()` copies the parent's table (copy-on-write); `exec()` throws it away and builds a fresh one.
- **Filled lazily.** `malloc` → `mmap`/`brk` only records a *promise* in a **[VMA](../../../notes/GLOSSARY.md#vma-virtual-memory-area)** (`vm_area_struct`: "addresses X–Y are valid, read/write"). No RAM is used yet. On the **first touch** of a page:
  1. MMU walks the table, finds no valid PTE → **page fault** (CPU traps to EL1).
  2. Kernel checks the VMA: valid address? Then it takes a **free frame**, zeroes it, writes the PTE.
  3. The instruction is retried and succeeds. (Invalid address → `SIGSEGV`.)
- **Used** by the MMU on every memory access (cached in the TLB). On a [context switch](../../../notes/GLOSSARY.md#context-switch) the kernel loads `TTBR0_EL1` with the next process's table → same virtual address, different physical RAM.

```text
 process A  VA 0x4000 ──▶ A's page table ──▶ frame #812  ┐
 process B  VA 0x4000 ──▶ B's page table ──▶ frame #3051 ┤ physical RAM
 not yet touched VA     ──▶ no PTE (only a VMA) ──▶ none  ┘   (page fault on first use)
```

### Q2. "What's the OS page pool?"

Not an official term. What it means: **the kernel's list of free physical frames.**

- Physical RAM is cut into fixed-size **frames** (4 KB on most Linux/x86; **16 KB on Apple Silicon macOS** — `pagesize` prints `16384`). The kernel tracks every frame (Linux: one `struct page` each).
- Free frames sit in the **[buddy allocator](../../../notes/GLOSSARY.md#buddy-allocator)**'s free lists (blocks of 1, 2, 4, … 2^10 contiguous frames). Page faults take frames from here; unmapping gives them back.
- Frames go **back to the pool** only when the kernel unmaps them: `munmap`, `madvise(MADV_DONTNEED)`, the heap shrinking (`brk`), process exit, or the kernel reclaiming cache/swapping.
- **Gotcha (the "high memory" line in §6):** `free()` usually does **not** return memory to the kernel. glibc's malloc keeps freed chunks in its own heap for reuse, so the frames stay mapped and RSS stays high. Only big allocations (≥128 KB, made via `mmap`) are returned immediately.
- "Free" RAM being low is normal: Linux uses idle frames for the **page cache** (file data) and reclaims them on demand. Watch `MemAvailable`, not `MemFree`.

**See it:**

| What | macOS | Linux |
|---|---|---|
| Page size | `pagesize` | `getconf PAGESIZE` |
| Free frames | `vm_stat` → "Pages free" | `grep -E 'MemFree\|MemAvailable' /proc/meminfo` |
| Free lists by block size | — | `cat /proc/buddyinfo` |
| A process's VMAs (promises) | `vmmap <pid>` | `cat /proc/<pid>/maps` |
| Frames actually mapped (RSS) | `ps -o rss -p <pid>` | `grep -E 'Rss\|Pss' /proc/<pid>/smaps_rollup` |

Deeper: [05 — Virtual Memory & Page Tables](05-virtual-memory-and-page-tables.md).
