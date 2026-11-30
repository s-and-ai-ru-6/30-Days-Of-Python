import unittest

from example import run_length_encode, run_length_encode_with_operation_count
from fixtures import EXAMPLE_CASES, SCALE_CASES


class RunLengthEncodingTests(unittest.TestCase):
    def test_examples_match_every_expected_fixture(self):
        for text, expected in EXAMPLE_CASES:
            with self.subTest(text=text):
                self.assertEqual(run_length_encode(text), expected)

    def test_three_input_scales_match_expected_results(self):
        for text, expected in SCALE_CASES:
            with self.subTest(input_size=len(text)):
                actual, _ = run_length_encode_with_operation_count(text)
                self.assertEqual(actual, expected)

    def test_symbol_visits_equal_input_size_at_each_scale(self):
        for text, _ in SCALE_CASES:
            with self.subTest(input_size=len(text)):
                _, symbol_visits = run_length_encode_with_operation_count(text)
                self.assertEqual(symbol_visits, len(text))

    def test_non_string_input_is_rejected(self):
        with self.assertRaises(TypeError):
            run_length_encode(123)


if __name__ == "__main__":
    unittest.main()
