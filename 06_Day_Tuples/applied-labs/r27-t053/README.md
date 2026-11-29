# Applied Lab r27-t053 — 2D Point Translation with Immutable Tuples (Day 6)

A reference-comparison teaching-extension activity for **Day 6 - Tuples**.
It is an **added activity, not one of the original numbered exercises**, and
it does not define an exercise level.

## What it does

Translates a tuple of 2D points by a shift vector `(dx, dy)`, returning new
tuples for both the coordinate pairs and the outer collection.

Because tuples are immutable in Python, the input tuples remain completely
unchanged. All data is local and only the Python standard library is used.

## Contract

| points | shift `(dx, dy)` | expected result |
|---|---|---|
| `((1, 2), (3, 4))` | `(2, -1)` | `((3, 1), (5, 3))` |
| `((0, 0),)` | `(0, 0)` | `((0, 0),)` |
| `((-2, 5), (4, -3))` | `(3, 2)` | `((1, 7), (7, -1))` |
| `()` | `(10, -5)` | `()` |

## Contribution focus: Reference comparison

This lab focuses on independent verification and reference comparison:
1. **Independent expected-result table**: An explicit fixture table defines
   the expected outputs independently from the transformation logic.
2. **Simpler reference implementation**: A step-by-step loop reference
   implementation (`reference_translate_points`) is maintained alongside the
   primary comprehension implementation (`translate_points`).
3. **Comparison**: Both the runnable example and the unit test suite
   directly compare the primary implementation against both the expected-result
   table and the reference implementation.
4. **Immutability verification**: Tests confirm that the original tuple and its
   nested coordinate tuples remain unchanged.

## Run

```sh
# Example demonstration
python3 06_Day_Tuples/applied-labs/r27-t053/example.py

# Test suite (the published automated check)
python3 -m unittest discover -s 06_Day_Tuples/applied-labs/r27-t053 -p "test_*.py"
```
