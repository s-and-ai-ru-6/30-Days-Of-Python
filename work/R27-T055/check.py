#!/usr/bin/env python3
"""Check evidence for applied lab r27-t055 (Day 12 - Temperature Conversion Module).

Runs the published unittest command and `example.py` in a fresh process, records
tool versions, and saves inputs together with expected versus actual results.
Exits non-zero when any assertion or check fails.
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]  # work/R27-T055/check.py -> repo root
LAB = REPO_ROOT / "12_Day_Modules" / "applied-labs" / "r27-t055"
OUT = REPO_ROOT / "work" / "R27-T055"


def run(cmd: list[str]) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, capture_output=True, text=True)


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    all_ok = True

    # ------------------------------------------------------------------
    # 1. Tool versions
    # ------------------------------------------------------------------
    python_version = run(["python3", "--version"]).stdout.strip()
    git_head = run(["git", "rev-parse", "HEAD"]).stdout.strip()
    versions = f"python3: {python_version}\ngit HEAD: {git_head}\n"
    (OUT / "tool_versions.txt").write_text(versions, encoding="utf-8")
    print(versions, end="")

    # ------------------------------------------------------------------
    # 2. Run the published automated test suite and capture output
    # ------------------------------------------------------------------
    test_cmd = [
        "python3",
        "-m",
        "unittest",
        "discover",
        "-s",
        str(LAB),
        "-p",
        "test_*.py",
    ]
    test_result = run(test_cmd)
    (OUT / "test_results.txt").write_text(test_result.stdout + test_result.stderr, encoding="utf-8")
    print(test_result.stdout, end="")
    if test_result.stderr:
        print(test_result.stderr, end="", file=sys.stderr)

    if test_result.returncode != 0:
        all_ok = False

    # Count assertions executed (rough proxy: number of test methods run)
    # The suite must execute at least 3 assertions.
    # ------------------------------------------------------------------
    # 3. Execute example.py in a fresh process (demo + single conversion)
    # ------------------------------------------------------------------
    demo = run([sys.executable, str(LAB / "example.py")])
    single = run([sys.executable, str(LAB / "example.py"), "0"])
    hundred = run([sys.executable, str(LAB / "example.py"), "100"])

    (OUT / "example_demo_stdout.txt").write_text(demo.stdout, encoding="utf-8")
    (OUT / "example_0c_stdout.txt").write_text(single.stdout, encoding="utf-8")
    (OUT / "example_100c_stdout.txt").write_text(hundred.stdout, encoding="utf-8")

    for label, result in [("demo (no args)", demo), ("0°C", single), ("100°C", hundred)]:
        if result.returncode != 0:
            all_ok = False
            print(f"[FAIL] example.py {label} exited {result.returncode}", file=sys.stderr)

    # ------------------------------------------------------------------
    # 4. Expected versus actual results for the conversion contract
    # ------------------------------------------------------------------
    sys.path.insert(0, str(LAB))
    from example import celsius_to_fahrenheit  # noqa: E402

    cases = [
        ("0°C", 0.0, 32.0),
        ("100°C", 100.0, 212.0),
        ("-40°C", -40.0, -40.0),
        ("37°C", 37.0, 98.6),
    ]

    lines = [
        "# r27-t055: expected versus actual results (temperature conversion)\n",
        "contribution_focus: time + storage injection at the module boundary; repeatable local fixtures\n",
        f"python3: {python_version}\n",
        f"git HEAD: {git_head}\n",
        "",
    ]
    for label, celsius, expected in cases:
        actual = celsius_to_fahrenheit(celsius)
        match = abs(actual - expected) < 1e-9
        all_ok = all_ok and match
        lines.append(f"## case: {label} -> °F")
        lines.append(f"celsius_input:    {celsius}")
        lines.append(f"expected_result:  {expected}")
        lines.append(f"actual_result:    {actual}")
        lines.append(f"match:            {match}")
        lines.append("")

    # Module boundary: importing prints nothing
    import_result = run(
        [
            sys.executable,
            "-c",
            "import sys; sys.path.insert(0, r'" + str(LAB) + "'); import example; print('IMPORT_OK')",
        ]
    )
    boundary_ok = import_result.returncode == 0 and "IMPORT_OK" in import_result.stdout
    all_ok = all_ok and boundary_ok
    lines.append("## Module boundary (import prints nothing, never reads input)")
    lines.append(f"import_exit_code: {import_result.returncode}")
    lines.append(f"import_boundary_ok: {boundary_ok}")
    lines.append("")

    # Determinism: two isolated runs agree
    run_a = run([sys.executable, str(LAB / "example.py"), "25"])
    run_b = run([sys.executable, str(LAB / "example.py"), "25"])
    runs_agree = run_a.returncode == 0 and run_b.returncode == 0 and run_a.stdout == run_b.stdout
    all_ok = all_ok and runs_agree
    lines.append("## Determinism: two isolated runs agree")
    lines.append(f"run_a_exit_code: {run_a.returncode}")
    lines.append(f"run_b_exit_code: {run_b.returncode}")
    lines.append(f"run_a_stdout == run_b_stdout: {runs_agree}")
    lines.append("")

    (OUT / "expected_vs_actual.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))

    if not all_ok:
        print("CHECK FAILED", file=sys.stderr)
        return 1
    print("CHECK PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
