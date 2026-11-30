"""Unit tests for Day 13 Applied Lab (R27-T039): even_squares and the scale experiment.

Expected values are written by hand, not produced by calling even_squares.
"""

import unittest

from example import SCALE_SIZES, even_squares, make_scale_input, scale_report


class TestEvenSquares(unittest.TestCase):
    def test_mandatory_example(self):
        self.assertEqual(even_squares([-2, -1, 0, 1, 2]), {-2: 4, 0: 0, 2: 4})

    def test_odd_only_returns_empty_dict(self):
        self.assertEqual(even_squares([1, 3, 5, -7]), {})

    def test_empty_input_returns_empty_dict(self):
        self.assertEqual(even_squares([]), {})

    def test_all_even(self):
        self.assertEqual(even_squares([2, 4, 6]), {2: 4, 4: 16, 6: 36})

    def test_negative_evens(self):
        self.assertEqual(even_squares([-4, -6]), {-4: 16, -6: 36})

    def test_zero_included(self):
        self.assertEqual(even_squares([0]), {0: 0})

    def test_mixed_positive_and_negative(self):
        self.assertEqual(
            even_squares([-3, -2, 5, 8, 7, -10]), {-2: 4, 8: 64, -10: 100}
        )

    def test_duplicate_evens_stored_once(self):
        self.assertEqual(even_squares([2, 2, 4]), {2: 4, 4: 16})

    def test_returns_dict_and_new_object(self):
        numbers = [1, 2]
        result = even_squares(numbers)
        self.assertIsInstance(result, dict)
        self.assertIsNot(result, numbers)

    def test_input_unchanged(self):
        numbers = [-2, -1, 0, 1, 2]
        even_squares(numbers)
        self.assertEqual(numbers, [-2, -1, 0, 1, 2])


class TestScaleExperiment(unittest.TestCase):
    # Hand-written expected counts: n consecutive integers contain n/2 evens when n is even.
    EXPECTED = {
        10: {"elements_checked": 10, "evens_inserted": 5, "dictionary_entries": 5},
        100: {"elements_checked": 100, "evens_inserted": 50, "dictionary_entries": 50},
        1000: {"elements_checked": 1000, "evens_inserted": 500, "dictionary_entries": 500},
    }

    def test_three_bounded_sizes(self):
        self.assertEqual(SCALE_SIZES, (10, 100, 1000))

    def test_scale_input_is_deterministic(self):
        self.assertEqual(make_scale_input(10), [-5, -4, -3, -2, -1, 0, 1, 2, 3, 4])
        self.assertEqual(make_scale_input(100), make_scale_input(100))

    def test_counts_for_each_size(self):
        for size, expected in self.EXPECTED.items():
            with self.subTest(size=size):
                report = scale_report(size)
                self.assertEqual(report["size"], size)
                for key, value in expected.items():
                    self.assertEqual(report[key], value)

    def test_every_entry_is_correct_for_each_size(self):
        for size in SCALE_SIZES:
            numbers = make_scale_input(size)
            result = even_squares(numbers)
            with self.subTest(size=size):
                for n in numbers:
                    if n % 2 == 0:
                        self.assertEqual(result[n], n * n)
                    else:
                        self.assertNotIn(n, result)

    def test_scale_input_unchanged(self):
        for size in SCALE_SIZES:
            numbers = make_scale_input(size)
            snapshot = list(numbers)
            even_squares(numbers)
            with self.subTest(size=size):
                self.assertEqual(numbers, snapshot)

    def test_work_grows_with_input_size(self):
        """Counts grow in step with the input: 10x more input, 10x more checks and entries."""
        small, medium, large = (scale_report(s) for s in SCALE_SIZES)
        self.assertEqual(medium["elements_checked"], 10 * small["elements_checked"])
        self.assertEqual(large["elements_checked"], 10 * medium["elements_checked"])
        self.assertEqual(medium["dictionary_entries"], 10 * small["dictionary_entries"])
        self.assertEqual(large["dictionary_entries"], 10 * medium["dictionary_entries"])


if __name__ == "__main__":
    unittest.main()
