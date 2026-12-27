import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..",
                                "skills", "bilingual-documentary-studio",
                                "scripts"))
from timing_grid import build_grid  # noqa: E402


class TestTimingGrid(unittest.TestCase):
    def test_default_documentary_grid(self):
        grid = build_grid(110, 5.8, 115)
        self.assertEqual(len(grid), 110)
        self.assertEqual(grid[0]["slot_start_s"], 0.0)
        self.assertEqual(grid[-1]["slot_end_s"], 638.0)

    def test_slots_are_contiguous_and_ordered(self):
        grid = build_grid(22, 5.8, 115)
        for prev, cur in zip(grid, grid[1:]):
            self.assertEqual(prev["slot_end_s"], cur["slot_start_s"])
            self.assertEqual(cur["line"], prev["line"] + 1)

    def test_voice_window_inside_slot(self):
        grid = build_grid(10, 5.8, 115, lead_in=0.22, tail=0.5)
        for row in grid:
            self.assertGreaterEqual(row["voice_start_s"], row["slot_start_s"])
            self.assertLessEqual(
                row["voice_start_s"] + row["voice_max_s"], row["slot_end_s"])

    def test_word_budget_scales_with_pace(self):
        slow = build_grid(1, 5.8, 100)[0]["word_budget"]
        fast = build_grid(1, 5.8, 140)[0]["word_budget"]
        self.assertLess(slow, fast)
        self.assertTrue(8 <= slow <= 14)

    def test_image_names_zero_padded(self):
        grid = build_grid(110, 5.8, 115)
        self.assertEqual(grid[0]["image"], "img001.jpg")
        self.assertEqual(grid[-1]["image"], "img110.jpg")


if __name__ == "__main__":
    unittest.main()
