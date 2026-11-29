import json
import unittest
from example import build_environment_report, render_report_json


class TestEnvironmentReporting(unittest.TestCase):
    def test_required_fields_and_no_secret_leakage(self):
        fake_env = {
            "VIRTUAL_ENV": "/tmp/demo-venv",
            "API_KEY": "super-secret-token",
            "AWS_SECRET_ACCESS_KEY": "top-secret",
            "DATABASE_PASSWORD": "password123",
        }
        raw_json = render_report_json(input_sizes=(1, 5, 10), env=fake_env)
        data = json.loads(raw_json)

        self.assertIn("executable", data)
        self.assertIn("version", data)
        self.assertIn("system", data)
        self.assertTrue(data["executable"])
        self.assertNotIn("API_KEY", raw_json)
        self.assertNotIn("super-secret-token", raw_json)
        self.assertNotIn("AWS_SECRET_ACCESS_KEY", raw_json)
        self.assertNotIn("DATABASE_PASSWORD", raw_json)

    def test_three_bounded_input_sizes_operation_counts(self):
        report = build_environment_report(input_sizes=(2, 4, 8), env={})
        runs = report["scale_experiment"]["runs"]

        self.assertEqual(len(runs), 3)
        self.assertEqual(
            [r["operation_count"] for r in runs],
            [4, 8, 16],
        )
        self.assertEqual(report["scale_experiment"]["total_operations"], 28)

    def test_rejects_unbounded_input_size(self):
        with self.assertRaises(ValueError):
            build_environment_report(input_sizes=(1, 5, 500), env={})


if __name__ == "__main__":
    unittest.main()