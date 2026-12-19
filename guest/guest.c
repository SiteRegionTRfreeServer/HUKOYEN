#include <stdint.h>
#define UART0_BASE 0x09000000UL
#define UART_DR (*(volatile uint32_t *)(UART0_BASE + 0x00))
#define UART_FR (*(volatile uint32_t *)(UART0_BASE + 0x18))
#define UART_IBRD (*(volatile uint32_t *)(UART0_BASE + 0x24))
#define UART_FBRD (*(volatile uint32_t *)(UART0_BASE + 0x28))
#define UART_LCR_H (*(volatile uint32_t *)(UART0_BASE + 0x2c))
#define UART_CR (*(volatile uint32_t *)(UART0_BASE + 0x30))
static void uart_init(void) {
    UART_CR = 0; UART_IBRD = 13; UART_FBRD = 1;
    UART_LCR_H = 0x70; UART_CR = 0x301;
}
static void uart_putc(char c) {
    while ((UART_FR & (1u << 5)) != 0) { }
    UART_DR = (uint32_t)c;
}
static void uart_puts(const char *s) {
    while (*s) { if (*s == '\n') uart_putc('\r'); uart_putc(*s++); }
}
void guest_main(void) {
    uart_init();
    uart_puts("HUKOYEN ARM64 GUEST BOOT OK\n");
    uart_puts("Board: QEMU virt / generic ARM virtual platform\n");
    uart_puts("CPU: AArch64 guest code executed; not a T239 model\n");
    uart_puts("Horizon OS: not loaded; synthetic guest only\n");
}
