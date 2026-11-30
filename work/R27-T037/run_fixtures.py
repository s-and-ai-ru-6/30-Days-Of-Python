"""Print one tab-separated line per fixture case: label, expected, actual.

Each case runs in its own fresh `python -I` process. Usage: run_fixtures.py LAB_DIR
"""
import json
import subprocess
import sys

CASE = """import json, sys
sys.path.insert(0, sys.argv[1])
from example import DEFAULTS, ALLOWED, merge_options
try:
    print(merge_options(DEFAULTS, ALLOWED, **json.loads(sys.argv[2])))
except TypeError as error:
    print("TypeError:", error)"""

lab = sys.argv[1]
with open(f"{lab}/fixtures.json", encoding="utf-8") as f:
    cases = json.load(f)
for case in cases:
    expected = f"TypeError: {case['error']}" if "error" in case else str(case["expected"])
    actual = subprocess.run([sys.executable, "-I", "-c", CASE, lab, json.dumps(case["overrides"])],
                            capture_output=True, text=True).stdout.strip()
    args = "".join(f", {key}={value!r}" for key, value in case["overrides"].items())
    print(f"merge_options(DEFAULTS, ALLOWED{args})", expected, actual, sep="\t")
