# Glossary — Operating Systems From Scratch

Each entry: **plain-language meaning** first, then a short technical *note*.
Notes link here on the first use of each term; to add a term, add a `### Term` heading and link it from the note that introduced it.
Rule: every new term used in a note or in chat gets an entry here.

### Buddy allocator
The kernel's bookkeeping for which pieces of physical RAM are free.

*Note:* Linux keeps free frames in lists grouped by size (1, 2, 4, 8… frames). When a block is freed, it gets merged back with its neighbouring "buddy" block. Page faults take frames from here.

### Context switch
The core stops running one thread and starts running another.

*Note:* the kernel saves the first thread's registers into its record (`task_struct`) and loads the next thread's registers.

### Cooperative multitasking
Each program has to give up the CPU by itself.

*Note:* one program that never gives it up freezes the whole system. Old Mac OS and Windows 3.1 worked this way.

### EEVDF
The algorithm Linux uses to decide which thread runs next.

*Note:* stands for Earliest Eligible Virtual Deadline First. It has been the default since Linux 6.6 and replaced CFS.

### ELR_EL1 / SPSR_EL1
Two CPU registers that hold "where was I?" when the kernel takes over.

*Note:* on ARM64, ELR_EL1 holds the interrupted instruction address and SPSR_EL1 holds the CPU state flags. The `eret` instruction restores both.

### Exception level (EL0–EL3)
ARM64's privilege levels; a higher number means more power.

*Note:* EL0 is user programs and EL1 is the kernel; EL2 is the hypervisor and EL3 is firmware. x86 has the same idea under the name "rings" (ring 3 = user, ring 0 = kernel).

### Frame (physical frame)
One fixed-size slot of real RAM.

*Note:* frames are 4 KB on most Linux PCs and 16 KB on Apple Silicon Macs (check with `pagesize`). A virtual page gets mapped onto a frame.

### Interrupt (IRQ)
A hardware signal that makes the CPU drop what it's doing and run kernel code.

*Note:* the CPU jumps to a handler the kernel registered earlier, through the vector table (`VBAR_EL1` on ARM64).

### Involuntary context switch
The kernel took the CPU away from the thread.

*Note:* for example, its time slice ran out.

### MMU (Memory Management Unit)
The hardware inside the CPU that turns every address a program uses into a real RAM address.

*Note:* it walks the page table that the kernel set up. If there's no valid entry, it raises a page fault.

### mm_struct
The Linux kernel's record of one process's whole memory.

*Note:* it holds the list of VMAs and a pointer to the top of the page table (`pgd`). Threads of the same process share one `mm_struct`.

### Page
One fixed-size chunk of *virtual* (pretend) address space, the same size as a frame.

*Note:* the page table maps pages to frames.

### Page fault
The CPU telling the kernel "this address has no RAM behind it yet."

*Note:* the kernel checks the VMAs. If the address is valid, it maps a frame and retries the instruction. If not, the process gets `SIGSEGV`.

### Page table
A lookup table kept by the kernel, one per process: virtual page → physical frame, plus permission bits.

*Note:* the program can't see or change it. On ARM64 the register `TTBR0_EL1` points to the current process's table, and the kernel switches it on every context switch.

### Preemptive multitasking
The OS forcibly takes the CPU back from programs on a schedule.

*Note:* a hardware timer interrupt fires regularly, so the kernel always gets control back.

### Program counter (PC)
The CPU register holding the address of the next instruction to run.

### PTE (Page Table Entry)
One row in a page table, describing one page.

*Note:* it holds the frame number plus flags: present/valid, writable, user-accessible, executable, accessed, dirty.

### pt_regs
The Linux struct where a thread's registers are saved when it enters the kernel.

*Note:* it lives on that thread's kernel stack.

### Register
A tiny, very fast storage slot inside a CPU core.

*Note:* ARM64 has 31 general-purpose registers (x0–x30), plus special ones like PC and SP (the stack pointer).

### RSS (Resident Set Size)
How much real RAM a process is using right now.

*Note:* it counts only frames actually mapped. Memory that was reserved but never touched doesn't count. See it with `ps -o rss`; the value is in KB.

### SIGSEGV (segfault)
The signal the kernel sends a process that touched memory it isn't allowed to.

*Note:* by default the process is killed. Try it: `phases/01-what-is-an-operating-system/notes/code/01_segfault_trap.c`.

### task_struct
The Linux kernel's record for one thread.

*Note:* it holds the thread's state, saved registers, scheduling data, and a pointer to its `mm_struct`.

### Timer interrupt (tick)
A regular "alarm" from a per-core hardware timer that hands control to the kernel.

*Note:* each tick gives the scheduler a chance to switch threads (`sched_tick()` in Linux).

### TTBR0_EL1
The ARM64 register that tells the MMU where the current process's page table is.

*Note:* only EL1 (the kernel) can write it. x86's equivalent is `CR3`.

### VMA (Virtual Memory Area)
The kernel's note saying "addresses X to Y are valid for this process, with these permissions."

*Note:* `mmap`/`malloc` create VMAs immediately, but frames are only added on first touch, through a page fault. Linux struct: `vm_area_struct`. On Linux, see a process's VMAs with `cat /proc/<pid>/maps`.

### Voluntary context switch
The thread gave up the CPU by itself.

*Note:* for example, it was waiting on I/O, called `sleep`, or yielded.
