# Applied lab R27-T036: run-length encoding

> Added activity for [Day 10](../../10_loops.md). It is not one of the original numbered exercises.

The encoder turns each run of a repeated symbol into a `(symbol, count)` pair.

| Input | Expected |
| --- | --- |
| `"aaabbc"` | `[('a', 3), ('b', 2), ('c', 1)]` |
| `""` | `[]` |
| `"aaa"` | `[('a', 3)]` |

`fixtures.json` adds a few more cases: no repeats, a symbol that comes back later, and mixed case with spaces.

## The refactor

1. **Start working.** `encode_original()` is the first version. A single `for` loop both scans the text and counts the runs.
2. **Capture its behaviour.** `CapturedBehaviourTest` pins `encode_original()` to every fixture case, so the behaviour is recorded before any change.
3. **Extract one responsibility.** The counting moves into `run_length_at(text, start)`, which returns how long the run starting at `start` is. `encode()` then becomes a `while` loop that jumps ahead by that count.

The contract stays the same. `encode()` must match the fixture, and it must give the same result as `encode_original()` on every fixture input plus a few extra ones.

## Run

```sh
python3 10_Day_Loops/applied-labs/r27-t036/example.py aaabbc
python3 -m unittest discover -s 10_Day_Loops/applied-labs/r27-t036 -p "test_*.py"
```

If any expected value is wrong, the test command exits nonzero.
