# Applied lab R27-T037: keyword merging

> Added activity for [Day 17](../../17_exception_handling.md). It is not one of the original numbered exercises.

`merge_options(defaults, allowed, **overrides)` combines a set of default options with keyword overrides. Only keys listed in the explicit `allowed` set are accepted. Any other key raises `TypeError`, so a typo such as `limt` can't slip through unnoticed.

| Input | Expected |
| --- | --- |
| `merge_options(DEFAULTS, ALLOWED, limit=3)` | `{'limit': 3, 'reverse': False}` |
| `merge_options(DEFAULTS, ALLOWED, limt=3)` | `TypeError: unknown option(s): limt` |

The rest of the cases are in `fixtures.json`.

## Worked example

The examples below are executable. `test_example.py` runs this README with `doctest`, so if the code changes and an example here no longer matches, the tests fail.

**Input.** The defaults and the explicit allowed keys:

```python
>>> from example import DEFAULTS, ALLOWED, merge_options
>>> DEFAULTS
{'limit': 10, 'reverse': False}
>>> sorted(ALLOWED)
['limit', 'reverse']

```

**Step 1: pack the keywords.** Calling `merge_options(..., limit=3)` packs the keyword into a dict called `overrides`:

```python
>>> overrides = {'limit': 3}

```

**Step 2: look for unknown keys.** Subtracting the allowed set leaves nothing, so there is nothing to reject:

```python
>>> sorted(set(overrides) - set(ALLOWED))
[]

```

**Step 3: copy the defaults, then apply the overrides.** The original `DEFAULTS` is left unchanged:

```python
>>> merged = dict(DEFAULTS)
>>> merged.update(overrides)
>>> merged
{'limit': 3, 'reverse': False}
>>> DEFAULTS
{'limit': 10, 'reverse': False}

```

**Output.** The function does all three steps in one call:

```python
>>> merge_options(DEFAULTS, ALLOWED, limit=3)
{'limit': 3, 'reverse': False}

```

**The typo case.** Step 2 now finds a leftover key, so the function raises an error instead of returning a result:

```python
>>> sorted(set({'limt': 3}) - set(ALLOWED))
['limt']
>>> merge_options(DEFAULTS, ALLOWED, limt=3)
Traceback (most recent call last):
...
TypeError: unknown option(s): limt

```

The caller handles it with `try`/`except`, the Day 17 topic:

```python
>>> try:
...     merge_options(DEFAULTS, ALLOWED, limt=3)
... except TypeError as error:
...     print('rejected:', error)
rejected: unknown option(s): limt

```

## Run

```sh
python3 17_Day_Exception_handling/applied-labs/r27-t037/example.py
python3 -m unittest discover -s 17_Day_Exception_handling/applied-labs/r27-t037 -p "test_*.py"
```

If any expected value is wrong, the test command exits nonzero.
