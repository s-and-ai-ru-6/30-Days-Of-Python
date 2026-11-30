import os
import subprocess
import sys
import unittest

from example import SIZES, elapsed_seconds, make_pairs, parse_timestamp, run_batch

HERE = os.path.dirname(os.path.abspath(__file__))
A = "2024-01-01T10:00:00+05:30"
B = "2024-01-01T05:00:00+00:00"


class ContractTests(unittest.TestCase):
    def test_fixture_differs_by_1800_seconds(self):
        self.assertEqual(elapsed_seconds(A, B), 1800)

    def test_reversed_order_is_negative(self):
        self.assertEqual(elapsed_seconds(B, A), -1800)

    def test_parse_converts_to_utc(self):
        self.assertEqual(parse_timestamp(A).isoformat(), "2024-01-01T04:30:00+00:00")

    def test_timestamp_without_offset_rejected(self):
        with self.assertRaises(ValueError):
            parse_timestamp("2024-01-01T10:00:00")
        with self.assertRaises(ValueError):
            elapsed_seconds("2024-01-01T10:00:00", B)


class InputScaleTests(unittest.TestCase):
    def test_three_bounded_sizes(self):
        self.assertEqual(SIZES, (10, 100, 1000))

    def test_correctness_and_operation_counts_at_each_size(self):
        for n in SIZES:
            with self.subTest(pairs=n):
                result = run_batch(n)
                self.assertEqual(result["pairs"], n)
                self.assertEqual(result["total_seconds"], 1800 * n)
                self.assertEqual(result["parses"], 2 * n)
                self.assertEqual(result["subtractions"], n)

    def test_every_generated_pair_is_1800_seconds(self):
        for first, second in make_pairs(25):
            self.assertEqual(elapsed_seconds(first, second), 1800)

    def test_script_runs_in_fresh_process(self):
        result = subprocess.run(
            [sys.executable, "example.py"], cwd=HERE, capture_output=True, text=True
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("1800.0", result.stdout.splitlines()[0])
        self.assertIn("'pairs': 1000", result.stdout)


if __name__ == "__main__":
    unittest.main()
