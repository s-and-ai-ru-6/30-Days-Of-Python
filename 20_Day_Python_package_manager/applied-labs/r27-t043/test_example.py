"""Unit tests for Day 20 Applied Lab (R27-T043): text_statistics.

REFERENCE_TABLE below is the independent reference. Each row was counted by
hand from the contract in example.py's docstring (split on whitespace, strip
edge punctuation, ignore case); it is NOT produced by calling text_statistics.
"""

import unittest

from example import text_statistics

# (input text, expected total words, expected distinct words)
REFERENCE_TABLE = (
    ("one two two", 3, 2),
    ("hello world", 2, 2),
    ("python python python", 3, 1),
    ("", 0, 0),
    ("   \t\n ", 0, 0),
    ("  one   two\n\nthree\tone  ", 4, 3),
    ("Two two TWO", 3, 1),
    ("Hello, world! Hello.", 3, 2),
    ("don't stop", 2, 2),
    ("-- ... !!", 0, 0),
    ("a", 1, 1),
)


class TestReferenceComparison(unittest.TestCase):
    """Compare text_statistics against every row of the reference table."""

    def test_every_reference_row(self):
        for text, total, distinct in REFERENCE_TABLE:
            with self.subTest(text=text):
                result = text_statistics(text)
                self.assertEqual(result["word_count"], total)
                self.assertEqual(result["unique_word_count"], distinct)

    def test_reference_table_is_self_consistent(self):
        """A table row can never have more distinct words than total words."""
        for text, total, distinct in REFERENCE_TABLE:
            with self.subTest(text=text):
                self.assertLessEqual(distinct, total)


class TestTextStatistics(unittest.TestCase):
    def test_mandatory_example(self):
        self.assertEqual(
            text_statistics("one two two"),
            {"word_count": 3, "unique_word_count": 2},
        )

    def test_two_distinct_words(self):
        self.assertEqual(
            text_statistics("hello world"),
            {"word_count": 2, "unique_word_count": 2},
        )

    def test_repeated_words(self):
        self.assertEqual(
            text_statistics("python python python"),
            {"word_count": 3, "unique_word_count": 1},
        )

    def test_empty_input(self):
        self.assertEqual(text_statistics(""), {"word_count": 0, "unique_word_count": 0})

    def test_whitespace_only_input(self):
        self.assertEqual(
            text_statistics(" \t\n  "), {"word_count": 0, "unique_word_count": 0}
        )

    def test_multiple_spaces_and_newlines(self):
        self.assertEqual(
            text_statistics("one  two\nthree\n\nfour"),
            {"word_count": 4, "unique_word_count": 4},
        )

    def test_case_insensitive(self):
        self.assertEqual(
            text_statistics("Python python PYTHON"),
            {"word_count": 3, "unique_word_count": 1},
        )

    def test_edge_punctuation_stripped_inner_kept(self):
        self.assertEqual(text_statistics("two, two. (two)")["unique_word_count"], 1)
        self.assertEqual(text_statistics("don't dont")["unique_word_count"], 2)

    def test_punctuation_only_tokens_are_not_words(self):
        self.assertEqual(
            text_statistics("one -- two"), {"word_count": 2, "unique_word_count": 2}
        )

    def test_non_string_raises_type_error(self):
        for bad in (None, 123, ["one", "two"], b"one two"):
            with self.subTest(bad=bad):
                with self.assertRaises(TypeError):
                    text_statistics(bad)


if __name__ == "__main__":
    unittest.main()
