# 03: Protection Rings (Privilege Levels)

CPU rings (also called protection rings or privilege rings) are hardware-enforced layers of access control inside a processor that separate critical system code from everyday applications. They protect system stability and security by restricting what instructions and memory different programs can access. 
On x86/x86-64 CPUs, there are four main rings numbered 0 to 3, where Ring 0 has the highest privilege and Ring 3 has the lowest.

## Main Protection Rings

* Ring 0 (Kernel Mode): The highest privilege level. The operating system kernel runs here with direct access to hardware, memory management, and privileged CPU instructions. 
* Ring 1 & Ring 2: Intermediate privilege levels originally designed for device drivers and system services. Most modern operating systems (like Windows and Linux) do not use them, a simple two-level model improves portability and avoids complexity. 
* Ring 3 (User Mode): The lowest privilege level. Everyday applications—such as web browsers, media players, and editors—run here. They cannot touch hardware directly and must ask the kernel via system calls.

## Informal "Negative" Rings
In virtualization and low-level firmware discussions, engineers also use informal terms for layers with even broader control than Ring 0:

* Ring -1: Hypervisors that manage virtual machines and guest operating systems.
* Ring -2 / Ring -3: Low-level firmware and management engines (such as System Management Mode or Intel Management Engine) that operate below the OS. 

## Usage Examples & Synonyms

* Common synonyms: Protection rings, privilege rings, privilege levels, protection domains. [1, 2, 9] 
* Everyday usage example: When a browser in Ring 3 needs to save a file or send network data, it makes a system call to the OS kernel in Ring 0, which checks permissions and talks to the storage or network hardware. If a Ring 3 app crashes, the OS isolates the failure instead of taking down the whole system. [5, 7, 8] 
* Virtualization example: A hypervisor in Ring -1 lets multiple virtual machines run their own kernels in Ring 0 while intercepting sensitive hardware instructions to keep virtual machines isolated. [5, 8] 

You can read more technical details on [Protection Ring](https://www.geeksforgeeks.org/computer-networks/protection-ring/). [9] 

[1] [https://en.wikipedia.org](https://en.wikipedia.org/wiki/Protection_ring)
[2] [https://www.unosecur.com](https://www.unosecur.com/glossary/privilege-rings-privilegierungsringe)
[3] [https://www.tutorialspoint.com](https://www.tutorialspoint.com/article/protection-ring)
[4] [https://www.youtube.com](https://www.youtube.com/watch?v=RTaRAYT6wOE)
[5] [https://medium.com](https://medium.com/@leoyeh.me/understanding-ring-0-to-ring-3-the-hidden-layers-of-virtualization-d10e0fe5a798)
[6] [https://stackoverflow.com](https://stackoverflow.com/questions/6710040/cpu-privilege-rings-why-rings-1-and-2-arent-used)
[7] [https://avlmp2003.medium.com](https://avlmp2003.medium.com/linux-kernel-protection-rings-from-ring-0-to-ring-3-ec9cb3323352)
[8] [https://www.youtube.com](https://www.youtube.com/watch?v=aaxgBtlNE80&t=176)
[9] [https://www.geeksforgeeks.org](https://www.geeksforgeeks.org/computer-networks/protection-ring/)
