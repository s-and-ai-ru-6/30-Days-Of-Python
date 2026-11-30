# R27-T048 - Specific error recovery: parse integers (added activity)

Added applied lab for Day 15 (type errors); not an original numbered exercise.

- Input: `["3", "bad", "-2"]`
- Expected: values `[3, -2]` and one error at index 1 -> `([3, -2], [(1, 'bad')])`
- Only `ValueError` is handled. No bare `except`, so unrelated errors such as the
  `TypeError` from `int(None)` still surface.

## Failure, then recovery (same process)

`python3 example.py` first feeds `["bad"]` (empty state: no values, one error), then
feeds the next input without restarting:

```
bad      : ['bad'] -> values=[] errors=[(0, 'bad')]
recovered: ['3', 'bad', '-2'] -> values=[3, -2] errors=[(1, 'bad')]
```

## Run the check

From the repository root:

```
python3 -m unittest discover -s 15_Day_Python_type_errors/applied-labs/r27-t048 -p "test_*.py"
```
