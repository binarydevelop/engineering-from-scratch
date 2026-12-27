# 08: MMIO — Memory-Mapped I/O

## Executive Summary

- Memory-Mapped I/O (MMIO) is an architectural hardware design strategy where the central processing unit (CPU) interacts with external peripheral devices (such as graphics cards, network chips, timers, and storage controllers) using the exact same address space and machine instructions that it uses to interact with standard system RAM.
Instead of creating a dedicated communication protocol for hardware, MMIO treats peripheral hardware control units simply as specialized memory locations.

### Architectural Layout and the System Bus

In an MMIO-based system, the total addressable space of the CPU is shared between system RAM and device peripherals.
```
[ CPU ]
   │
   ▼ (Addresses & Data)
[ System Bus / Interconnect ] 
   │
   ├──► [ Address Decoder ]
   │         │
   │         ├───► Range 0x00000000 - 0x7FFFFFFF ──► [ System RAM ]
   │         │
   │         └───► Range 0x80000000 - 0xFFFFFFFF ──► [ Hardware Peripherals ]
   │                                                       │
   │                                                       ├──► GPU Framebuffer
   │                                                       └──► Network Card (NIC)
```

1. The Transaction: The CPU executes a standard memory instruction, such as STR (Store) or LDR (Load) in ARM, or MOV (Move) in x86, targeted at a specific physical address.
2. The Interconnect Routing: The transaction enters the system bus (interconnect). An Address Decoder evaluates the target address against a hardwired routing table.
3. The Divergence: If the address falls within the range assigned to physical RAM, it routes to the memory controller. If the address falls within a designated MMIO range, the bus switches trip, bypassing the RAM modules entirely and routing the electrical signals straight to the target hardware controller.

### Hardware Interface: Device Registers

Peripherals expose their internal settings and capabilities to the CPU by mapping their internal registers to specific addresses in the MMIO range:
- Control Registers (Write-Only/Read-Write): The CPU writes data here to change device states or trigger actions (e.g., setting a bit to "1" to spin up a disk drive or blink an LED).
-  Status Registers (Read-Only): The CPU reads this address to check the device's condition (e.g., checking if a network card has finished downloading a packet, or if a buffer is full).
-  Data Input/Output Registers: The actual data payload pipeline. The CPU writes data here to be transmitted out of the computer, or reads data here that the peripheral collected from the outside world.

### Technical Comparison: MMIO vs. PMIO

Processor architectures generally fall into two camps for handling I/O operations:


| Architectural Metric | Memory-Mapped I/O (MMIO) | Port-Mapped I/O (PMIO / Isolated I/O) |
| :--- | :--- | :--- |
| Address Space Design | Unified: Peripherals and RAM share a single address pool. | Isolated: Peripherals occupy a distinct, separate address space (I/O ports). |
| Instruction Set | Standard memory commands (MOV, LDR, STR, pointers). | Explicit, specialized I/O commands (IN, OUT in x86). |
| Address Bus Impact | Steals RAM space: Reserving addresses for devices reduces maximum treatable RAM capacity. | No RAM impact: The full memory map remains available strictly for system RAM. |
| CPU Complexity | Simple. The CPU core does not require dedicated I/O pins or internal execution logic. | High. The CPU must maintain distinct control lines and internal logic for I/O cycles. |
| Dominant Ecosystems | ARM, RISC-V, MIPS, Apple Silicon, modern PCI Express (PCIe) devices. | Legacy x86 (Intel/AMD) internal PC architecture (e.g., old serial ports, PS/2). |



### Critical Engineering Challenges in MMIO


1. CPU Cache Invalidation (The Volatility Problem)

CPUs rely heavily on high-speed caches (L1, L2, L3) to avoid slow trips to physical memory. If the CPU reads an address once, it normally saves a copy in the cache.
-  The Hazard: Hardware registers are highly dynamic. A status register tracking incoming data changes on its own without the CPU's intervention. If the CPU reads the cached version, it will read stale, incorrect data.
-  The Fix: Operating systems and hardware firmware must configure the Memory Management Unit ([MMU](../../../notes/GLOSSARY.md#mmu-memory-management-unit)) to mark all MMIO address windows as Uncacheable and Volatile. This forces the CPU to physically poll the device every single time.

2. Instruction Reordering (Side-Effects)

Modern superscalar processors routinely reorder instructions to maximize efficiency (Out-of-Order Execution). While this works safely for software data, it breaks hardware logic. For example, if a CPU reorders instructions so that it writes to a Data Register after it trips the Control Register to send the data, the device will transmit garbage.
-  The Fix: Programmers must insert Memory Barriers or Fences (e.g., DMB/DSB in ARM, MFENCE in x86) into the code to force the CPU to finish its MMIO writes in exact sequential order.

3. The 32-Bit Address Barrier (The "3.5GB Limit")

On 32-bit computing architectures, the processor can only address a maximum of 2³² bytes (4 GB) of space.
-  If a system contains a powerful graphics card with 1 GB of onboard video memory, that 1 GB must be mapped into the 4 GB pool.
-  Consequently, the OS can only address 3 GB of standard system RAM, even if you physically installed a 4 GB RAM stick. This design hurdle was a primary catalyst for the industry's rapid shift to 64-bit computing architectures.
