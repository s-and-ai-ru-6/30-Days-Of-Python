# Applied Lab r27-t054 — Price Function Argument Contract & Refactoring (Day 11)

A teaching-extension activity for **Day 11 - Functions**.
It is an **added activity, not one of the original numbered exercises**, and it does not define an exercise level.

## What it does

Demonstrates defining and calling custom Python functions with strict argument contracts:
- A **positional** parameter for `quantity`.
- **Keyword-only** parameters for `unit_price` and `discount`, enforced with the bare asterisk (`*`) syntax.
- Input validation that rejects negative quantities and invalid price/discount values.

All data is local and only the Python standard library is used.

## Function Signature & Contract

```python
def price(quantity, *, unit_price, discount=0.0):
    ...
```

### Contract Table

| `quantity` | `unit_price` | `discount` | Expected Result | Behavior |
|---|---|---|---|---|
| `3` | `10` | `0.1` | `27` (or `27.0`) | Standard discounted purchase ($30 \times 0.9 = 27$) |
| `0` | `10` | `0.1` | `0` (or `0.0`) | Zero quantity returns zero |
| `5` | `20` | `0.0` | `100.0` | Default/zero discount (full price) |
| `4` | `15` | `1.0` | `0.0` | 100% discount |
| `-1` | `10` | `0.1` | Raises `ValueError` | Negative quantity rejected |
| `2` | `-5` | `0.1` | Raises `ValueError` | Negative unit price rejected |
| `2` | `10` | `1.5` | Raises `ValueError` | Discount > 1.0 rejected |
| `3` (pos) | `10` (pos) | `0.1` (pos) | Raises `TypeError` | Keyword-only enforcement via `*` |

## Contribution Focus: Refactoring

This activity demonstrates a disciplined refactoring workflow:
1. **Initial Working Implementation**: A baseline working function (`_initial_working_price`) handles input validation, gross subtotal calculation, and discount deduction monolithically.
2. **Extract Helper Responsibilities**:
   - `validate_pricing_inputs(quantity, unit_price, discount)`: Isolated responsibility for asserting domain invariants.
   - `calculate_discounted_subtotal(subtotal, discount)`: Isolated responsibility for applying discount math.
3. **Preserve Public Contract**: The public `price(quantity, *, unit_price, discount=0.0)` contract remains unchanged.
4. **Behavioral Equivalence**: The test suite asserts that the refactored code produces identical outputs to the baseline implementation across all fixture cases.

## Run

```sh
# Run demo
python3 11_Day_Functions/applied-labs/r27-t054/example.py

# Run test suite (published automated check)
python3 -m unittest discover -s 11_Day_Functions/applied-labs/r27-t054 -p "test_*.py"
```
