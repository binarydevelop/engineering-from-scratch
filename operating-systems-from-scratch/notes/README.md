# Operating Systems From Scratch: Master Engineering Notes

> **"Understand it. Build it. Measure it. Break it. Debug it. Scale it. Secure it. Operate it. Ship it."**

All detailed engineering notes are maintained directly inside their respective phase directories:

## 📑 Phase Notes Index

### Phase 01: What is an Operating System
* **Study guide (order + why)**: [`phases/01-what-is-an-operating-system/notes/README.md`](../phases/01-what-is-an-operating-system/notes/README.md)
* **Notes, in study order**:
  1. [`01-what-is-an-operating-system.md`](../phases/01-what-is-an-operating-system/notes/01-what-is-an-operating-system.md) — The big picture: 3 illusions, OS as referee, rings + syscalls
  2. [`02-cpu-architectures-arm64-vs-x86_64.md`](../phases/01-what-is-an-operating-system/notes/02-cpu-architectures-arm64-vs-x86_64.md) — ISA, registers, 64-bit, CISC vs RISC
  3. [`03-protection-rings.md`](../phases/01-what-is-an-operating-system/notes/03-protection-rings.md) — Ring 0/3, EL0/EL1 (thin — rewrite)
  4. [`04-firmware-and-boot.md`](../phases/01-what-is-an-operating-system/notes/04-firmware-and-boot.md) — UEFI/BIOS before the kernel (thin — rewrite)
  5. [`05-virtual-memory-and-page-tables.md`](../phases/01-what-is-an-operating-system/notes/05-virtual-memory-and-page-tables.md) — Pages/frames, page tables, MMU/TLB, page faults
  6. [`06-what-is-the-kernel-actually.md`](../phases/01-what-is-an-operating-system/notes/06-what-is-the-kernel-actually.md) — Kernel binary, boot to EL1, higher-half split, subsystems
  7. [`07-preemption-timer-interrupts-and-scheduling.md`](../phases/01-what-is-an-operating-system/notes/07-preemption-timer-interrupts-and-scheduling.md) — Timer IRQ, context switch, scheduler
  8. [`08-mmio-memory-mapped-io.md`](../phases/01-what-is-an-operating-system/notes/08-mmio-memory-mapped-io.md) — Devices through memory addresses
  9. [`09-deep-dive-resource-arbitration-and-boundaries.md`](../phases/01-what-is-an-operating-system/notes/09-deep-dive-resource-arbitration-and-boundaries.md) — Synthesis + interview questions (read last)

Glossary: [GLOSSARY.md](GLOSSARY.md)
