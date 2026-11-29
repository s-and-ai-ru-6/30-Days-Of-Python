# Applied Lab R27-T059: Shipping Bands — State/Invariant Lab

## Overview
This added activity extends Day 9 (Conditionals) by mapping order totals into shipping cost bands (`>= 100` -> `0`, `>= 50` -> `5`, `< 50` -> `10`) while raising `ValueError` for negative totals.

## State & Invariant Contract
Across a sequence of cart updates (`49.99` -> `50.00` -> `99.99` -> `100.00`):
- **Band Invariant:** `shipping_cost` is always in `{0, 5, 10}` and never increases as `order_total` grows.
- **Accounting Invariant:** `grand_total == round(order_total + shipping_cost, 2)` at every step.

## Run & Test
```bash
python3 09_Day_Conditionals/applied-labs/r27-t059/example.py
python3 -m unittest discover -s 09_Day_Conditionals/applied-labs/r27-t059 -p "test_*.py"
```
