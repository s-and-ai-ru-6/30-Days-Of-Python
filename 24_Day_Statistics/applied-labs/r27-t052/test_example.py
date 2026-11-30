"""Tests for applied lab r27-t052: statistics with missing values.

These tests assert every expected result in the lab fixture and cover the
assigned contribution focus: the boundary condition (all-missing / empty
input -> null mean and median) and invalid-input behavior.
"""

import unittest

from example import summarize


class TestSummarize(unittest.TestCase):
    def test_mixed_missing_values(self):
        """[1, None, 3, 5] -> count=3, missing_count=1, mean=3, median=3."""
        result = summarize([1, None, 3, 5])
        self.assertEqual(result["count"], 3)
        self.assertEqual(result["missing_count"], 1)
        self.assertEqual(result["mean"], 3)
        self.assertEqual(result["median"], 3)

    def test_all_missing_null_mean_median(self):
        """All-missing input -> count=0, missing_count=2, mean=None, median=None."""
        result = summarize([None, None])
        self.assertEqual(result["count"], 0)
        self.assertEqual(result["missing_count"], 2)
        self.assertIsNone(result["mean"])
        self.assertIsNone(result["median"])

    def test_empty_input_boundary(self):
        """Empty input -> count=0, missing_count=0, mean=None, median=None."""
        result = summarize([])
        self.assertEqual(result["count"], 0)
        self.assertEqual(result["missing_count"], 0)
        self.assertIsNone(result["mean"])
        self.assertIsNone(result["median"])

    def test_invalid_input_raises_value_error(self):
        """Non-numeric, non-None input is rejected with ValueError."""
        with self.assertRaises(ValueError):
            summarize([1, "two", 3])


if __name__ == "__main__":
    unittest.main()
