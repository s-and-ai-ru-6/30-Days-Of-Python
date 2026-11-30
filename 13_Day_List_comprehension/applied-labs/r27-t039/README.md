# Day 13 Applied Lab (R27-T039): Filtered Comprehension — Input-Scale Experiment

## What this lab shows

This lab builds on **Day 13 — List Comprehension** (`13_Day_List_comprehension/13_list_comprehension.md`). The lesson shows `[i for i in numbers if i % 2 == 0]`. Here the same idea, a comprehension with an `if` filter, creates a **dictionary** instead of a list. It then checks the function on three input sizes and reports how much work was done.

## Problem

Write `even_squares(numbers)` so that each **even** integer becomes a key and its **square** becomes the value. Odd integers are skipped.

| Input | Output |
|---|---|
| `[-2, -1, 0, 1, 2]` | `{-2: 4, 0: 0, 2: 4}` |
| `[1, 3, 5]` (odd only) | `{}` |
| `[]` | `{}` |

## How it works

```python
def even_squares(numbers):
    return {n: n * n for n in numbers if n % 2 == 0}
```

- `for n in numbers` looks at each item once.
- `if n % 2 == 0` keeps only even numbers. This also works for negative numbers and `0` (`-2 % 2` is `0`).
- `n: n * n` stores the number as the key and its square as the value.

The function only reads `numbers`. It builds a brand-new dictionary, so the original list is never changed. If an even number appears twice, it is stored once because dictionary keys are unique.

## Input-scale experiment

Three fixed input sizes are used: **10, 100 and 1,000** consecutive integers, starting at `-(size // 2)` (for example, size 10 is `-5 … 4`). There is no randomness, so every run is identical.

For each size, the code reports:
- **Elements checked**: how many input numbers the comprehension looked at (once each).
- **Evens inserted**: how many of them are even (counted with a separate plain loop, not from the function's output).
- **Dictionary entries**: `len()` of the returned dictionary.

| Input size | Elements checked | Evens inserted | Dictionary entries |
|---:|---:|---:|---:|
| 10 | 10 | 5 | 5 |
| 100 | 100 | 50 | 50 |
| 1,000 | 1,000 | 500 | 500 |

### What the experiment demonstrates

- Every input element is checked exactly once, so **10 times more input means 10 times more checks**.
- Every even element produces one entry, so entries also grow 10 times (and are half the input here, because every second integer is even and no value repeats).
- The tests assert every expected count and every dictionary entry. They do **not** measure time, so nothing here claims one size is faster or slower.

## Run the example

```bash
python3 13_Day_List_comprehension/applied-labs/r27-t039/example.py
```

## Run the tests

```bash
python3 -m unittest discover -s 13_Day_List_comprehension/applied-labs/r27-t039 -p "test_*.py"
```

The command exits with a nonzero status if any assertion fails. No third-party packages are needed.
