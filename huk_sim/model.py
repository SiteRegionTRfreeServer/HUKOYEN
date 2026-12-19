"""Non-cycle-accurate, synthetic model of a Switch-2-inspired platform."""
from dataclasses import dataclass, field
from enum import Enum

GIB = 1024 ** 3

@dataclass(frozen=True)
class MemoryRegion:
    name: str
    base: int
    size: int
    kind: str
    @property
    def end(self) -> int:
        return self.base + self.size

@dataclass(frozen=True)
class CpuCore:
    core_id: int
    architecture: str = "AArch64 (profile only)"
    execution: str = "not implemented"

@dataclass
class GpuProfile:
    architecture_hint: str = "NVIDIA Ampere / SM86 (unverified profile hint)"
    backend: str = "abstract placeholder"
    rendering: bool = False

@dataclass
class VirtualDevice:
    name: str
    mmio_base: int
    mmio_size: int
    registers: dict[int, int] = field(default_factory=dict)
    def read32(self, offset: int) -> int:
        self._check(offset)
        return self.registers.get(offset, 0)
    def write32(self, offset: int, value: int) -> None:
        self._check(offset)
        self.registers[offset] = value & 0xFFFFFFFF
    def _check(self, offset: int) -> None:
        if offset < 0 or offset + 4 > self.mmio_size or offset % 4:
            raise ValueError(f"invalid 32-bit MMIO offset: 0x{offset:x}")

class BootStage(str, Enum):
    RESET = "reset"
    BOOT_ROM = "boot_rom_model"
    BOOTLOADER = "bootloader_model"
    KERNEL = "synthetic_kernel"
    SERVICES = "synthetic_services"
    READY = "simulator_ready"

@dataclass
class Switch2ReferenceProfile:
    """Reference configuration; values are assumptions, not a silicon dump."""
    memory_size: int = 12 * GIB
    cores: list[CpuCore] = field(default_factory=lambda: [CpuCore(i) for i in range(8)])
    gpu: GpuProfile = field(default_factory=GpuProfile)
    stage: BootStage = BootStage.RESET
    memory_regions: tuple[MemoryRegion, ...] = field(default_factory=lambda: (
        MemoryRegion("guest_ram", 0x80000000, 12 * GIB, "sparse logical RAM; not allocated"),
        MemoryRegion("device_mmio", 0x40000000, 0x10000000, "synthetic MMIO window"),
    ))
    devices: dict[str, VirtualDevice] = field(default_factory=lambda: {
        "interrupt_controller": VirtualDevice("synthetic interrupt controller", 0x40000000, 0x1000),
        "timer": VirtualDevice("synthetic system timer", 0x40001000, 0x1000),
        "storage": VirtualDevice("synthetic storage controller", 0x40002000, 0x1000),
        "input": VirtualDevice("synthetic input controller", 0x40003000, 0x1000),
    })
    def boot_next(self) -> BootStage:
        transitions = {
            BootStage.RESET: BootStage.BOOT_ROM,
            BootStage.BOOT_ROM: BootStage.BOOTLOADER,
            BootStage.BOOTLOADER: BootStage.KERNEL,
            BootStage.KERNEL: BootStage.SERVICES,
            BootStage.SERVICES: BootStage.READY,
        }
        if self.stage == BootStage.READY:
            return self.stage
        self.stage = transitions[self.stage]
        return self.stage
    def boot_all(self) -> list[str]:
        history = []
        while self.stage != BootStage.READY:
            history.append(self.boot_next().value)
        return history
    def validate(self) -> None:
        if len(self.cores) != 8:
            raise ValueError("reference profile requires exactly 8 modeled cores")
        if self.memory_size != 12 * GIB:
            raise ValueError("reference profile expects 12 GiB logical guest RAM")
        ordered = sorted(self.memory_regions, key=lambda r: r.base)
        for left, right in zip(ordered, ordered[1:]):
            if left.end > right.base:
                raise ValueError(f"overlapping memory regions: {left.name}, {right.name}")
    def report(self) -> dict:
        self.validate()
        return {
            "project": "HUKOYEN",
            "profile": "switch2-reference-synthetic",
            "status": "SIMULATOR SCAFFOLD — NOT HARDWARE EMULATION",
            "cpu": {"cores": len(self.cores), "execution": "not implemented"},
            "memory": {"logical_bytes": self.memory_size, "allocated": False},
            "gpu": {"profile": self.gpu.architecture_hint, "backend": self.gpu.backend, "rendering": self.gpu.rendering},
            "devices": sorted(self.devices),
            "boot_stage": self.stage.value,
            "limitations": [
                "No T239 or Cortex-A78C instruction/core emulation",
                "No NVIDIA GPU or SM86 rendering",
                "No original Horizon OS, Nintendo firmware, keys, or games",
                "Boot stages are synthetic state transitions only",
                "QEMU integration is a separate future milestone",
            ],
        }
