# Day 5 Applied Lab (R27-T044): Ordered Deduplication — State/Invariant Lab

## Overview

This applied lab builds on **Day 5 — Lists** (`05_Day_Lists/05_lists.md`), using the `in` operator (checking items in a list) and `append()` (adding items to a list). `remove_duplicates(items)` in `example.py` returns a new list with duplicates removed, keeping the first occurrence of each item and the original order. The input list is never modified.

## Example

```python
from example import remove_duplicates

numbers = [3, 1, 3, 2, 1]
result = remove_duplicates(numbers)
# result  == [3, 1, 2]
# numbers == [3, 1, 3, 2, 1]  (unchanged)

remove_duplicates([])
# []
```

## Algorithm

```python
result = []
for item in items:
    if item not in result:
        result.append(item)
return result
```

## The Invariant

> For every processed prefix of the input list, `result` contains exactly the elements encountered so far, with duplicates removed and in first-occurrence order.

Put another way: after handling `items[:k]`, `result` equals the distinct items of `items[:k]` in the order they were first seen. Each step either keeps `result` the same (the element was seen before) or appends that one element at the end (it is new). Because of this, the final result for the whole list is just the state after the last step.

For `numbers = [3, 1, 3, 2, 1]`:

| Step | Current element | Seen before? | Processed result |
|---:|---:|---|---|
| 1 | 3 | no, append | `[3]` |
| 2 | 1 | no, append | `[3, 1]` |
| 3 | 3 | yes, no change | `[3, 1]` |
| 4 | 2 | no, append | `[3, 1, 2]` |
| 5 | 1 | yes, no change | `[3, 1, 2]` |

`test_example.py` checks this directly: `remove_duplicates(numbers[:k])` must equal the hand-written state above for `k = 1..5`; a new element must be appended exactly once and a seen element must leave the state unchanged; an independent definition (keep `items[i]` only if it is not in `items[:i]`) is compared on other inputs; and the input is checked to be unchanged after every prefix.

## Input Assumptions

- `items` must be a `list`; anything else (`None`, tuple, string, set) raises `TypeError`.
- Items are duplicates when `a == b`. So `1`, `1.0` and `True` are the same item (the first one seen is kept), while `1` and `'1'` are different.
- Only `==` and `in` are used, not hashing, so unhashable items such as nested lists work (`[[1], [1], [2]]` -> `[[1], [2]]`).
- The result is a new list holding the same item objects (a shallow copy); nested items are not copied.
- `set()` is deliberately not used: it would lose the order guarantee this lab is about and would fail on unhashable items.
- This approach is simple but slow on large lists (`in` scans the result each time), which is fine for a teaching example.

## Running the Example and Tests

```bash
python3 05_Day_Lists/applied-labs/r27-t044/example.py
```

```bash
python3 -m unittest discover -s 05_Day_Lists/applied-labs/r27-t044 -p "test_*.py"
```

The test command exits with a nonzero status if any assertion fails. No third-party packages are needed.
