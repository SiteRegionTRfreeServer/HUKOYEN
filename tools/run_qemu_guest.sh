#!/usr/bin/env bash
set -euo pipefail

# Resolve the repository root from this script's actual location.
SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
ROOT="$(cd -- "$SCRIPT_DIR/.." && pwd)"
BUILD_DIR="${BUILD_DIR:-$ROOT/build/qemu-guest}"
mkdir -p "$BUILD_DIR"

for tool in aarch64-linux-gnu-gcc qemu-system-aarch64 timeout; do
    if ! command -v "$tool" >/dev/null 2>&1; then
        echo "Missing required tool: $tool" >&2
        exit 2
    fi
done

aarch64-linux-gnu-gcc -c "$ROOT/guest/start.S" \
    -o "$BUILD_DIR/start.o" -march=armv8-a

aarch64-linux-gnu-gcc -c "$ROOT/guest/guest.c" \
    -o "$BUILD_DIR/guest.o" \
    -std=c11 -O2 -Wall -Wextra -Werror \
    -ffreestanding -fno-builtin -fno-stack-protector \
    -fno-pic -mgeneral-regs-only -march=armv8-a

aarch64-linux-gnu-gcc -nostdlib -static \
    -Wl,-T,"$ROOT/guest/linker.ld" \
    -Wl,--build-id=none \
    "$BUILD_DIR/start.o" "$BUILD_DIR/guest.o" \
    -o "$BUILD_DIR/hukoyen-guest.elf"

# The guest intentionally parks in WFE after printing its serial banner.
set +e
timeout 4s qemu-system-aarch64 \
    -machine virt -cpu cortex-a57 -smp 8 -m 256M \
    -nographic -monitor none -serial stdio -no-reboot \
    -kernel "$BUILD_DIR/hukoyen-guest.elf" \
    >"$BUILD_DIR/serial.log" 2>&1
qemu_status=$?
set -e

if [[ "$qemu_status" -ne 124 ]]; then
    cat "$BUILD_DIR/serial.log"
    echo "Unexpected QEMU exit status: $qemu_status (expected timeout 124)" >&2
    exit 1
fi

cat "$BUILD_DIR/serial.log"
grep -Fq "HUKOYEN ARM64 GUEST BOOT OK" "$BUILD_DIR/serial.log"
grep -Fq "Board: QEMU virt / generic ARM virtual platform" "$BUILD_DIR/serial.log"
grep -Fq "not a T239 model" "$BUILD_DIR/serial.log"
grep -Fq "Horizon OS: not loaded; synthetic guest only" "$BUILD_DIR/serial.log"

mkdir -p "$ROOT/build"
cp "$BUILD_DIR/hukoyen-guest.elf" "$ROOT/build/hukoyen-guest.elf"
echo "QEMU system guest smoke test passed (generic virt board only)."
