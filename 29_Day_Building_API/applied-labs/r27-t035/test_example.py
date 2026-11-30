import io
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
import venv
from contextlib import redirect_stderr
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from example import count_words, main  # noqa: E402

FIXTURES = json.loads((HERE / "fixtures.json").read_text(encoding="utf-8"))
EXPECTED = [(0, f"{case['expected']}\n") for case in FIXTURES]


def fake_storage(files):
    """In-memory stand-in for read_file()."""
    def read(path):
        if path not in files:
            raise FileNotFoundError(path)
        return files[path]
    return read


def run(cmd, cwd):
    result = subprocess.run(cmd, cwd=cwd, stdin=subprocess.DEVNULL,
                            capture_output=True, text=True, timeout=60)
    return result.returncode, result.stdout


class CountWordsTest(unittest.TestCase):
    def test_fixture_cases(self):
        for case in FIXTURES:
            with self.subTest(text=case["input"]):
                self.assertEqual(count_words(case["input"]), case["expected"])


class MainInjectionTest(unittest.TestCase):
    def call(self, argv, **injected):
        out = io.StringIO()
        code = main(argv, stdout=out, **injected)
        return code, out.getvalue()

    def test_text_arguments(self):
        self.assertEqual(self.call(["a", "b", "a"]), (0, "3\n"))
        self.assertEqual(self.call(["a b a"]), (0, "3\n"))

    def test_stdin(self):
        self.assertEqual(self.call([], stdin=io.StringIO("a b a")), (0, "3\n"))

    def test_injected_storage(self):
        files = {f"case{i}.txt": c["input"] for i, c in enumerate(FIXTURES)}
        results = [self.call(["--file", name], read=fake_storage(files))
                   for name in files]
        self.assertEqual(results, EXPECTED)

    def test_missing_file_exits_nonzero(self):
        err = io.StringIO()
        with self.assertRaises(SystemExit) as caught, redirect_stderr(err):
            self.call(["--file", "nope.txt"], read=fake_storage({}))
        self.assertEqual(caught.exception.code, 1)
        self.assertIn("cannot read nope.txt", err.getvalue())


class IsolatedRunsTest(unittest.TestCase):
    def run_fixture_once(self):
        """Fresh interpreter (-I) per case, in a throwaway working directory."""
        with tempfile.TemporaryDirectory() as tmp:
            results = []
            for i, case in enumerate(FIXTURES):
                path = Path(tmp, f"case{i}.txt")
                path.write_text(case["input"], encoding="utf-8")
                results.append(run([sys.executable, "-I", str(HERE / "example.py"),
                                    "--file", path.name], cwd=tmp))
            return results

    def test_two_isolated_runs_agree(self):
        first, second = self.run_fixture_once(), self.run_fixture_once()
        self.assertEqual(first, second)
        self.assertEqual(first, EXPECTED)


class InstalledCliTest(unittest.TestCase):
    def test_installed_cli_outside_source_dir(self):
        with tempfile.TemporaryDirectory() as tmp:
            # Install a copy so pip's build/ and *.egg-info never land in the repo.
            src = Path(tmp, "src")
            shutil.copytree(HERE, src, ignore=shutil.ignore_patterns(
                "__pycache__", "build", "*.egg-info"))
            env_dir = Path(tmp, "venv")
            venv.create(env_dir, with_pip=True)
            bin_dir = env_dir / ("Scripts" if os.name == "nt" else "bin")
            install = subprocess.run(
                [str(bin_dir / "python"), "-m", "pip", "install", "--quiet", str(src)],
                stdin=subprocess.DEVNULL, capture_output=True, text=True)
            if install.returncode != 0:
                self.skipTest(f"pip install failed (offline?): {install.stderr[-300:]}")

            elsewhere = Path(tmp, "elsewhere")
            elsewhere.mkdir()
            wordcount = str(bin_dir / "wordcount")
            self.assertEqual(run([wordcount, "a", "b", "a"], elsewhere), (0, "3\n"))
            self.assertEqual(run([wordcount, "a b a"], elsewhere), (0, "3\n"))
            code, out = run([wordcount, "--help"], elsewhere)
            self.assertEqual(code, 0)
            self.assertIn("usage: wordcount", out)


if __name__ == "__main__":
    unittest.main()
