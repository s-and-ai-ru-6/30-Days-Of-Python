# R27-T030: Arithmetic report refactor

This added activity uses Day 1 arithmetic to practice a small refactor while preserving observable behavior.

## Captured behavior and refactor

The working version calculated the three values inline. For `(7, 3)` it produced a sum of `10`, a difference of `4`, and a product of `21`; for `(0, 0)` it produced zeros. The refactored example extracts that responsibility into `calculate_arithmetic_report(first, second)`, which returns the same named fields in a dictionary.

## Inputs and expected results

| Inputs | Expected report |
| --- | --- |
| `(7, 3)` | `{'sum': 10, 'difference': 4, 'product': 21}` |
| `(0, 0)` | `{'sum': 0, 'difference': 0, 'product': 0}` |

Run the example from the repository root with:

```sh
python3 applied-labs/r27-t030/example.py
```

Run the focused regression tests from the repository root with:

```sh
python3 -m unittest discover -s ./applied-labs/r27-t030 -p "test_*.py"
```
