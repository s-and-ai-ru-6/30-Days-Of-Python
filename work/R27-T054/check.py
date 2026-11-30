#!/usr/bin/env python3
"""Check evidence for applied lab r27-t054.

Runs the published unittest command, records tool versions, and saves
inputs together with expected versus actual results and refactoring verification.
Exits non-zero when any assertion fails.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]  # work/R27-T054/check.py -> repo root
LAB = REPO_ROOT / "11_Day_Functions" / "applied-labs" / "r27-t054"
OUT = REPO_ROOT / "work" / "R27-T054"


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)

    # 1. Tool versions
    python_version = subprocess.run(
        ["python3", "--version"], capture_output=True, text=True
    ).stdout.strip()
    (OUT / "tool_versions.txt").write_text(python_version + "\n", encoding="utf-8")

    # 2. Run the published automated check and capture its output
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

    # 3. Expected versus actual results and refactoring verification for every fixture case
    sys.path.insert(0, str(LAB))
    from example import (  # noqa: E402
        EXPECTED_RESULTS,
        _initial_working_price,
        calculate_discounted_subtotal,
        price,
        validate_pricing_inputs,
    )

    lines = [
        "# r27-t054: expected versus actual results & refactoring verification\n",
        "contribution_focus: Refactoring — extracted helper responsibilities without changing public contract\n",
    ]
    all_match = True

    for entry in EXPECTED_RESULTS:
        desc = entry["description"]
        q = entry["quantity"]
        up = entry["unit_price"]
        disc = entry["discount"]
        expected = entry["expected"]
        should_raise = entry["should_raise"]

        raised = False
        error_msg = ""
        actual = None
        ref_actual = None

        try:
            actual = price(q, unit_price=up, discount=disc)
        except ValueError as e:
            raised = True
            error_msg = str(e)

        ref_raised = False
        try:
            ref_actual = _initial_working_price(q, unit_price=up, discount=disc)
        except ValueError:
            ref_raised = True

        case_ok = (raised == should_raise)
        if not should_raise:
            case_ok = case_ok and (actual == expected) and (actual == ref_actual)

        all_match = all_match and case_ok

        lines.append(f"## case: {desc}")
        lines.append(f"quantity:                  {q}")
        lines.append(f"unit_price:                {up}")
        lines.append(f"discount:                  {disc}")
        lines.append(f"expected_result:           {expected}")
        lines.append(f"should_raise_value_error:  {should_raise}")
        lines.append(f"actually_raised:           {raised} ({error_msg})")
        lines.append(f"actual_result:             {actual}")
        lines.append(f"baseline_result:           {ref_actual}")
        lines.append(f"refactoring_matches:       {actual == ref_actual if not should_raise else raised == ref_raised}")
        lines.append(f"case_passed:               {case_ok}")
        lines.append("")

    # 4. Keyword-only enforcement verification
    lines.append("## Keyword-only argument enforcement")
    kw_only_enforced = False
    try:
        price(3, 10, 0.1)  # type: ignore[call-arg]
    except TypeError:
        kw_only_enforced = True

    all_match = all_match and kw_only_enforced
    lines.append(f"positional_call_raised_type_error: {kw_only_enforced} (expected: True)")
    lines.append(f"keyword_only_check_passed:         {kw_only_enforced}")
    lines.append("")

    # 5. Extracted helper responsibilities verification
    lines.append("## Extracted helper responsibilities")
    helper_calc_val = calculate_discounted_subtotal(30.0, 0.1)
    helper_calc_ok = (helper_calc_val == 27.0)
    all_match = all_match and helper_calc_ok
    lines.append(f"calculate_discounted_subtotal(30.0, 0.1): {helper_calc_val} (expected: 27.0)")
    lines.append(f"helper_calculation_passed:               {helper_calc_ok}")
    lines.append("")

    (OUT / "expected_vs_actual.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")

    if result.returncode != 0 or not all_match:
        print("CHECK FAILED", file=sys.stderr)
        return 1
    print("CHECK PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
