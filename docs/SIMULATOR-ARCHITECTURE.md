# HUKOYEN synthetic Switch 2 simulator

## Scope

This branch starts an autonomous, research-oriented simulator scaffold. It is a synthetic platform model, not a Nintendo Switch 2 emulator. It does not boot Horizon OS and does not contain Nintendo firmware or proprietary assets.

## Reference profile

- Eight modeled CPU-core slots. No ARM instruction execution or cycle model.
- 12 GiB logical guest-RAM address range. The range is metadata; 12 GiB is not allocated by the Python model.
- An abstract Ampere/SM86 research label. There is no GPU implementation or rendering backend.
- Synthetic MMIO devices for interrupt-controller, timer, storage, and input.
- A deterministic boot-state sequence: reset, boot-ROM model, bootloader model, synthetic kernel, synthetic services, simulator ready.

These are configuration assumptions for a reference profile, not verified measurements of T239 silicon. Hardware details must be promoted from hypothesis to verified fact only with reliable public documentation and reproducible tests.

## Run

    python3 -m huk_sim
    python3 -m unittest discover -s tests -v

The JSON report deliberately lists unsupported features and must not be cited as proof that Horizon OS or Switch 2 hardware has been emulated.

## Milestones

1. **Synthetic topology (current):** profile, logical memory map, MMIO register stubs, deterministic boot-state machine, unit tests.
2. **Executable guest (future):** integrate QEMU system emulation as a separate generic AArch64 guest target; clearly distinguish QEMU's generic virt machine from a T239 model.
3. **Device-model refinement (future):** implement and test individual generic peripherals and documented interfaces; keep unknown registers explicitly unknown.
4. **Graphics (future):** define a backend boundary before attempting an independently implemented GPU model.
5. **Horizon-like environment (future):** synthetic services and APIs only, unless lawful, documented compatibility material becomes available.

## QEMU boundary

QEMU's AArch64 virt board is a generic virtual platform. It is useful for running guest software but is not a Switch 2 board model. A real T239 machine model would require board-specific CPU, memory, interrupt, timer, storage, security, and peripheral models. See https://www.qemu.org/docs/master/system/target-arm.html

## Non-goals

- Claiming original Horizon OS boots.
- Running commercial Switch 2 games.
- Reproducing proprietary firmware, keys, secure boot, or protected services.
- Claiming T239 compatibility from a generic QEMU CPU setting.
