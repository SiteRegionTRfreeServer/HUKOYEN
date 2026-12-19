import unittest
from huk_sim.model import BootStage, Switch2ReferenceProfile, VirtualDevice

class SimulatorTests(unittest.TestCase):
    def test_reference_profile(self):
        profile = Switch2ReferenceProfile()
        profile.validate()
        self.assertEqual(len(profile.cores), 8)
        self.assertEqual(profile.memory_size, 12 * 1024 ** 3)
    def test_synthetic_boot_sequence(self):
        profile = Switch2ReferenceProfile()
        history = profile.boot_all()
        self.assertEqual(profile.stage, BootStage.READY)
        self.assertEqual(len(history), 5)
        self.assertEqual(profile.boot_next(), BootStage.READY)
    def test_mmio_register(self):
        device = VirtualDevice("test", 0x1000, 0x100)
        device.write32(0x04, 0x123456789)
        self.assertEqual(device.read32(0x04), 0x23456789)
        with self.assertRaises(ValueError):
            device.read32(0x100)
    def test_report_does_not_claim_emulation(self):
        report = Switch2ReferenceProfile().report()
        self.assertFalse(report["gpu"]["rendering"])
        self.assertFalse(report["memory"]["allocated"])
        self.assertIn("NOT HARDWARE EMULATION", report["status"])

if __name__ == "__main__":
    unittest.main()
