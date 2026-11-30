import os
import subprocess
import sys
import unittest

from example import explain, text_stats, tokenize

HERE = os.path.dirname(os.path.abspath(__file__))


def run(*args):
    return subprocess.run(
        [sys.executable, *args], cwd=HERE, capture_output=True, text=True
    )


class TextStatsTests(unittest.TestCase):
    def test_one_two_two(self):
        self.assertEqual(text_stats("one two two"), {"words": 3, "distinct": 2})

    def test_empty_text(self):
        self.assertEqual(text_stats(""), {"words": 0, "distinct": 0})

    def test_extra_whitespace(self):
        self.assertEqual(text_stats("  a   a\tb\n"), {"words": 3, "distinct": 2})

    def test_intermediate_state(self):
        self.assertEqual(tokenize("one two two"), ["one", "two", "two"])


class IsolationTests(unittest.TestCase):
    def test_declared_dependency_set_is_empty(self):
        with open(os.path.join(HERE, "requirements.txt")) as f:
            declared = [l.strip() for l in f if l.strip() and not l.startswith("#")]
        self.assertEqual(declared, [])

    def test_import_without_user_site_packages(self):
        # -s disables the user site directory, -E ignores PYTHON* variables.
        result = run("-s", "-E", "-c", "import example; print(example.text_stats('a b'))")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("'words': 2", result.stdout)


class PublishedExampleTests(unittest.TestCase):
    def test_script_output_matches_worked_explanation(self):
        result = run("-s", "example.py")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout.splitlines(), explain("one two two"))

    def test_readme_shows_the_real_output(self):
        with open(os.path.join(HERE, "README.md")) as f:
            readme = f.read()
        self.assertIn("\n".join(explain("one two two")), readme)


if __name__ == "__main__":
    unittest.main()
