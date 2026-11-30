#!/usr/bin/env python3
"""Check evidence for applied lab r27-t052.

Runs the published unittest command, records tool versions, and saves
inputs together with expected versus actual results. Exits non-zero when
any assertion fails.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]  # work/R27-T052/check.py -> repo root
LAB = REPO_ROOT / "24_Day_Statistics" / "applied-labs" / "r27-t052"
OUT = REPO_ROOT / "work" / "R27-T052"


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)

    # Tool versions.
    python_version = subprocess.run(
        ["python3", "--version"], capture_output=True, text=True
    ).stdout.strip()
    (OUT / "tool_versions.txt").write_text(python_version + "\n", encoding="utf-8")

    # Run the published automated check and capture its output.
    result = subprocess.run(
        [
            "python3",
            "-m",
            "unittest",
            "discover",
            "-s",
            str(LAB),
            "-p",
            "test_*.py",
        ],
        capture_output=True,
        text=True,
    )
    (OUT / "test_results.txt").write_text(result.stdout + result.stderr, encoding="utf-8")
    print(result.stdout, end="")
    if result.stderr:
        print(result.stderr, end="", file=sys.stderr)

    # Expected versus actual results for every fixture case.
    sys.path.insert(0, str(LAB))
    from example import summarize  # noqa: E402  (import after path insert)

    fixture = [
        # (observations, expected)
        ([1, None, 3, 5], {"count": 3, "missing_count": 1, "mean": 3, "median": 3}),
        ([None, None], {"count": 0, "missing_count": 2, "mean": None, "median": None}),
        ([], {"count": 0, "missing_count": 0, "mean": None, "median": None}),
    ]

    lines = ["# r27-t052: expected versus actual results\n"]
    all_match = True
    for observations, expected in fixture:
        actual = summarize(observations)
        match = actual == expected
        all_match = all_match and match
        lines.append(f"## input: {observations!r}")
        lines.append(f"expected: {expected}")
        lines.append(f"actual:   {actual}")
        lines.append(f"match:    {match}")
        lines.append("")

    (OUT / "expected_vs_actual.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")

    if result.returncode != 0 or not all_match:
        print("CHECK FAILED", file=sys.stderr)
        return 1
    print("CHECK PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
