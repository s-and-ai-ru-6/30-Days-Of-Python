import doctest
import json
import subprocess
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import example  # noqa: E402
from example import ALLOWED, DEFAULTS, merge_options  # noqa: E402

FIXTURES = json.loads((HERE / "fixtures.json").read_text(encoding="utf-8"))


class FixtureTest(unittest.TestCase):
    def test_every_fixture_case(self):
        for case in FIXTURES:
            with self.subTest(overrides=case["overrides"]):
                if "error" in case:
                    with self.assertRaises(TypeError) as caught:
                        merge_options(DEFAULTS, ALLOWED, **case["overrides"])
                    self.assertEqual(str(caught.exception), case["error"])
                else:
                    self.assertEqual(merge_options(DEFAULTS, ALLOWED, **case["overrides"]),
                                     case["expected"])

    def test_defaults_are_not_changed(self):
        merge_options(DEFAULTS, ALLOWED, limit=3, reverse=True)
        self.assertEqual(DEFAULTS, {"limit": 10, "reverse": False})

    def test_allowed_set_is_explicit(self):
        # A key in the allowed set but missing from defaults is still accepted.
        self.assertEqual(merge_options({}, {"limit"}, limit=5), {"limit": 5})
        with self.assertRaises(TypeError):
            merge_options({"limit": 10}, set(), limit=5)


class PublishedExampleTest(unittest.TestCase):
    """The worked explanation in README.md and the docstring must actually run."""

    def test_readme_worked_example(self):
        result = doctest.testfile(str(HERE / "README.md"), module_relative=False,
                                  optionflags=doctest.ELLIPSIS, verbose=False)
        self.assertGreater(result.attempted, 0)
        self.assertEqual(result.failed, 0)

    def test_docstring_examples(self):
        result = doctest.testmod(example, verbose=False)
        self.assertGreater(result.attempted, 0)
        self.assertEqual(result.failed, 0)

    def test_script_runs_in_fresh_process(self):
        run = subprocess.run([sys.executable, "-I", str(HERE / "example.py")],
                             stdin=subprocess.DEVNULL, capture_output=True, text=True,
                             timeout=30)
        self.assertEqual(run.returncode, 0)
        self.assertEqual(run.stdout, "{'limit': 3, 'reverse': False}\n"
                                     "rejected: unknown option(s): limt\n")


if __name__ == "__main__":
    unittest.main()
