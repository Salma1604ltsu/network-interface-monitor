import unittest
import runpy
from pathlib import Path

rate = runpy.run_path(str(Path(__file__).with_name("network-interface-monitor.py")))["rate"]


class RateTests(unittest.TestCase):
    def test_interval(self):
        self.assertEqual(rate((0, 0), (20 << 20, 30 << 20), 5), 10)

    def test_counter_reset(self):
        self.assertIsNone(rate((100, 0), (0, 1), 5))

    def test_zero_time(self):
        self.assertIsNone(rate((0, 0), (1, 1), 0))
