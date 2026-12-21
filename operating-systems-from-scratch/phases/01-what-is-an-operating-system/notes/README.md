# Phase 01: What Is an Operating System — Notes (study in this order)

Notes are numbered in **dependency order**: each one only uses ideas from the notes above it.
Read top to bottom; do the hands-on code where listed.

| # | Note | Needs first | What you get | Hands-on |
|---|---|---|---|---|
| 01 | [What is an Operating System?](01-what-is-an-operating-system.md) | — | The big picture: life without an OS, the 3 illusions (CPU, memory, files), the OS as referee, rings + syscalls in brief | [`01_segfault_trap.c`](code/01_segfault_trap.c) |
| 02 | [CPU Architectures: ARM64 vs x86_64](02-cpu-architectures-arm64-vs-x86_64.md) | 01 | What a CPU actually executes: ISA, registers, 64-bit, CISC vs RISC, memory ordering | — |
| 03 | [Protection Rings (Privilege Levels)](03-protection-rings.md) | 02 | Ring 0/3, EL0/EL1, why some instructions are forbidden to apps — the hardware basis of *every* later note | — |
| 04 | [Firmware & Boot](04-firmware-and-boot.md) | 03 | What runs before the kernel (UEFI/BIOS, ring −2/−3), how control is handed over | — |
| 05 | [Virtual Memory & Page Tables](05-virtual-memory-and-page-tables.md) | 02, 03 | Pages vs frames, page tables, MMU/TLB, page faults — how each process gets private memory | [`05_virtual_memory_probe.c`](code/05_virtual_memory_probe.c) |
| 06 | [What is the Kernel Actually?](06-what-is-the-kernel-actually.md) | 03, 04, 05 | Kernel binary on disk, boot to EL1, higher-half memory split (needs 05), 5 subsystems, idle loop | [`06_kernel_mach_query.c`](code/06_kernel_mach_query.c) |
| 07 | [Preemption: Timer Interrupts & Context Switches](07-preemption-timer-interrupts-and-scheduling.md) | 03, 06 | How the OS takes the CPU back from `while(1){}`: timer IRQ → kernel entry → scheduler → context switch | [`07_spin.c`](code/07_spin.c) |
| 08 | [MMIO — Memory-Mapped I/O](08-mmio-memory-mapped-io.md) | 05, 06 | How the CPU talks to devices (NIC, disk, timer) through memory addresses | — |
| 09 | [Deep-Dive: Resource Arbitration & Failure Modes](09-deep-dive-resource-arbitration-and-boundaries.md) | all | Synthesis: how CPU/memory/disk/network are multiplexed + interview questions. **Read last, as revision.** | — |

## Why this order
1. **01** gives the map; everything else zooms into one part of it.
2. **02 → 03**: you can't understand privilege until you know what a CPU executes, and every later mechanism (page faults, syscalls, interrupts) is "the CPU switching privilege level".
3. **04 → 05 → 06**: the kernel note (06) talks about boot (needs 04) and the kernel's place in virtual memory (needs 05).
4. **07** needs rings (03) and the kernel's role (06).
5. **08** is about devices; it needs addresses (05) and drivers in the kernel (06).
6. **09** ties all resources together — best as a closing review.

## Status
- ⚠️ **03 (protection rings)** and **04 (firmware & boot)** are thin — pasted summaries without mechanism, build, or observations. Rewrite them properly when you reach them.
- 07 has an empty "What I observed" section — fill in after running `spin`.

Glossary for the whole course: [../../../notes/GLOSSARY.md](../../../notes/GLOSSARY.md)
