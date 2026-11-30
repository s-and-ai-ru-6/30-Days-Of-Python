# R27-T032 check evidence

## Tool versions

- Python: `Python 3.14.7`
- Git: `git version 2.50.1 (Apple Git-155)`

## Automated check

Command:

```shell
python3 -m unittest discover -s ./applied-labs/r27-t032 -p "test_*.py"
```

Actual result:

```text
.....
----------------------------------------------------------------------
Ran 5 tests in 0.000s

OK
```

Exit status: `0`.

## Required example inputs and results

| Input | Expected result | Actual result |
| --- | --- | --- |
| `(7, 3)` | `{"sum": 10, "difference": 4, "product": 21}` | `{"sum": 10, "difference": 4, "product": 21}` |
| `(0, 0)` | `{"sum": 0, "difference": 0, "product": 0}` | `{"sum": 0, "difference": 0, "product": 0}` |

Fresh-process command:

```shell
python3 applied-labs/r27-t032/example.py
```

Actual output:

```text
{'sum': 10, 'difference': 4, 'product': 21}
{'sum': 0, 'difference': 0, 'product': 0}
```

The automated tests also verify that an empty call, a call with one operand, and string, float, or boolean operands raise `TypeError`.
