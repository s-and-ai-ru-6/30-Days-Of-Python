import unittest

from example import arithmetic_report


class ArithmeticReportTests(unittest.TestCase):
    def test_positive_operands(self):
        self.assertEqual(
            arithmetic_report(7, 3),
            {"sum": 10, "difference": 4, "product": 21},
        )

    def test_zero_is_a_valid_boundary_value(self):
        self.assertEqual(
            arithmetic_report(0, 0),
            {"sum": 0, "difference": 0, "product": 0},
        )

    def test_negative_and_large_integer_operands(self):
        large = 10**100
        self.assertEqual(
            arithmetic_report(-2, large),
            {
                "sum": large - 2,
                "difference": -2 - large,
                "product": -2 * large,
            },
        )

    def test_empty_or_incomplete_input_is_rejected(self):
        with self.assertRaises(TypeError):
            arithmetic_report()
        with self.assertRaises(TypeError):
            arithmetic_report(7)

    def test_non_integer_inputs_are_rejected(self):
        for first, second in (("7", 3), (7, 3.0), (True, 3)):
            with self.subTest(first=first, second=second):
                with self.assertRaises(TypeError):
                    arithmetic_report(first, second)


if __name__ == "__main__":
    unittest.main()
