import unittest
from example import analyze_csv_stream, run_failure_and_recovery_demo


class TestCsvFailureAndRecovery(unittest.TestCase):
    def test_valid_csv_grouping_count_and_sum(self):
        result = analyze_csv_stream("A,2\nA,3\nB,4\n")
        self.assertEqual(result["state"], "ok")
        self.assertEqual(
            result["categories"],
            {
                "A": {"count": 2, "sum": 5},
                "B": {"count": 1, "sum": 4},
            },
        )
        self.assertEqual(result["errors"], [])

    def test_malformed_row_identifies_line_number_and_recovers(self):
        csv_data = "A,2\nB,bad_amount\nA,3\nB,4\n"
        result = analyze_csv_stream(csv_data)

        self.assertEqual(result["state"], "recovered_with_errors")
        self.assertEqual(len(result["errors"]), 1)
        self.assertEqual(result["errors"][0]["line"], 2)
        self.assertIn("malformed_amount:bad_amount", result["errors"][0]["reason"])
        self.assertEqual(
            result["categories"],
            {
                "A": {"count": 2, "sum": 5},
                "B": {"count": 1, "sum": 4},
            },
        )

    def test_empty_state_then_recovery_in_same_process(self):
        demo = run_failure_and_recovery_demo()
        self.assertEqual(demo["step_1_empty_state"]["state"], "empty")
        self.assertEqual(demo["step_1_empty_state"]["categories"], {})
        self.assertEqual(demo["step_2_failure_and_recovery"]["state"], "recovered_with_errors")
        self.assertEqual(
            demo["step_2_failure_and_recovery"]["categories"],
            {
                "A": {"count": 2, "sum": 5},
                "B": {"count": 1, "sum": 4},
            },
        )


if __name__ == "__main__":
    unittest.main()
