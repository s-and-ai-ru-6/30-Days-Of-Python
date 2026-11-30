# Day 20 Applied Lab (R27-T043): Isolated Dependencies — Reference Comparison Lab

## Overview

This applied lab builds on **Day 20 — Python Package Manager** (`20_Day_Python_package_manager/20_python_package_manager.md`). It packages one small function, `text_statistics(text)` in `example.py`, with an explicit dependency declaration (`requirements.txt`) and a command that runs in a clean virtual environment.

The function counts the total words and the distinct words in a string.

## Example

```python
from example import text_statistics

text_statistics("one two two")
# {"word_count": 3, "unique_word_count": 2}
```

## Contract

| Topic | Behavior |
|---|---|
| Input type | Must be a `str`; anything else raises `TypeError`. |
| Whitespace | Words are separated by any run of whitespace (spaces, tabs, newlines). |
| Empty / whitespace-only | `0` words, `0` distinct words. |
| Case | Case-insensitive: `Two` and `two` are the same distinct word. |
| Punctuation | ASCII punctuation at the start/end of a word is stripped (`two,` == `two`). Punctuation inside a word is kept (`don't` is one word, different from `dont`). A token that is only punctuation (`--`) is not a word. |
| Output | `{"word_count": int, "unique_word_count": int}` |

## Reference Comparison

`test_example.py` holds an independent expected-result table (`REFERENCE_TABLE`). Each row was counted by hand from the contract above, **not** by calling `text_statistics`, and every row is asserted against the implementation.

| Input | Total words | Distinct words |
|---|---:|---:|
| `"one two two"` | 3 | 2 |
| `"hello world"` | 2 | 2 |
| `"python python python"` | 3 | 1 |
| `""` | 0 | 0 |
| `"   \t\n "` (whitespace only) | 0 | 0 |
| `"  one   two\n\nthree\tone  "` | 4 | 3 |
| `"Two two TWO"` | 3 | 1 |
| `"Hello, world! Hello."` | 3 | 2 |
| `"don't stop"` | 2 | 2 |
| `"-- ... !!"` | 0 | 0 |
| `"a"` | 1 | 1 |

## Dependencies and Isolation

`requirements.txt` declares the dependency set: **there are no third-party dependencies**. `example.py` and `test_example.py` use only the Python standard library (`string`, `typing`, `unittest`).

To show the lab works in a clean environment, create a virtual environment outside the repository, install only the declared dependencies, and run everything with that environment's interpreter. A `venv` created this way has no access to system or user-site packages.

Run from the repository root:

```bash
python3 -m venv ~/venvs/r27-t043
~/venvs/r27-t043/bin/python -m pip install -r 20_Day_Python_package_manager/applied-labs/r27-t043/requirements.txt
~/venvs/r27-t043/bin/python -m pip list
```

`pip list` shows only `pip` itself, confirming nothing else is available. Check that user-site packages are off:

```bash
~/venvs/r27-t043/bin/python -c "import site, sys; print(site.ENABLE_USER_SITE, sys.prefix != sys.base_prefix)"
```

Run the example and the tests inside the environment:

```bash
~/venvs/r27-t043/bin/python 20_Day_Python_package_manager/applied-labs/r27-t043/example.py
~/venvs/r27-t043/bin/python -m unittest discover -s 20_Day_Python_package_manager/applied-labs/r27-t043 -p "test_*.py"
```

On Windows, use `~/venvs/r27-t043/Scripts/python` instead of `bin/python`.

## Running the Tests Without a Virtual Environment

```bash
python3 -m unittest discover -s 20_Day_Python_package_manager/applied-labs/r27-t043 -p "test_*.py"
```

The command exits with a nonzero status if any assertion fails.
