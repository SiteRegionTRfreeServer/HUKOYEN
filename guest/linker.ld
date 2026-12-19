ENTRY(_start)
SECTIONS {
    . = 0x40080000;
    .text : ALIGN(16) { KEEP(*(.text.boot)) *(.text*) }
    .rodata : ALIGN(16) { *(.rodata*) }
    .data : ALIGN(16) { *(.data*) }
    .bss (NOLOAD) : ALIGN(16) { *(.bss*) *(COMMON) }
    . = ALIGN(16);
    . += 0x10000;
    __stack_top = .;
}
