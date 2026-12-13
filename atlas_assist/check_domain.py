import math
import unittest
from domain import EXAMPLE, analyse


class PhaseTests(unittest.TestCase):
    def test_cancellation(self):
        report = analyse(EXAMPLE)
        self.assertAlmostEqual(report["coherence"], 0)
        self.assertAlmostEqual(report["doubled_angle_coherence"], 1)
        self.assertAlmostEqual(report["leave_one_out"]["minimum"], 1 / 3)
        self.assertEqual(report["leave_one_out"]["max_change_positions_1_based"], [1, 2, 3, 4])

    def test_uniform_circle(self):
        report = analyse({"phases_rad": [math.tau * i / 8 for i in range(8)]})
        self.assertAlmostEqual(report["coherence"], 0)
        self.assertAlmostEqual(report["doubled_angle_coherence"], 0)

    def test_single_opposite_and_rotation(self):
        for shift in (0, 1.45, math.tau):
            report = analyse({"phases_rad": [shift] * 3 + [shift + math.pi]})
            self.assertAlmostEqual(report["coherence"], 0.5)
            self.assertAlmostEqual(report["leave_one_out"]["maximum"], 1)
            self.assertEqual(report["leave_one_out"]["max_change_positions_1_based"], [4])

    def test_aligned(self):
        report = analyse({"phases_rad": [1.2] * 5})
        self.assertAlmostEqual(report["coherence"], 1)
        self.assertEqual(report["leave_one_out"]["max_change_positions_1_based"], [])
