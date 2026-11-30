from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).parent / "src"))

from fixtures import EXPECTED_COUNTS
from r27_t029 import count_words
from r27_t029.cli import main


class WordCountTests(unittest.TestCase):
    def test_every_expected_fixture(self):
        for text, expected in EXPECTED_COUNTS:
            with self.subTest(text=text):
                self.assertEqual(count_words(text), expected)

    def test_a_b_a_counts_three_words(self):
        self.assertEqual(count_words("a b a"), 3)

    def test_cli_prints_count_and_returns_success(self):
        output = StringIO()
        with redirect_stdout(output):
            exit_code = main(["a b a"])
        self.assertEqual(exit_code, 0)
        self.assertEqual(output.getvalue(), "3\n")

    def test_cli_help_returns_success(self):
        output = StringIO()
        with redirect_stdout(output):
            with self.assertRaises(SystemExit) as result:
                main(["--help"])
        self.assertEqual(result.exception.code, 0)
        self.assertIn("usage:", output.getvalue().lower())

    def test_non_string_input_is_rejected(self):
        with self.assertRaises(TypeError):
            count_words(123)


if __name__ == "__main__":
    unittest.main()
