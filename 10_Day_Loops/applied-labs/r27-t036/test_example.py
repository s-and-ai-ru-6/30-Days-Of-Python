import json
import subprocess
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from example import encode, encode_original, run_length_at  # noqa: E402

FIXTURES = [
    (case["input"], [tuple(pair) for pair in case["expected"]])
    for case in json.loads((HERE / "fixtures.json").read_text(encoding="utf-8"))
]


class CapturedBehaviourTest(unittest.TestCase):
    """The working version's behaviour, recorded before the refactor."""

    def test_original_matches_fixture(self):
        for text, expected in FIXTURES:
            with self.subTest(text=text):
                self.assertEqual(encode_original(text), expected)


class RefactorTest(unittest.TestCase):
    def test_refactored_matches_fixture(self):
        for text, expected in FIXTURES:
            with self.subTest(text=text):
                self.assertEqual(encode(text), expected)

    def test_refactored_agrees_with_original(self):
        extra = ["a", "ab" * 5, "x" * 50, "aabbaabb", "\n\n\t"]
        for text in [t for t, _ in FIXTURES] + extra:
            with self.subTest(text=text):
                self.assertEqual(encode(text), encode_original(text))


class RunLengthAtTest(unittest.TestCase):
    def test_extracted_responsibility(self):
        self.assertEqual(run_length_at("aaabbc", 0), 3)
        self.assertEqual(run_length_at("aaabbc", 1), 2)
        self.assertEqual(run_length_at("aaabbc", 3), 2)
        self.assertEqual(run_length_at("aaabbc", 5), 1)


class FreshProcessTest(unittest.TestCase):
    def test_script_runs_in_fresh_process(self):
        result = subprocess.run(
            [sys.executable, "-I", str(HERE / "example.py"), "aaabbc"],
            stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=30)
        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stdout, "'aaabbc' -> [('a', 3), ('b', 2), ('c', 1)]\n")


if __name__ == "__main__":
    unittest.main()
