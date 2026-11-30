# Installable word-count mini-package

This added Day 29 activity packages a `count_words(text)` function and installs a `word-count` command. It counts whitespace-separated runs of non-whitespace characters, so `"a b a"` has 3 words; empty or whitespace-only input has 0. Punctuation remains part of a word.

## Install and run

From this lab directory, install into a virtual environment:

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install .
word-count "a b a"
word-count --help
```

The first command prints `3` and exits with status 0. The help command works from any current directory after installation because the entry point is installed in the environment's scripts directory.

Run the source example from the repository root:

```sh
python3 29_Day_Building_API/applied-labs/r27-t029/example.py
```

Run the regression tests from the repository root:

```sh
python3 -m unittest discover -s 29_Day_Building_API/applied-labs/r27-t029 -p "test_*.py"
```

The runtime code uses only the Python standard library. Setuptools is declared as the build backend for installation.

## Regression check

The focused test `test_a_b_a_counts_three_words` protects the `elif not in_word` condition, which detects the beginning of each word. Replacing that one line with `elif in_word` is a one-line mutant that makes the test fail for the required `"a b a"` input.
