import unittest
from decimal import Decimal

from example import calculate_discount
from fixtures import REFERENCE_CASES


class DiscountTests(unittest.TestCase):
    def test_results_match_the_independent_reference_table(self):
        for amount, percent, expected in REFERENCE_CASES:
            with self.subTest(amount=amount, percent=percent):
                actual = calculate_discount(amount, percent)
                self.assertEqual(actual, expected)
                self.assertEqual(actual.as_tuple().exponent, -2)

    def test_percentages_outside_the_inclusive_range_are_rejected(self):
        for percent in (Decimal("-0.01"), Decimal("100.01")):
            with self.subTest(percent=percent):
                with self.assertRaises(ValueError):
                    calculate_discount(Decimal("100.00"), percent)

    def test_binary_float_inputs_are_rejected(self):
        with self.assertRaises(TypeError):
            calculate_discount(100.00, Decimal("15"))
        with self.assertRaises(TypeError):
            calculate_discount(Decimal("100.00"), 15.0)

    def test_non_finite_inputs_are_rejected(self):
        with self.assertRaises(ValueError):
            calculate_discount(Decimal("NaN"), Decimal("15"))
        with self.assertRaises(ValueError):
            calculate_discount(Decimal("100.00"), Decimal("Infinity"))


if __name__ == "__main__":
    unittest.main()
