"""Applied Lab r27-t054: Function argument contract & refactoring (Day 11).

Implements a price function demonstrating:
1. Positional parameter for `quantity`.
2. Keyword-only parameters for `unit_price` and `discount` enforced with `*`.
3. Validation rejecting negative quantity and invalid pricing values.
4. Refactoring focus: extracting clearly named helper responsibilities
   (input validation and discount subtotal calculation) without altering
   the public contract.
"""

from __future__ import annotations

from typing import Any, Dict, List


# ---------------------------------------------------------------------------
# Initial Working Baseline (Before Refactoring)
# ---------------------------------------------------------------------------
def _initial_working_price(quantity: int | float, *, unit_price: float, discount: float = 0.0) -> float:
    """Monolithic working implementation before extracting helper responsibilities."""
    if quantity < 0:
        raise ValueError(f"Quantity cannot be negative: received {quantity}")
    if unit_price < 0:
        raise ValueError(f"Unit price cannot be negative: received {unit_price}")
    if not (0.0 <= discount <= 1.0):
        raise ValueError(f"Discount must be between 0.0 and 1.0: received {discount}")

    subtotal = quantity * unit_price
    discount_amount = subtotal * discount
    return round(subtotal - discount_amount, 10)


# ---------------------------------------------------------------------------
# Extracted Helper Responsibilities (Refactored)
# ---------------------------------------------------------------------------
def validate_pricing_inputs(quantity: int | float, unit_price: float, discount: float) -> None:
    """Extracted responsibility: validate all pricing arguments.

    Raises:
        ValueError: If quantity is negative.
        ValueError: If unit_price is negative.
        ValueError: If discount is outside [0.0, 1.0].
    """
    if quantity < 0:
        raise ValueError(f"Quantity cannot be negative: received {quantity}")
    if unit_price < 0:
        raise ValueError(f"Unit price cannot be negative: received {unit_price}")
    if not (0.0 <= discount <= 1.0):
        raise ValueError(f"Discount must be between 0.0 and 1.0: received {discount}")


def calculate_discounted_subtotal(subtotal: float, discount: float) -> float:
    """Extracted responsibility: calculate the final subtotal after applying discount.

    Args:
        subtotal: The gross subtotal (quantity * unit_price).
        discount: The fractional discount rate (between 0.0 and 1.0).

    Returns:
        The net subtotal after subtracting the discount amount.
    """
    discount_multiplier = 1.0 - discount
    return round(subtotal * discount_multiplier, 10)


# ---------------------------------------------------------------------------
# Public Contract (Refactored Function)
# ---------------------------------------------------------------------------
def price(quantity: int | float, *, unit_price: float, discount: float = 0.0) -> float:
    """Calculate the final price for a given quantity, unit price, and discount.

    Parameters:
        quantity: Positional parameter representing the number of items.
        * : Keyword-only argument separator enforcing named arguments.
        unit_price: Keyword-only unit price per item.
        discount: Keyword-only fractional discount (default 0.0, between 0.0 and 1.0).

    Returns:
        The total discounted price as a float.

    Raises:
        ValueError: If quantity is negative, unit_price is negative, or discount
            is outside the valid range [0.0, 1.0].
        TypeError: If unit_price or discount are passed positionally.
    """
    validate_pricing_inputs(quantity, unit_price, discount)
    subtotal = quantity * unit_price
    return calculate_discounted_subtotal(subtotal, discount)


# ---------------------------------------------------------------------------
# Expected Results Fixture
# ---------------------------------------------------------------------------
EXPECTED_RESULTS: List[Dict[str, Any]] = [
    {
        "description": "standard discounted purchase",
        "quantity": 3,
        "unit_price": 10,
        "discount": 0.1,
        "expected": 27.0,
        "should_raise": False,
    },
    {
        "description": "zero quantity boundary",
        "quantity": 0,
        "unit_price": 10,
        "discount": 0.1,
        "expected": 0.0,
        "should_raise": False,
    },
    {
        "description": "zero discount (full price)",
        "quantity": 5,
        "unit_price": 20,
        "discount": 0.0,
        "expected": 100.0,
        "should_raise": False,
    },
    {
        "description": "100 percent discount (free)",
        "quantity": 4,
        "unit_price": 15,
        "discount": 1.0,
        "expected": 0.0,
        "should_raise": False,
    },
    {
        "description": "negative quantity rejection",
        "quantity": -1,
        "unit_price": 10,
        "discount": 0.1,
        "expected": None,
        "should_raise": True,
    },
    {
        "description": "negative unit price rejection",
        "quantity": 2,
        "unit_price": -5,
        "discount": 0.1,
        "expected": None,
        "should_raise": True,
    },
    {
        "description": "invalid discount rate > 1.0 rejection",
        "quantity": 2,
        "unit_price": 10,
        "discount": 1.5,
        "expected": None,
        "should_raise": True,
    },
]


def run_demo() -> None:
    """Demonstrate the refactored price function and verify contract outputs."""
    print("=== Applied Lab r27-t054: Price Function Demo ===")
    for case in EXPECTED_RESULTS:
        desc = case["description"]
        q = case["quantity"]
        up = case["unit_price"]
        disc = case["discount"]
        expected = case["expected"]
        should_raise = case["should_raise"]

        if should_raise:
            try:
                price(q, unit_price=up, discount=disc)
                print(f"[FAIL] {desc}: expected ValueError but nothing was raised")
            except ValueError as e:
                print(f"[OK]   {desc}: properly rejected ({e})")
        else:
            result = price(q, unit_price=up, discount=disc)
            ref_result = _initial_working_price(q, unit_price=up, discount=disc)
            assert result == expected, f"Mismatch: {result} != {expected}"
            assert result == ref_result, f"Refactoring mismatch: {result} != {ref_result}"
            print(f"[OK]   {desc}: price({q}, unit_price={up}, discount={disc}) -> {result}")


if __name__ == "__main__":
    run_demo()
