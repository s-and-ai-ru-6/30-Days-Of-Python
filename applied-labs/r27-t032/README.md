# R27-T032: Boundary-focused arithmetic report

This added Day 1 lab practices the arithmetic operators shown in the lesson. It is separate from the original numbered exercises.

## Contract and boundary

`arithmetic_report(first, second)` returns a dictionary containing the sum, `first - second` difference, and product of exactly two integer operands.

The boundary is the number and type of operands: both required operands must be present, and each must have the exact Python type `int`. Booleans are rejected even though `bool` subclasses `int`. Zero and negative integers are valid, and Python integers have no fixed upper or lower bound. Thus `(0, 0)` is valid and produces three zeros; an empty call or a call with one operand is invalid and raises `TypeError`. A string, float, or boolean operand also raises `TypeError`.

## Run

From the repository root:

```shell
python3 applied-labs/r27-t032/example.py
```

Expected output:

```text
{'sum': 10, 'difference': 4, 'product': 21}
{'sum': 0, 'difference': 0, 'product': 0}
```

Run the tests with:

```shell
python3 -m unittest discover -s ./applied-labs/r27-t032 -p "test_*.py"
```
