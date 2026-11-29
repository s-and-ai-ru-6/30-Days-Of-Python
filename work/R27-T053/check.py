#!/usr/bin/env python3
"""Check evidence for applied lab r27-t053.

Runs the published unittest command, records tool versions, and saves
inputs together with expected versus actual results and reference comparisons.
Exits non-zero when any assertion fails.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]  # work/R27-T053/check.py -> repo root
LAB = REPO_ROOT / "06_Day_Tuples" / "applied-labs" / "r27-t053"
OUT = REPO_ROOT / "work" / "R27-T053"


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

    # Expected versus actual results and reference comparison for every fixture case.
    sys.path.insert(0, str(LAB))
    from example import (  # noqa: E402  (import after path insert)
        EXPECTED_RESULTS,
        reference_translate_points,
        translate_points,
    )

    lines = ["# r27-t053: expected versus actual results & reference comparison\n"]
    all_match = True
    for entry in EXPECTED_RESULTS:
        points = entry["points"]
        shift = entry["shift"]
        expected = entry["expected"]

        orig_copy = tuple(points)
        actual = translate_points(points, shift)
        reference = reference_translate_points(points, shift)

        match_expected = (actual == expected)
        match_ref = (actual == reference)
        input_unchanged = (points == orig_copy)

        case_ok = match_expected and match_ref and input_unchanged
        all_match = all_match and case_ok

        lines.append(f"## case: {entry['description']}")
        lines.append(f"input points:      {points}")
        lines.append(f"input shift:       {shift}")
        lines.append(f"expected:          {expected}")
        lines.append(f"actual:            {actual}")
        lines.append(f"reference:         {reference}")
        lines.append(f"matches_expected:  {match_expected}")
        lines.append(f"matches_reference: {match_ref}")
        lines.append(f"input_unchanged:   {input_unchanged}")
        lines.append("")

    (OUT / "expected_vs_actual.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")

    if result.returncode != 0 or not all_match:
        print("CHECK FAILED", file=sys.stderr)
        return 1
    print("CHECK PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
