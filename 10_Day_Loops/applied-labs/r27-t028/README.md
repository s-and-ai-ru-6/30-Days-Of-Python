# Run-length encoding: input-scale experiment

This added Day 10 activity uses a `for` loop to combine consecutive repeated symbols into `(symbol, count)` pairs.

| Input | Expected result |
| --- | --- |
| `"aaabbc"` | `[("a", 3), ("b", 2), ("c", 1)]` |
| `""` | `[]` |
| `"aaa"` | `[("a", 3)]` |

The experiment also checks bounded strings of 12, 120, and 1,200 `x` symbols. Their expected outputs are `[("x", 12)]`, `[("x", 120)]`, and `[("x", 1200)]`. The program reports the actual output and the number of input-symbol loop visits for each size. The count is an operation count for this implementation, not a timing threshold or a claim about all Python implementations.

Run the example in a fresh process:

```sh
python3 10_Day_Loops/applied-labs/r27-t028/example.py
```

Run the tests from the repository root:

```sh
python3 -m unittest discover -s 10_Day_Loops/applied-labs/r27-t028 -p "test_*.py"
```

The lab uses only the Python standard library.
