# Day 6 Applied Lab (R27-T042): Coordinate Tuples — Boundary-Focused Lab

## Overview

This applied lab builds on **Day 6 — Tuples** (`06_Day_Tuples/06_tuples.md`) by implementing `translate_points(points, dx, dy)` in `example.py`. It translates a tuple of 2D `(x, y)` coordinate tuples by `(dx, dy)` and returns a new tuple without mutating the original input.

## Example

```python
from example import translate_points

points = ((1, 2), (3, 4))
result = translate_points(points, 2, -1)
# result == ((3, 1), (5, 3))
# points == ((1, 2), (3, 4))  (unchanged)
```

## Boundary Conditions & Invalid-Input Contract

Grounded in the Day 6 lesson on tuple immutability (`TypeError: 'tuple' object does not support item assignment`) and empty tuples (`empty_tuple = ()` / `tuple()`):

1. **Immutability Boundary:** Because tuples are unchangeable in Python, `translate_points` always constructs and returns a new outer `tuple` of new 2-element `(x, y)` tuples. The original `points` tuple and its inner tuples are never modified.
2. **Empty Input Boundary:** Passing an empty tuple `()` is valid and returns `()`.
3. **Zero & Single-Point Boundary:** Translating by `(0, 0)` returns a new tuple with equal coordinates; a single-point tuple `((x, y),)` returns `((x + dx, y + dy),)`.
4. **Invalid-Input Contract:**
   - `points` is not a `tuple` (e.g., `list`, `None`, `str`) → raises `TypeError`.
   - Any element in `points` is not a `tuple` → raises `TypeError`.
   - Any point tuple does not have length `2` (e.g., `()`, `(1,)`, `(1, 2, 3)`) → raises `ValueError`.
   - Any coordinate or offset (`dx`, `dy`) is not an `int` or `float`, or is a `bool` → raises `TypeError`.
   - Any coordinate or offset is non-finite (`NaN`, `inf`, `-inf`) → raises `ValueError`.

## Running the Example and Tests

Run the example in a fresh Python process:

```bash
python3 06_Day_Tuples/applied-labs/r27-t042/example.py
```

Run the automated test suite:

```bash
python3 -m unittest discover -s 06_Day_Tuples/applied-labs/r27-t042 -p "test_*.py"
```
