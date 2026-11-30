# Applied lab R27-T038: keyword merging, failure and recovery

> Added activity for [Day 17](../../17_exception_handling.md). It is not one of the original numbered exercises.

`merge_options(defaults, allowed, **overrides)` merges default options with keyword overrides, and accepts only the keys in an explicit `allowed` set.

| Input | Expected |
| --- | --- |
| defaults `{'limit': 10, 'reverse': False}` with `limit=3` | `{'limit': 3, 'reverse': False}` |
| the same defaults with `limt=3` (a typo) | `TypeError: unknown option(s): limt` |

## Failure and recovery

An error shouldn't end the program. `run_requests()`, and the script's input loop, handle one request at a time inside `try`/`except`:

- **A rejected request** prints the error and keeps the last good options.
- **The next valid request** succeeds in the same run, without restarting.

Each request is merged with the defaults, so earlier overrides don't carry over.

```sh
$ printf 'limt=3\nlimit=3\n' | python3 17_Day_Exception_handling/applied-labs/r27-t038/example.py
start: {'limit': 10, 'reverse': False}
'limt=3' -> rejected: unknown option(s): limt | keeping {'limit': 10, 'reverse': False}
'limit=3' -> {'limit': 3, 'reverse': False}
```

A line that isn't in `key=value` form (for example `limit`) is rejected the same way, and the loop carries on.

`fixtures.json` holds the single-call cases and a four-request sequence: reject, recover, reject again, recover again. The sequence comes with the expected log and the expected final options.

## Run

```sh
python3 -m unittest discover -s 17_Day_Exception_handling/applied-labs/r27-t038 -p "test_*.py"
```

If any expected value is wrong, the test command exits nonzero.
