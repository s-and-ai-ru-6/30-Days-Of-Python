import unittest
from example import extract_and_validate_date, run_worked_examples


class TestRegexNamedDateGroups(unittest.TestCase):
    def test_accepts_valid_leap_year_date(self):
        result = extract_and_validate_date("Event scheduled on 2024-02-29.")
        self.assertEqual(result["matched_token"], "2024-02-29")
        self.assertEqual(
            result["groups"],
            {"year": "2024", "month": "02", "day": "29"},
        )
        self.assertTrue(result["is_valid_date"])
        self.assertEqual(result["validated_iso_date"], "2024-02-29")

    def test_rejects_invalid_calendar_date_despite_pattern_match(self):
        result = extract_and_validate_date("Invalid date 2023-02-29 found.")
        self.assertEqual(result["matched_token"], "2023-02-29")
        self.assertFalse(result["is_valid_date"])
        self.assertIsNone(result["validated_iso_date"])

    def test_text_without_token_gives_no_result(self):
        result = extract_and_validate_date("No date token appears in this text.")
        self.assertIsNone(result["matched_token"])
        self.assertIsNone(result["groups"])
        self.assertFalse(result["is_valid_date"])
        self.assertIsNone(result["validated_iso_date"])

    def test_published_worked_example_is_executable(self):
        outputs = run_worked_examples()
        self.assertEqual(len(outputs), 3)
        self.assertEqual(
            [row["is_valid_date"] for row in outputs],
            [True, False, False],
        )


if __name__ == "__main__":
    unittest.main()