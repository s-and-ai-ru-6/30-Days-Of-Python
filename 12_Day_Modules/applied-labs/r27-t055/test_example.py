"""Unit tests for Applied Lab r27-t055: Temperature Conversion Module (Day 12).

Covers the conversion contract, edge cases, invalid CLI input, the module
boundary (importing prints nothing and never reads input), the contribution
focus (time + storage injection), and determinism (two isolated runs agree).
"""

from __future__ import annotations

import io
import json
import os
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

# Ensure the lab directory is importable when run from anywhere.
LAB_DIR = Path(__file__).resolve().parent
if str(LAB_DIR) not in sys.path:
    sys.path.insert(0, str(LAB_DIR))

from example import (  # noqa: E402
    CONVERSION_FIXTURE,
    celsius_to_fahrenheit,
    fahrenheit_to_celsius,
    load_history,
    record_conversion,
    save_history,
)


class TestCelsiusToFahrenheitContract(unittest.TestCase):
    """Test the core temperature conversion contract and edge cases."""

    def test_zero_celsius_to_fahrenheit(self) -> None:
        """0°C must convert to 32°F (contract requirement)."""
        self.assertEqual(celsius_to_fahrenheit(0), 32.0)
        self.assertEqual(celsius_to_fahrenheit(0.0), 32.0)

    def test_hundred_celsius_to_fahrenheit(self) -> None:
        """100°C must convert to 212°F (contract requirement)."""
        self.assertEqual(celsius_to_fahrenheit(100), 212.0)

    def test_negative_forty_parity(self) -> None:
        """-40°C must convert to -40°F (the parity point)."""
        self.assertEqual(celsius_to_fahrenheit(-40), -40.0)

    def test_body_temperature(self) -> None:
        """37°C must convert to 98.6°F (approx. body temperature)."""
        self.assertAlmostEqual(celsius_to_fahrenheit(37), 98.6, places=1)

    def test_fixture_determinism(self) -> None:
        """Every fixture case must convert to its expected value (repeatable local fixture)."""
        for case in CONVERSION_FIXTURE:
            result = celsius_to_fahrenheit(case["celsius"])
            self.assertAlmostEqual(result, case["fahrenheit"], places=6)

    def test_fahrenheit_to_celsius_inverse(self) -> None:
        """fahrenheit_to_celsius must invert celsius_to_fahrenheit."""
        self.assertAlmostEqual(fahrenheit_to_celsius(32.0), 0.0, places=6)
        self.assertAlmostEqual(fahrenheit_to_celsius(212.0), 100.0, places=6)
        self.assertAlmostEqual(fahrenheit_to_celsius(celsius_to_fahrenheit(25.0)), 25.0, places=6)

    def test_formula(self) -> None:
        """The conversion must follow F = C * 9/5 + 32 exactly."""
        c = 23.0
        expected = c * 9.0 / 5.0 + 32.0
        self.assertEqual(celsius_to_fahrenheit(c), expected)


class TestModuleBoundary(unittest.TestCase):
    """Test that importing the module prints nothing and never reads input."""

    def test_import_prints_nothing(self) -> None:
        """Importing the module must not write to stdout (module boundary)."""
        buffer = io.StringIO()
        # Remove any previously imported copy to test a fresh import.
        sys.modules.pop("example", None)
        with redirect_stdout(buffer):
            with patch.dict(sys.modules, {}, clear=False):
                import example  # noqa: F401  (import boundary check)
        self.assertEqual(buffer.getvalue(), "")

    def test_public_functions_exist(self) -> None:
        """The public conversion functions must be importable attributes."""
        self.assertTrue(callable(celsius_to_fahrenheit))
        self.assertTrue(callable(fahrenheit_to_celsius))


