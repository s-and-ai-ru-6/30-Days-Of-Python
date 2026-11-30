# Applied lab R27-T034: inventory mapping

> Added activity for [Day 8](../../08_dictionaries.md). It is not one of the original numbered exercises.

`apply_changes(stock, changes)` applies signed stock changes to a dictionary and returns the new stock. A change that would make any count negative raises `ValueError`, and the original stock stays exactly as it was.

| Input | Expected |
| --- | --- |
| `apply_changes({'tea': 3}, {'tea': -2, 'coffee': 4})` | `{'tea': 1, 'coffee': 4}` |
| `apply_changes({'tea': 3}, {'tea': -4})` | `ValueError`, and the stock is still `{'tea': 3}` |

## The invariant

After every operation in a sequence, three things hold:

1. **Nothing is negative.** Every count in the stock is `>= 0`.
2. **Totals add up.** After a successful change, `total(after) == total(before) + sum(changes)`.
3. **A rejection changes nothing.** A rejected change raises `ValueError` and leaves the stock unchanged, even if some of its items were valid on their own.

The function guarantees this by working on a copy (`dict(stock)`), applying every change to the copy, and only then checking for negative counts. If the check fails, the copy is thrown away.

## Fixture sequence

`fixtures.json` starts from `{'tea': 3}` and applies five steps in order:

| Step | Changes | Result |
| --- | --- | --- |
| 1 | `{'tea': -2, 'coffee': 4}` | `{'tea': 1, 'coffee': 4}` |
| 2 | `{'tea': -4}` | rejected, stock unchanged |
| 3 | `{'coffee': -4, 'milk': 2}` | `{'tea': 1, 'coffee': 0, 'milk': 2}` |
| 4 | `{'tea': -1, 'milk': -3}` | rejected because of milk; tea is not reduced either |
| 5 | `{}` | unchanged |

`test_example.py` walks this sequence and checks the expected result and all three parts of the invariant after every step.

## Run

```sh
python3 08_Day_Dictionaries/applied-labs/r27-t034/example.py
python3 -m unittest discover -s 08_Day_Dictionaries/applied-labs/r27-t034 -p "test_*.py"
```

If any expected value is wrong, the test command exits nonzero.
