import json
import subprocess
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from example import apply_changes, total  # noqa: E402

FIXTURE = json.loads((HERE / "fixtures.json").read_text(encoding="utf-8"))


class ContractTest(unittest.TestCase):
    def test_add_and_subtract(self):
        self.assertEqual(apply_changes({"tea": 3}, {"tea": -2, "coffee": 4}),
                         {"tea": 1, "coffee": 4})

    def test_negative_raises_and_original_unchanged(self):
        stock = {"tea": 3}
        with self.assertRaises(ValueError):
            apply_changes(stock, {"tea": -4})
        self.assertEqual(stock, {"tea": 3})

    def test_success_does_not_mutate_input(self):
        stock = {"tea": 3}
        apply_changes(stock, {"tea": -2})
        self.assertEqual(stock, {"tea": 3})


class InvariantSequenceTest(unittest.TestCase):
    """Walk the fixture's sequence and check the invariant after every step."""

    def test_fixture_sequence(self):
        stock = dict(FIXTURE["initial"])
        for number, step in enumerate(FIXTURE["steps"], 1):
            with self.subTest(step=number, changes=step["changes"]):
                before = dict(stock)
                if "error" in step:
                    with self.assertRaises(ValueError) as caught:
                        stock = apply_changes(stock, step["changes"])
                    self.assertEqual(str(caught.exception), step["error"])
                    self.assertEqual(stock, before)  # rejected: nothing changed
                else:
                    stock = apply_changes(stock, step["changes"])
                    self.assertEqual(stock, step["expected"])
                    self.assertEqual(total(stock), total(before) + sum(step["changes"].values()))
                self.assertTrue(all(count >= 0 for count in stock.values()))

    def test_rejected_batch_is_all_or_nothing(self):
        # tea -1 alone would be fine, but milk -3 is not, so neither is applied.
        stock = {"tea": 1, "milk": 2}
        with self.assertRaises(ValueError):
            apply_changes(stock, {"tea": -1, "milk": -3})
        self.assertEqual(stock, {"tea": 1, "milk": 2})


class FreshProcessTest(unittest.TestCase):
    def test_script_runs_in_fresh_process(self):
        run = subprocess.run([sys.executable, "-I", str(HERE / "example.py")],
                             stdin=subprocess.DEVNULL, capture_output=True, text=True,
                             timeout=30)
        self.assertEqual(run.returncode, 0)
        self.assertEqual(run.stdout.splitlines(), [
            "start: {'tea': 3}",
            "{'tea': -2, 'coffee': 4} -> {'tea': 1, 'coffee': 4}",
            "{'tea': -4} -> rejected: stock would go negative: tea | stock still {'tea': 1, 'coffee': 4}",
        ])


if __name__ == "__main__":
    unittest.main()