class TestCLIMainGuard(unittest.TestCase):
    """Test the CLI guarded by ``if __name__ == "__main__"``."""

    def run_cli(self, args: list[str]) -> subprocess.CompletedProcess:
        """Run example.py as a fresh process with the given CLI args."""
        return subprocess.run(
            [sys.executable, str(LAB_DIR / "example.py"), *args],
            capture_output=True,
            text=True,
        )

    def test_cli_zero_celsius(self) -> None:
        """CLI: 0°C must print 32°F and exit zero."""
        result = self.run_cli(["0"])
        self.assertEqual(result.returncode, 0)
        self.assertIn("32.0", result.stdout)
        self.assertEqual(result.stderr, "")

    def test_cli_hundred_celsius(self) -> None:
        """CLI: 100°C must print 212°F and exit zero."""
        result = self.run_cli(["100"])
        self.assertEqual(result.returncode, 0)
        self.assertIn("212.0", result.stdout)

    def test_cli_negative_forty(self) -> None:
        """CLI: -40°C must print -40°F."""
        result = self.run_cli(["-40"])
        self.assertEqual(result.returncode, 0)
        self.assertIn("-40.0", result.stdout)

    def test_cli_no_argument_runs_demo(self) -> None:
        """CLI with no argument must run the deterministic demo and exit zero."""
        result = self.run_cli([])
        self.assertEqual(result.returncode, 0)
        self.assertIn("0.0°C -> 32.0°F", result.stdout)
        self.assertIn("100.0°C -> 212.0°F", result.stdout)

    def test_cli_invalid_input_exits_nonzero(self) -> None:
        """CLI with a non-numeric argument must exit non-zero."""
        result = self.run_cli(["not-a-number"])
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Error", result.stderr)

    def test_cli_too_many_arguments_exits_nonzero(self) -> None:
        """CLI with too many arguments must exit non-zero."""
        result = self.run_cli(["0", "100"])
        self.assertNotEqual(result.returncode, 0)


class TestTimeAndStorageInjection(unittest.TestCase):
    """Test the contribution focus: time + storage injected where conversions are used."""

    def test_record_conversion_persists_to_temp_storage(self) -> None:
        """record_conversion must append an event with a UTC timestamp to local JSON storage."""
        with tempfile.TemporaryDirectory() as tmpdir:
            history_path = Path(tmpdir) / "history.json"
            record = record_conversion(0.0, 32.0, history_path=history_path)

            self.assertEqual(record["celsius"], 0.0)
            self.assertEqual(record["fahrenheit"], 32.0)
            self.assertIn("recorded_at_utc", record)

            saved = load_history(history_path)
            self.assertEqual(len(saved), 1)
            self.assertEqual(saved[0]["celsius"], 0.0)
            self.assertEqual(saved[0]["fahrenheit"], 32.0)

            # A second call appends (storage grows deterministically).
            record_conversion(100.0, 212.0, history_path=history_path)
            self.assertEqual(len(load_history(history_path)), 2)

    def test_load_history_missing_file_returns_empty(self) -> None:
        """load_history must return an empty list when the storage file does not exist."""
        with tempfile.TemporaryDirectory() as tmpdir:
            missing = Path(tmpdir) / "does-not-exist.json"
            self.assertEqual(load_history(missing), [])

    def test_save_and_load_roundtrip(self) -> None:
        """save_history followed by load_history must round-trip the data."""
        with tempfile.TemporaryDirectory() as tmpdir:
            history_path = Path(tmpdir) / "roundtrip.json"
            data = [{"celsius": 0.0, "fahrenheit": 32.0}]
            save_history(data, history_path)
            self.assertEqual(load_history(history_path), data)


class TestDeterminismTwoRunsAgree(unittest.TestCase):
    """Test that two isolated runs agree (the conversion is pure and deterministic)."""

    def test_pure_function_repeatable(self) -> None:
        """Repeated calls with identical input must return identical output."""
        first = celsius_to_fahrenheit(37.0)
        second = celsius_to_fahrenheit(37.0)
        self.assertEqual(first, second)

    def test_two_isolated_processes_agree(self) -> None:
        """Two isolated fresh processes must produce the same CLI output for the same input."""
        script = str(LAB_DIR / "example.py")
        run1 = subprocess.run([sys.executable, script, "25"], capture_output=True, text=True)
        run2 = subprocess.run([sys.executable, script, "25"], capture_output=True, text=True)
        self.assertEqual(run1.returncode, 0)
        self.assertEqual(run2.returncode, 0)
        self.assertEqual(run1.stdout, run2.stdout)


if __name__ == "__main__":
    unittest.main()
