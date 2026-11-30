# R27-T028 check evidence

Recorded: 2026-11-30 (Asia/Kolkata)

## Tools

- Python: `Python 3.14.7`
- Git: `git version 2.50.1 (Apple Git-155)`
- Dependencies: Python standard library only

## Required test command

Command:

```sh
python3 -m unittest discover -s 10_Day_Loops/applied-labs/r27-t028 -p "test_*.py"
```

Output:

```text
....
----------------------------------------------------------------------
Ran 4 tests in 0.000s

OK
```

Exit status: `0`.

## Fresh-process example

Command:

```sh
python3 10_Day_Loops/applied-labs/r27-t028/example.py
```

Inputs and expected versus actual results:

| Input | Expected | Actual | Symbol visits |
| --- | --- | --- | ---: |
| `"aaabbc"` | `[('a', 3), ('b', 2), ('c', 1)]` | `[('a', 3), ('b', 2), ('c', 1)]` | 6 |
| `""` | `[]` | `[]` | 0 |
| `"aaa"` | `[('a', 3)]` | `[('a', 3)]` | 3 |
| 12 `x` symbols | `[('x', 12)]` | `[('x', 12)]` | 12 |
| 120 `x` symbols | `[('x', 120)]` | `[('x', 120)]` | 120 |
| 1,200 `x` symbols | `[('x', 1200)]` | `[('x', 1200)]` | 1,200 |

The reported count is the number of iterations over the input string. The experiment checks correctness and operation counts without using a timing threshold.

Example output:

```text
input='aaabbc' expected=[('a', 3), ('b', 2), ('c', 1)] actual=[('a', 3), ('b', 2), ('c', 1)] symbol_visits=6
input='' expected=[] actual=[] symbol_visits=0
input='aaa' expected=[('a', 3)] actual=[('a', 3)] symbol_visits=3
input_size=12 expected=[('x', 12)] actual=[('x', 12)] symbol_visits=12
input_size=120 expected=[('x', 120)] actual=[('x', 120)] symbol_visits=120
input_size=1200 expected=[('x', 1200)] actual=[('x', 1200)] symbol_visits=1200
```
