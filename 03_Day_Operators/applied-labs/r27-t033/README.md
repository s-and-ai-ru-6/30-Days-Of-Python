# R27-T033: Discount calculation reference lab

This added Day 3 lab practices arithmetic operators and compares a Decimal implementation with a small independent expected-result table. It is separate from the original numbered exercises.

## Contract

`calculate_discount(amount, percent)` accepts finite `Decimal` inputs and returns the discounted amount as a `Decimal` rounded to two currency places with `ROUND_HALF_UP`. The inclusive percentage range is `0` through `100`; a percentage below `0` or above `100` raises `ValueError`. A `0%` discount leaves a two-place amount unchanged, while `100%` produces `0.00`. Binary floats and non-Decimal inputs raise `TypeError`; non-finite Decimal values raise `ValueError`.

The formula is `amount × (100 − percent) ÷ 100`. The fixture in `fixtures.py` lists expected outputs directly, without using this formula; both the example and tests compare actual results against those values. The `0.03` at `50%` case produces an exact half-cent (`0.015`) before rounding, so it demonstrates the chosen half-up rule (`0.02`).

## Reference results

| Amount | Discount | Expected result |
| --- | ---: | ---: |
| `100.00` | `15%` | `85.00` |
| `100.00` | `0%` | `100.00` |
| `100.00` | `100%` | `0.00` |
| `0.03` | `50%` | `0.02` |

## Run

From the repository root:

```shell
python3 03_Day_Operators/applied-labs/r27-t033/example.py
```

Run the tests with:

```shell
python3 -m unittest discover -s 03_Day_Operators/applied-labs/r27-t033 -p "test_*.py"
```
