.section .text.boot
.global _start
.type _start, %function
_start:
    ldr x0, =__stack_top
    mov sp, x0
    bl guest_main
1:  wfe
    b 1b
.size _start, . - _start
