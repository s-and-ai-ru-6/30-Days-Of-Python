# Applied Lab r27-t052 — Statistics with Missing Values (Day 24)

A boundary-focused teaching-extension activity for **Day 24 - Statistics**.
It is an **added activity, not one of the original numbered exercises**, and
it does not define an exercise level.

## What it does

Calculates `count`, `missing_count`, `mean` and `median` for a list of numeric
observations where `None` marks a missing value. All data is local and only
the Python standard library is used (`statistics.mean` / `statistics.median`,
tying directly to the Day 24 "Statistics Module" topic).

## Contract

| observations        | count | missing_count | mean | median |
|---------------------|-------|---------------|------|--------|
| `[1, None, 3, 5]`   | 3     | 1             | 3    | 3      |
| `[None, None]`      | 0     | 2             | null | null   |
| `[]`                | 0     | 0             | null | null   |

## Boundary condition (focus of this lab)

Mean and median are defined only when at least one numeric observation is
present. The exact boundary is: when there are **no numeric observations**
(all values missing, or an empty input), `mean` and `median` are `None`
(null). `count` and `missing_count` are still reported. Any element that is
neither a number nor `None` is invalid input and raises a `ValueError`.

## Run

```sh
# Example demonstration
python3 example.py

# Test suite (the published automated check)
python3 -m unittest discover -s . -p "test_*.py"
```
