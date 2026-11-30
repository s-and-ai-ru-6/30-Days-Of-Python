import doctest
import io
import json
import subprocess
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import example  # noqa: E402
from example import ALLOWED, DEFAULTS, main, merge_options, run_requests  # noqa: E402

FIXTURE = json.loads((HERE / "fixtures.json").read_text(encoding="utf-8"))


class ContractTest(unittest.TestCase):
    def test_every_fixture_case(self):
        for case in FIXTURE["cases"]:
            with self.subTest(overrides=case["overrides"]):
                if "error" in case:
                    with self.assertRaises(TypeError) as caught:
                        merge_options(DEFAULTS, ALLOWED, **case["overrides"])
                    self.assertEqual(str(caught.exception), case["error"])
                else:
                    self.assertEqual(merge_options(DEFAULTS, ALLOWED, **case["overrides"]),
                                     case["expected"])

    def test_defaults_are_not_changed(self):
        merge_options(DEFAULTS, ALLOWED, limit=3)
        self.assertEqual(DEFAULTS, {"limit": 10, "reverse": False})


class RecoveryTest(unittest.TestCase):
    def test_error_then_recovery_in_one_run(self):
        recovery = FIXTURE["recovery"]
        current, log = run_requests(DEFAULTS, ALLOWED, recovery["requests"])
        self.assertEqual([list(entry) for entry in log], recovery["log"])
        self.assertEqual(current, recovery["final"])

    def test_rejection_keeps_last_good_options(self):
        current, log = run_requests(DEFAULTS, ALLOWED, [{"limit": 3}, {"limt": 5}])
        self.assertEqual(log[1], ("rejected", "unknown option(s): limt"))
        self.assertEqual(current, {"limit": 3, "reverse": False})

    def test_main_recovers_from_bad_syntax_and_bad_key(self):
        out = io.StringIO()
        final = main(["limit", "limt=3", "limit=3"], out=out)
        self.assertEqual(final, {"limit": 3, "reverse": False})
        self.assertEqual(out.getvalue().splitlines(), [
            "start: {'limit': 10, 'reverse': False}",
            "'limit' -> rejected: expected key=value, got 'limit' | keeping {'limit': 10, 'reverse': False}",
            "'limt=3' -> rejected: unknown option(s): limt | keeping {'limit': 10, 'reverse': False}",
            "'limit=3' -> {'limit': 3, 'reverse': False}",
        ])

    def test_docstring_examples(self):
        result = doctest.testmod(example, verbose=False)
        self.assertGreater(result.attempted, 0)
        self.assertEqual(result.failed, 0)


class FreshProcessTest(unittest.TestCase):
    def test_one_process_rejects_then_recovers(self):
        run = subprocess.run([sys.executable, "-I", str(HERE / "example.py")],
                             input="limt=3\nlimit=3\n", capture_output=True, text=True,
                             timeout=30)
        self.assertEqual(run.returncode, 0)
        self.assertEqual(run.stdout.splitlines(), [
            "start: {'limit': 10, 'reverse': False}",
            "'limt=3' -> rejected: unknown option(s): limt | keeping {'limit': 10, 'reverse': False}",
            "'limit=3' -> {'limit': 3, 'reverse': False}",
        ])


if __name__ == "__main__":
    unittest.main()
