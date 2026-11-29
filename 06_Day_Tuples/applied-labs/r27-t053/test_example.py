"""Tests for applied lab r27-t053: 2D point translation with immutable tuples.

These tests assert every expected result in the fixture and cover the
assigned contribution focus:
- Independent expected-result table assertions
- Simpler reference implementation comparison
- Immutability check (input remains unchanged)
"""

import unittest

from example import (
    EXPECTED_RESULTS,
    compare_with_reference,
    reference_translate_points,
    translate_points,
)


class TestTranslatePoints(unittest.TestCase):
    def test_prompt_contract_and_immutability(self):
        """((1,2),(3,4)) shifted by (2,-1) becomes ((3,1),(5,3)); input remains unchanged."""
        points = ((1, 2), (3, 4))
        original_points = ((1, 2), (3, 4))
        shift = (2, -1)

        result = translate_points(points, shift)

        # Expected output matches contract
        self.assertEqual(result, ((3, 1), (5, 3)))
        # Output is composed of tuples
        self.assertIsInstance(result, tuple)
        self.assertTrue(all(isinstance(p, tuple) for p in result))
        # Input remains completely unchanged
        self.assertEqual(points, original_points)

    def test_all_expected_results_table(self):
        """Assert every expected result in the independent expected-result table."""
        self.assertGreaterEqual(len(EXPECTED_RESULTS), 3)
        for entry in EXPECTED_RESULTS:
            with self.subTest(case=entry["description"]):
                actual = translate_points(entry["points"], entry["shift"])
                self.assertEqual(actual, entry["expected"])

    def test_compare_against_reference_implementation(self):
        """Compare the primary implementation against the simpler reference implementation."""
        for entry in EXPECTED_RESULTS:
            with self.subTest(case=entry["description"]):
                points = entry["points"]
                shift = entry["shift"]
                actual = translate_points(points, shift)
                reference = reference_translate_points(points, shift)
                self.assertEqual(actual, reference)
                self.assertTrue(compare_with_reference(points, shift))

    def test_additional_coordinate_types_reference_comparison(self):
        """Compare float coordinates against reference implementation."""
        points = ((1.5, 2.5), (-3.0, 4.25))
        shift = (0.5, -1.25)
        self.assertEqual(
            translate_points(points, shift),
            reference_translate_points(points, shift),
        )


if __name__ == "__main__":
    unittest.main()
