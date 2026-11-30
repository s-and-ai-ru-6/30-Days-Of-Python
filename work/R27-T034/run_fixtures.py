"""Print one tab-separated line per fixture step: label, expected, actual, invariant.

Each step runs in its own fresh `python -I` process; the stock is carried
between steps as JSON. Usage: run_fixtures.py LAB_DIR
"""
import json
import subprocess
import sys

STEP = """import json, sys
sys.path.insert(0, sys.argv[1])
from example import apply_changes
stock, changes = json.loads(sys.argv[2]), json.loads(sys.argv[3])
try:
    print(json.dumps({"stock": apply_changes(stock, changes)}))
except ValueError as error:
    print(json.dumps({"stock": stock, "error": str(error)}))"""

lab = sys.argv[1]
with open(f"{lab}/fixtures.json", encoding="utf-8") as f:
    fixture = json.load(f)
stock = fixture["initial"]
for number, step in enumerate(fixture["steps"], 1):
    out = subprocess.run([sys.executable, "-I", "-c", STEP, lab, json.dumps(stock),
                          json.dumps(step["changes"])], capture_output=True, text=True).stdout
    result = json.loads(out)
    if "error" in step:
        expected = f"ValueError: {step['error']}; stock stays {stock}"
        actual = f"ValueError: {result.get('error')}; stock stays {result['stock']}"
        invariant = result["stock"] == stock
    else:
        expected, actual = str(step["expected"]), str(result["stock"])
        invariant = sum(result["stock"].values()) == sum(stock.values()) + sum(step["changes"].values())
    invariant = invariant and all(count >= 0 for count in result["stock"].values())
    print(f"step {number}: {step['changes']}", expected, actual, "holds" if invariant else "broken", sep="\t")
    stock = result["stock"]
