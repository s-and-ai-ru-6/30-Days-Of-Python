# R27-T033 check evidence

## Tool versions

- Python: `Python 3.14.7`
- Git: `git version 2.50.1 (Apple Git-155)`
- Dependencies: Python standard library only (`decimal`, `unittest`)

## Automated check

Command:

```shell
python3 -m unittest discover -s 03_Day_Operators/applied-labs/r27-t033 -p "test_*.py"
```

Actual result:

```text
....
----------------------------------------------------------------------
Ran 4 tests in 0.000s

OK
```

Exit status: `0`.

## Reference inputs and results

| Amount | Percent | Expected result | Actual result |
| --- | ---: | ---: | ---: |
| `100.00` | `15` | `85.00` | `85.00` |
| `100.00` | `0` | `100.00` | `100.00` |
| `100.00` | `100` | `0.00` | `0.00` |
| `0.03` | `50` | `0.02` | `0.02` |

Fresh-process command:

```shell
python3 03_Day_Operators/applied-labs/r27-t033/example.py
```

Actual output:

```text
100.00 at 15%: expected 85.00, actual 85.00
100.00 at 0%: expected 100.00, actual 100.00
100.00 at 100%: expected 0.00, actual 0.00
0.03 at 50%: expected 0.02, actual 0.02
```

The tests also verify that percentages below `0` or above `100` raise `ValueError`, binary float inputs raise `TypeError`, and non-finite Decimal inputs raise `ValueError`.
