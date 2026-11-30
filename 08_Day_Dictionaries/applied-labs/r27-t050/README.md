# Applied Lab r27-t050 — Signed Stock Changes with Atomic Validation (Day 8)

A teaching-extension activity for **Day 8 - Dictionaries**.
It is an **added activity, not one of the original numbered exercises**, and
it does not define an exercise level.

## What it does

Applies signed stock changes to a dictionary and rejects any change that would
make any stock negative.

All updates are atomic: if any change causes an inventory count to fall below zero,
a `ValueError` is raised and the original dictionary remains completely unchanged.
All data is local and only the Python standard library is used.

## Contract

| Initial Stock | Changes | Expected Result | Behavior |
|---|---|---|---|
| `{'tea': 3}` | `{'tea': -2, 'coffee': 4}` | `{'tea': 1, 'coffee': 4}` | Success: stock updated in-place and returned |
| `{'tea': 3}` | `{'tea': -4}` | `{'tea': 3}` | Rejection: raises `ValueError`, original unchanged |
| `{'tea': 3}` | `{'tea': -3}` | `{'tea': 0}` | Boundary: reducing stock to zero is allowed |
| `{'tea': 5, 'coffee': 2}` | `{'tea': -2, 'coffee': -5}` | `{'tea': 5, 'coffee': 2}` | Atomic: partial failure rolls back completely |
| `{}` | `{'sugar': 10}` | `{'sugar': 10}` | Missing item initialized to 0 then increased |
| `{}` | `{'sugar': -1}` | `{}` | Rejection: missing item initialized to 0 then negative |

## Contribution focus: Decisive condition and temporary one-line mutant

This lab emphasizes mutation testing around the decisive condition that protects
the core business invariant (no negative stock):

1. **Decisive condition**:
   ```python
   # example.py: apply_stock_changes
   if new_qty < 0:
       raise ValueError(f"Stock for '{item}' cannot be negative: resulting stock would be {new_qty}")
   ```
2. **Temporary one-line mutant**:
   ```python
   # Decisive condition mutated (bypassing the check):
   if False:
       raise ValueError(f"Stock for '{item}' cannot be negative: resulting stock would be {new_qty}")
   ```
3. **Focused test**:
   `test_example.py` contains `test_contribution_focus_focused_test_on_mutant` and
   `test_prompt_contract_rejection_leaves_original_unchanged`.
   - On the correct implementation, `{tea: 3}` with `{tea: -4}` raises `ValueError`
     and leaves `stock` unchanged as `{'tea': 3}` (**PASSES**).
   - On the mutant, no exception is raised and stock becomes `{'tea': -1}` (**FAILS**).

### Manual mutation verification

To observe the mutant failure manually:
1. Edit `08_Day_Dictionaries/applied-labs/r27-t050/example.py`.
2. In `apply_stock_changes`, change `if new_qty < 0:` to `if False:`.
3. Run `python3 -m unittest discover -s 08_Day_Dictionaries/applied-labs/r27-t050 -p "test_*.py"`.
4. Observe that `test_prompt_contract_rejection_leaves_original_unchanged` fails with `AssertionError: ValueError not raised`.
5. Restore `if new_qty < 0:`.

## Run

```sh
# Example demonstration
python3 08_Day_Dictionaries/applied-labs/r27-t050/example.py

# Test suite (the published automated check)
python3 -m unittest discover -s 08_Day_Dictionaries/applied-labs/r27-t050 -p "test_*.py"
```
