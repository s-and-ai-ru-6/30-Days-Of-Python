import ast
import os
import subprocess
import sys
import unittest

from example import parse_ints, run_demo

HERE = os.path.dirname(os.path.abspath(__file__))


class ParseIntsTests(unittest.TestCase):
    def test_fixture_values_and_error_index(self):
        values, errors = parse_ints(["3", "bad", "-2"])
        self.assertEqual(values, [3, -2])
        self.assertEqual(errors, [(1, "bad")])
        self.assertEqual(len(errors), 1)

    def test_all_valid_has_no_errors(self):
        self.assertEqual(parse_ints(["1", "2"]), ([1, 2], []))

    def test_empty_input(self):
        self.assertEqual(parse_ints([]), ([], []))

    def test_unrelated_exception_is_not_swallowed(self):
        # int(None) raises TypeError, which is not a bad-string problem.
        with self.assertRaises(TypeError):
            parse_ints(["1", None])


class FailureAndRecoveryTests(unittest.TestCase):
    def test_empty_state_then_recovery_in_same_process(self):
        (label1, _, (values1, errors1)), (label2, _, (values2, errors2)) = run_demo()
        # failure / empty state
        self.assertEqual((values1, errors1), ([], [(0, "bad")]))
        # next valid input recovers without restarting
        self.assertEqual((values2, errors2), ([3, -2], [(1, "bad")]))

    def test_script_runs_in_fresh_process(self):
        result = subprocess.run(
            [sys.executable, "example.py"], cwd=HERE, capture_output=True, text=True
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("values=[3, -2] errors=[(1, 'bad')]", result.stdout)


class NoBareExceptTests(unittest.TestCase):
    def test_no_bare_except_in_example(self):
        with open(os.path.join(HERE, "example.py")) as f:
            tree = ast.parse(f.read())
        handlers = [n for n in ast.walk(tree) if isinstance(n, ast.ExceptHandler)]
        self.assertTrue(handlers)
        self.assertTrue(all(h.type is not None for h in handlers))


if __name__ == "__main__":
    unittest.main()
