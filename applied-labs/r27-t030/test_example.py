import unittest

from example import calculate_arithmetic_report
from fixtures import FIXTURES


class ArithmeticReportTests(unittest.TestCase):
    def test_seven_three_preserves_captured_result(self):
        (first, second), expected = FIXTURES[0]
        self.assertEqual(calculate_arithmetic_report(first, second), expected)

    def test_zero_zero_preserves_captured_result(self):
        (first, second), expected = FIXTURES[1]
        self.assertEqual(calculate_arithmetic_report(first, second), expected)

    def test_report_has_exactly_the_documented_fields(self):
        report = calculate_arithmetic_report(7, 3)
        self.assertEqual(set(report), {"sum", "difference", "product"})


if __name__ == "__main__":
    unittest.main()
