"""Applied lab r27-t050: signed stock changes with atomic validation (Day 8 - Dictionaries).

Applies signed stock changes to a dictionary and rejects any change that would
make any stock negative. When rejected, the original dictionary remains unchanged.

Contribution focus
------------------
Create a temporary one-line mutant of the decisive condition and add a focused
test that passes on the correct example and fails on that mutant.

Contract
--------
- Input:
  - stock: dict[str, int] representing existing inventory counts.
  - changes: dict[str, int] representing signed changes (+/-) to inventory.
- Output:
  - The updated `stock` dictionary (modified in-place and returned).
- Invariant & Atomic Rejection:
  - No item in stock may end up with a negative count (< 0).
  - If any change would result in negative stock, a ValueError is raised and the
    original `stock` dictionary remains completely unchanged.
  - Non-existent items referenced in `changes` default to an initial stock of 0.
"""

from __future__ import annotations

from typing import Dict, List

# Decisive condition metadata
DECISIVE_CONDITION = "if new_qty < 0:"
ONE_LINE_MUTANT = "if False:  # mutant: bypasses negative-stock check"

# Independent expected-result table for fixture cases
EXPECTED_RESULTS: List[dict] = [
    {
        "description": "Prompt example: valid update with positive and negative changes",
        "initial_stock": {"tea": 3},
        "changes": {"tea": -2, "coffee": 4},
        "expected": {"tea": 1, "coffee": 4},
        "should_raise": False,
    },
    {
        "description": "Prompt example: change resulting in negative stock is rejected",
        "initial_stock": {"tea": 3},
        "changes": {"tea": -4},
        "expected": {"tea": 3},
        "should_raise": True,
    },
    {
        "description": "Zero stock boundary: reducing stock to exactly zero is allowed",
        "initial_stock": {"tea": 3},
        "changes": {"tea": -3},
        "expected": {"tea": 0},
        "should_raise": False,
    },
    {
        "description": "Atomic multi-item rejection: partial validity rolls back completely",
        "initial_stock": {"tea": 5, "coffee": 2},
        "changes": {"tea": -2, "coffee": -5},
        "expected": {"tea": 5, "coffee": 2},
        "should_raise": True,
    },
    {
        "description": "New item with positive initial stock",
        "initial_stock": {},
        "changes": {"sugar": 10},
        "expected": {"sugar": 10},
        "should_raise": False,
    },
    {
        "description": "New item with negative stock attempt",
        "initial_stock": {},
        "changes": {"sugar": -1},
        "expected": {},
        "should_raise": True,
    },
]


def apply_stock_changes(stock: dict, changes: dict) -> dict:
    """Apply signed stock changes to stock dictionary.

    Rejects any batch of changes that would make any stock negative, leaving
    the original dictionary completely unchanged. If all changes are valid,
    the stock dictionary is updated in-place and returned.

    Raises:
        TypeError: If stock or changes is not a dictionary, or values are not integers.
        ValueError: If any stock quantity would become negative.
    """
    if not isinstance(stock, dict) or not isinstance(changes, dict):
        raise TypeError("Both stock and changes must be dictionaries")

    # Project updated quantities into a working copy to ensure atomicity
    projected = dict(stock)

    for item, change in changes.items():
        if isinstance(change, bool) or not isinstance(change, int):
            raise TypeError(f"Change for {item!r} must be an integer, got {type(change).__name__}")

        current_qty = projected.get(item, 0)
        if isinstance(current_qty, bool) or not isinstance(current_qty, int):
            raise TypeError(f"Existing stock for {item!r} must be an integer")

        new_qty = current_qty + change

        # Decisive condition: reject any change that would make any stock negative
        if new_qty < 0:
            raise ValueError(
                f"Stock for '{item}' cannot be negative: resulting stock would be {new_qty}"
            )

        projected[item] = new_qty

    # All changes are valid: apply to original dictionary in-place
    stock.clear()
    stock.update(projected)
    return stock


def apply_stock_changes_mutant(stock: dict, changes: dict) -> dict:
    """Temporary one-line mutant of the decisive condition.

    In this mutant, the decisive condition:
        if new_qty < 0:
    is replaced with:
        if False:  # mutant: bypasses negative-stock check

    A focused test asserting that {tea: 3} with {tea: -4} raises ValueError
    and leaves the original unchanged passes on `apply_stock_changes` but
    fails on this mutant.
    """
    if not isinstance(stock, dict) or not isinstance(changes, dict):
        raise TypeError("Both stock and changes must be dictionaries")

    projected = dict(stock)

    for item, change in changes.items():
        if isinstance(change, bool) or not isinstance(change, int):
            raise TypeError(f"Change for {item!r} must be an integer, got {type(change).__name__}")

        current_qty = projected.get(item, 0)
        if isinstance(current_qty, bool) or not isinstance(current_qty, int):
            raise TypeError(f"Existing stock for {item!r} must be an integer")

        new_qty = current_qty + change

        # ONE-LINE MUTANT: decisive condition replaced with `if False:`
        if False:
            raise ValueError(
                f"Stock for '{item}' cannot be negative: resulting stock would be {new_qty}"
            )

        projected[item] = new_qty

    stock.clear()
    stock.update(projected)
    return stock


def main() -> None:
    """Demonstrate the contract and the contribution focus."""
    print("=== Applied Lab r27-t050: Signed Stock Changes (Day 8 - Dictionaries) ===\n")
    print(f"Decisive condition:  {DECISIVE_CONDITION}")
    print(f"One-line mutant:     {ONE_LINE_MUTANT}\n")

    # 1. Demonstrate prompt contract example 1 (success)
    stock1 = {"tea": 3}
    changes1 = {"tea": -2, "coffee": 4}
    print(f"Case 1: {stock1} plus {changes1}")
    apply_stock_changes(stock1, changes1)
    print(f"  Result: {stock1}\n")

    # 2. Demonstrate prompt contract example 2 (rejection & immutability)
    stock2 = {"tea": 3}
    changes2 = {"tea": -4}
    print(f"Case 2: {stock2} plus {changes2}")
    try:
        apply_stock_changes(stock2, changes2)
        print("  Unexpected: succeeded without error!")
    except ValueError as e:
        print(f"  Caught expected ValueError: {e}")
        print(f"  Stock remains unchanged: {stock2}\n")

    # 3. Demonstrate contribution focus with one-line mutant
    print("Contribution Focus Demonstration:")
    print("  Testing {tea: 3} with {tea: -4} on MUTANT (if False:):")
    mutant_stock = {"tea": 3}
    try:
        apply_stock_changes_mutant(mutant_stock, changes2)
        print(f"  MUTANT FAILED TO REJECT: resulting stock is {mutant_stock} (negative stock accepted!)")
    except ValueError:
        print("  Mutant raised ValueError (unexpected for this mutant)")


if __name__ == "__main__":
    main()
