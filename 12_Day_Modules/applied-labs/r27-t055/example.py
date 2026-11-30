"""Applied Lab r27-t055: Day 12 - Module boundary — deterministic fixture lab (temperature conversion).

Splits temperature conversion into an importable module and a CLI protected by a
``if __name__ == "__main__"`` guard.

Contract (temperature conversion):
    * 0°C  -> 32°F
    * 100°C -> 212°F
    * F = C * 9/5 + 32

Module boundary guarantees:
    * Importing this module prints nothing and never reads input.
    * All input/print happens only inside the CLI main guard.

Contribution focus (Day 12 topic: modules / stdlib):
    * Injects **time** (UTC timestamp on every conversion event) and **storage**
      (a local JSON history file) where conversions are used.
    * Uses repeatable local fixtures (``CONVERSION_FIXTURE``).
    * Two isolated runs agree: the conversion function is pure and deterministic,
      so identical inputs always produce identical outputs.

Only the Python standard library and small local data are used.
"""

from __future__ import annotations

import json
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List

# ---------------------------------------------------------------------------
# Local storage for conversion history (contribution focus: storage + time)
# ---------------------------------------------------------------------------
DEFAULT_HISTORY_FILE = Path(__file__).resolve().parent / "conversion_history.json"


def celsius_to_fahrenheit(celsius: float) -> float:
    """Convert a temperature from degrees Celsius to degrees Fahrenheit.

    Parameters:
        celsius: Temperature in degrees Celsius.

    Returns:
        Temperature in degrees Fahrenheit: ``F = C * 9/5 + 32``.

    Examples:
        >>> celsius_to_fahrenheit(0)
        32.0
        >>> celsius_to_fahrenheit(100)
        212.0
    """
    return celsius * 9.0 / 5.0 + 32.0


def fahrenheit_to_celsius(fahrenheit: float) -> float:
    """Convert a temperature from degrees Fahrenheit to degrees Celsius."""
    return (fahrenheit - 32.0) * 5.0 / 9.0


def load_history(history_path: Path = DEFAULT_HISTORY_FILE) -> List[Dict[str, Any]]:
    """Load conversion history from local JSON storage."""
    if not history_path.exists():
        return []
    try:
        with history_path.open("r", encoding="utf-8") as f:
            data = json.load(f)
        return data if isinstance(data, list) else []
    except (json.JSONDecodeError, OSError):
        return []


def save_history(
    history: List[Dict[str, Any]], history_path: Path = DEFAULT_HISTORY_FILE
) -> None:
    """Save conversion history to local JSON storage."""
    with history_path.open("w", encoding="utf-8") as f:
        json.dump(history, f, indent=2)


def record_conversion(
    celsius: float, fahrenheit: float, history_path: Path = DEFAULT_HISTORY_FILE
) -> Dict[str, Any]:
    """Record a conversion event with a UTC timestamp to local storage.

    Contribution focus: injects **time** (``recorded_at_utc``) and **storage**
    (local JSON history file) where conversions are used.

    Returns:
        The recorded conversion event dictionary.
    """
    record: Dict[str, Any] = {
        "celsius": celsius,
        "fahrenheit": fahrenheit,
        "recorded_at_utc": datetime.now(timezone.utc).isoformat(),
    }
    history = load_history(history_path)
    history.append(record)
    save_history(history, history_path)
    return record


# ---------------------------------------------------------------------------
# Repeatable local fixture: deterministic conversion cases
# ---------------------------------------------------------------------------
CONVERSION_FIXTURE: List[Dict[str, Any]] = [
    {"celsius": 0.0, "fahrenheit": 32.0},
    {"celsius": 100.0, "fahrenheit": 212.0},
    {"celsius": -40.0, "fahrenheit": -40.0},
    {"celsius": 37.0, "fahrenheit": 98.6},
]


def run_demo(
    history_path: Path = DEFAULT_HISTORY_FILE,
) -> List[Dict[str, Any]]:
    """Demonstrate the module: convert fixtures, print results, record to storage.

    Returns:
        The list of (celsius, fahrenheit) result pairs produced.
    """
    print("=== Applied Lab r27-t055: Temperature Conversion Module ===")
    results: List[Dict[str, Any]] = []
    for case in CONVERSION_FIXTURE:
        c = case["celsius"]
        expected_f = case["fahrenheit"]
        actual_f = celsius_to_fahrenheit(c)
        record_conversion(c, actual_f, history_path)
        results.append({"celsius": c, "fahrenheit": actual_f})
        print(f"{c}°C -> {actual_f}°F (expected {expected_f}°F)")
    return results


# ---------------------------------------------------------------------------
# CLI — only runs under the main guard; importing the module never reaches here.
# ---------------------------------------------------------------------------
def main(argv: List[str] | None = None) -> int:
    """Command-line entry point.

    Usage:
        python example.py                # run the deterministic fixture demo
        python example.py <celsius>      # convert a single value
    """
    args = sys.argv[1:] if argv is None else argv
    if len(args) == 0:
        run_demo()
        return 0
    if len(args) != 1:
        print("Usage: python example.py <celsius>", file=sys.stderr)
        return 2
    try:
        celsius = float(args[0])
    except ValueError:
        print(f"Error: <celsius> must be a number, got: {args[0]!r}", file=sys.stderr)
        return 2

    fahrenheit = celsius_to_fahrenheit(celsius)
    record_conversion(celsius, fahrenheit)
    print(f"{celsius}°C = {fahrenheit}°F")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
