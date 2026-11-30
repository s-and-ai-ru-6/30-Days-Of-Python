#!/usr/bin/env python3
"""Check evidence for applied lab r27-t050.

Runs the published unittest command, records tool versions, and saves
inputs together with expected versus actual results and contribution-focus
mutant checks. Exits non-zero when any assertion fails.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]  # work/R27-T050/check.py -> repo root
LAB = REPO_ROOT / "08_Day_Dictionaries" / "applied-labs" / "r27-t050"
OUT = REPO_ROOT / "work" / "R27-T050"


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)

    # 1. Tool versions
    python_version = subprocess.run(
        ["python3", "--version"], capture_output=True, text=True
    ).stdout.strip()
    (OUT / "tool_versions.txt").write_text(python_version + "\n", encoding="utf-8")

    # 2. Run published automated check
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

    # 3. Expected versus actual results for every fixture case
    sys.path.insert(0, str(LAB))
    from example import (  # noqa: E402
        DECISIVE_CONDITION,
        EXPECTED_RESULTS,
        ONE_LINE_MUTANT,
        apply_stock_changes,
        apply_stock_changes_mutant,
    )

    lines = [
        "# r27-t050: expected versus actual results & contribution focus\n",
        f"decisive_condition: {DECISIVE_CONDITION}",
        f"one_line_mutant:    {ONE_LINE_MUTANT}\n",
    ]
    all_match = True

    for entry in EXPECTED_RESULTS:
        desc = entry["description"]
        init_stock = dict(entry["initial_stock"])
        changes = dict(entry["changes"])
        expected = entry["expected"]
        should_raise = entry["should_raise"]

        stock = dict(init_stock)
        raised = False
        actual = None
        error_msg = ""

        try:
            actual = apply_stock_changes(stock, changes)
        except ValueError as e:
            raised = True
            error_msg = str(e)
            actual = stock

        case_ok = (raised == should_raise) and (actual == expected)
        all_match = all_match and case_ok

        lines.append(f"## case: {desc}")
        lines.append(f"initial_stock:    {init_stock}")
        lines.append(f"changes:          {changes}")
        lines.append(f"expected_result:  {expected}")
        lines.append(f"should_raise:     {should_raise}")
        lines.append(f"actually_raised:  {raised} ({error_msg})")
        lines.append(f"final_stock:      {actual}")
        lines.append(f"case_passed:      {case_ok}")
        lines.append("")

    # 4. Contribution focus verification
    lines.append("## Contribution focus: decisive condition mutant verification")
    # Correct implementation raises on negative stock
    correct_stock = {"tea": 3}
    correct_raised = False
    try:
        apply_stock_changes(correct_stock, {"tea": -4})
    except ValueError:
        correct_raised = True

    # Mutant fails to raise on negative stock
    mutant_stock = {"tea": 3}
    mutant_raised = False
    try:
        apply_stock_changes_mutant(mutant_stock, {"tea": -4})
    except ValueError:
        mutant_raised = True

    mutant_check_ok = correct_raised and (not mutant_raised)
    all_match = all_match and mutant_check_ok

    lines.append(f"correct_raised_value_error: {correct_raised} (expected: True)")
    lines.append(f"mutant_raised_value_error:  {mutant_raised} (expected: False)")
    lines.append(f"mutant_stock_after:         {mutant_stock} (negative stock accepted)")
    lines.append(f"mutant_check_passed:        {mutant_check_ok}")
    lines.append("")

    (OUT / "expected_vs_actual.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")

    if result.returncode != 0 or not all_match:
        print("CHECK FAILED", file=sys.stderr)
        return 1
    print("CHECK PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
