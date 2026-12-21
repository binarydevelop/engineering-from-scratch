# Glossary — Operating Systems From Scratch

- **Context switch**: saving one thread's registers into its kernel record and loading another's, so the core runs a different thread.
- **Cooperative multitasking**: programs must voluntarily yield the CPU; one non-yielding program freezes the system.
- **EEVDF**: Linux's fair scheduler since 6.6 (Earliest Eligible Virtual Deadline First); replaced CFS.
- **ELR_EL1 / SPSR_EL1**: ARM64 registers where the CPU saves the interrupted PC and processor state when entering EL1.
- **Exception level (EL0–EL3)**: ARM64 privilege levels; EL0 = user programs, EL1 = kernel.
- **Interrupt (IRQ)**: hardware signal that forces the core to stop and jump to a kernel-registered handler.
- **Involuntary context switch**: the scheduler preempted the thread (e.g. its time slice ran out).
- **Preemptive multitasking**: the OS forcibly takes the CPU back using a timer interrupt.
- **Program counter (PC)**: register holding the address of the next instruction.
- **pt_regs**: Linux struct on the kernel stack holding a thread's saved user registers.
- **Register**: tiny storage slot inside a CPU core holding the values a program is working on.
- **task_struct**: Linux's per-thread record (state, saved registers, scheduling data).
- **Timer interrupt (tick)**: periodic IRQ from a per-core hardware timer that lets the scheduler run.
- **Voluntary context switch**: the thread gave up the CPU itself (blocked on I/O, sleep, yield).
