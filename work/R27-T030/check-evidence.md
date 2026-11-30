# R27-T030 check evidence

## Baseline behavior captured before extraction

I ran the working version with the calculation inline first:

```python
for first, second in ((7, 3), (0, 0)):
    report = {
        "sum": first + second,
        "difference": first - second,
        "product": first * second,
    }
    print(f"({first}, {second}) -> {report}")
```

Observed output: `(7, 3) -> {'sum': 10, 'difference': 4, 'product': 21}` and `(0, 0) -> {'sum': 0, 'difference': 0, 'product': 0}`. I then extracted the report calculation into `calculate_arithmetic_report`; the fixtures and tests preserve both captured reports and their named fields.

## Final checks

Tool versions: Python 3.14.7; Git 2.50.1 (Apple Git-155); `unittest` from Python's standard library.

Required test command:

```sh
python3 -m unittest discover -s ./applied-labs/r27-t030 -p "test_*.py"
```

Actual result: 3 tests ran; `OK`; exit status `0`. The tests include three assertions covering both fixture reports and the exact returned field names.

Fresh-process example command:

```sh
python3 ./applied-labs/r27-t030/example.py
```

Actual output:

```text
(7, 3) -> {'sum': 10, 'difference': 4, 'product': 21}
(0, 0) -> {'sum': 0, 'difference': 0, 'product': 0}
```

Exit status: `0`.
