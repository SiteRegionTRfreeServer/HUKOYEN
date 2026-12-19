# QEMU System ARM64 guest smoke test

This milestone runs a tiny freestanding AArch64 guest on QEMU's generic Arm
virt machine. It is a genuine guest execution test: the guest starts at its
ELF entry point, configures the emulated PL011 UART, and writes a transcript
that the host CI verifies.

## Run on Ubuntu

Install the GNU AArch64 cross compiler and QEMU system emulator:

    sudo apt-get update
    sudo apt-get install gcc-aarch64-linux-gnu qemu-system-arm

Then run:

    bash tools/run_qemu_guest.sh

The script builds guest/guest.c and guest/start.S into an ELF image, starts
qemu-system-aarch64 with -machine virt -cpu cortex-a57 -smp 8 -m 256M, and
checks the serial transcript.

## What this proves

- A freestanding AArch64 ELF can be cross-compiled.
- QEMU System can execute the guest on its generic virt machine.
- The guest can access the emulated PL011 UART and emit verifiable output.

## What this does not prove

- virt is not a Nintendo Switch 2 or T239 board model.
- Cortex-A57 is the generic QEMU CPU selected for this smoke test, not the
  Switch 2 CPU.
- The -smp 8 setting configures a generic eight-vCPU VM; this guest does not
  validate Switch 2 CPU topology or boot secondary CPUs.
- No original Horizon OS, Nintendo firmware, secure boot, GPU, games, or
  console-specific peripheral is loaded or emulated.
- The synthetic Python boot sequence remains a state-machine demonstration,
  separate from this freestanding guest.

The guest intentionally parks in WFE; CI uses a bounded timeout after
verifying its serial output. The timeout is the expected stop condition.
