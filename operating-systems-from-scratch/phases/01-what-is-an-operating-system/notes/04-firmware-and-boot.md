# 04: Firmware & Boot

Firmware is specialized software permanently programmed into a hardware device's non-volatile memory that controls its basic functions and lets it communicate with other components. Unlike regular software that you install and run on an operating system, firmware sits right between the physical hardware and higher-level software, staying intact even when the power is turned off.

How Firmware Works

• Storage: It lives on non-volatile memory chips (like Flash memory or EEPROM) soldered directly onto a device's circuit board.
• Booting Up: When you turn on a computer, the firmware (such as UEFI or BIOS) wakes up first, checks that hardware components like RAM and storage are working, and then loads the operating system.
• Hardware Translation: On simpler gadgets (like a microwave, TV remote, or keyboard), firmware is the entire operating system—it reads button presses and directly tells the hardware what to do.

Common Examples

• Computer Motherboard: BIOS or UEFI initializes your PC before Windows, macOS, or Linux starts.
• Smartphones & Tablets: Baseband firmware manages cellular signals, Wi-Fi, and Bluetooth radios independently from iOS or Android.
• Peripherals: Firmware inside a wireless mouse, router, printer, or SSD manages power, data transfer, and device settings.

Firmware vs. Software vs. Drivers


Feature	Firmware	Device Driver	Regular Software
Where it lives	On the hardware chip itself	Inside the operating system	On your hard drive / SSD
Main job	Runs the hardware at its lowest level	Helps the OS talk to the hardware	Performs user tasks (browsing, gaming)
Updates	Rare (flashing updates for bug fixes or security)	Regular (via OS or manufacturer updates)	Frequent

Would you like to know:
• How firmware updates (flashing) work safely
• How firmware relates to Ring -2 / Ring -3 in CPU security
• The difference between BIOS and UEFI
