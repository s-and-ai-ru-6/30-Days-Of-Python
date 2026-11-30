# R27-T029 check evidence

Recorded: 2026-11-30 (Asia/Kolkata)

## Tools

- Python: `Python 3.14.7`
- pip: `pip 26.2.1`
- Git: `git version 2.50.1 (Apple Git-155)`
- Runtime dependencies: Python standard library only
- Build backend: `setuptools>=61`, installed by pip in an isolated build environment

## Required test command

Command:

```sh
python3 -m unittest discover -s 29_Day_Building_API/applied-labs/r27-t029 -p "test_*.py"
```

Output:

```text
.....
----------------------------------------------------------------------
Ran 5 tests in 0.000s

OK
```

Exit status: `0`.

## Fresh-process example

Command:

```sh
python3 29_Day_Building_API/applied-labs/r27-t029/example.py
```

Inputs and expected versus actual counts:

| Input | Expected | Actual |
| --- | ---: | ---: |
| `"a b a"` | 3 | 3 |
| `""` | 0 | 0 |
| whitespace (`" \t\n"`) | 0 | 0 |
| `"single"` | 1 | 1 |
| `" leading\tmiddle\ntrailing "` | 3 | 3 |

Example output:

```text
input='a b a' expected=3 actual=3
input='' expected=0 actual=0
input=' \t\n' expected=0 actual=0
input='single' expected=1 actual=1
input=' leading\tmiddle\ntrailing ' expected=3 actual=3
```

## Installed package and CLI

Installed `r27-t029-word-count==0.1.0` from the local lab into a temporary virtual environment at `/private/tmp/r27-t029-venv` using pip's isolated build environment.

From `/private/tmp`, outside the source directory:

```text
$ /private/tmp/r27-t029-venv/bin/word-count "a b a"
3
exit status: 0

$ /private/tmp/r27-t029-venv/bin/word-count --help
usage: word-count [-h] text
...
exit status: 0
```

## One-line mutant regression check

The focused test `test_a_b_a_counts_three_words` passes on the correct code (one test, exit status `0`). In a temporary copy under `/private/tmp/r27-t029-mutant`, the decisive line `elif not in_word:` was changed to `elif in_word:`. Running the same focused test against that copy failed as intended:

```text
AssertionError: 0 != 3
Ran 1 test
FAILED (failures=1)
exit status: 1
```

The mutant stayed in the temporary directory and is not part of the repository change.
