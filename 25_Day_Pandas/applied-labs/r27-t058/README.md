# Applied Lab R27-T058: Small CSV Analysis — Failure-and-Recovery Lab

## Overview
This added activity extends Day 25 (Pandas / tabular CSV analysis) by grouping category-amount CSV rows to compute `count` and `sum` per category while explicitly reporting malformed rows by 1-based line number instead of silently dropping them.

## Failure-and-Recovery Behavior
1. **Empty / Error State:** An empty CSV stream produces `state = "empty"` with empty category totals rather than crashing.
2. **Inline Recovery Without Restart:** When line 2 has a malformed amount (`B,not_a_number`), the parser records `{"line": 2, "reason": "malformed_amount:not_a_number"}` and continues processing lines 3 and 4 (`A,3` and `B,4`), yielding `A(count=2, sum=5)` and `B(count=1, sum=4)`.

## Run & Test
```bash
python3 25_Day_Pandas/applied-labs/r27-t058/example.py
python3 -m unittest discover -s 25_Day_Pandas/applied-labs/r27-t058 -p "test_*.py"
```
