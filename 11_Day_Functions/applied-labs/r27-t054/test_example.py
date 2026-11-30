"""Unit tests for Applied Lab r27-t054: Price Function & Refactoring."""

import unittest
from typing import Any

from example import (
    EXPECTED_RESULTS,
    _initial_working_price,
    calculate_discounted_subtotal,
    price,
    validate_pricing_inputs,
)


class TestPriceFunctionContract(unittest.TestCase):
    """Test suite asserting the public contract and refactored behavior of price()."""

    def test_standard_discounted_price(self) -> None:
        """quantity=3, unit_price=10, discount=0.1 must return 27 (contract requirement)."""
        result = price(3, unit_price=10, discount=0.1)
        self.assertEqual(result, 27)
        self.assertEqual(result, 27.0)

    def test_zero_quantity_returns_zero(self) -> None:
        """quantity=0 must return 0 regardless of unit_price and discount (contract requirement)."""
        result = price(0, unit_price=10, discount=0.1)
        self.assertEqual(result, 0)
        self.assertEqual(result, 0.0)

    def test_negative_quantity_raises_value_error(self) -> None:
        """Negative quantity must be rejected by raising ValueError (contract requirement)."""
        with self.assertRaises(ValueError):
            price(-1, unit_price=10, discount=0.1)
        with self.assertRaises(ValueError):
            price(-100, unit_price=25, discount=0.2)

    def test_keyword_only_enforcement_raises_type_error(self) -> None:
        """Passing unit_price or discount positionally must raise TypeError."""
        # price() signature is price(quantity, *, unit_price, discount=0.0)
        # Calling with 2 positional arguments should fail
        with self.assertRaises(TypeError):
            price(3, 10)  # type: ignore[misc]

        # Calling with 3 positional arguments should fail
        with self.assertRaises(TypeError):
            price(3, 10, 0.1)  # type: ignore[call-arg]

    def test_invalid_unit_price_or_discount_raises_value_error(self) -> None:
        """Invalid unit price (< 0) or discount (< 0 or > 1) must raise ValueError."""
        with self.assertRaises(ValueError):
            price(5, unit_price=-10, discount=0.1)

        with self.assertRaises(ValueError):
            price(5, unit_price=10, discount=-0.2)

        with self.assertRaises(ValueError):
            price(5, unit_price=10, discount=1.5)

    def test_extracted_helper_validation(self) -> None:
        """Verify the extracted validation helper responsibility independently."""
        # Valid inputs should not raise
        validate_pricing_inputs(3, 10, 0.1)
        validate_pricing_inputs(0, 0, 0.0)
        validate_pricing_inputs(10, 50, 1.0)

        # Invalid inputs should raise ValueError directly from the helper
        with self.assertRaises(ValueError):
            validate_pricing_inputs(-1, 10, 0.1)
        with self.assertRaises(ValueError):
            validate_pricing_inputs(5, -1, 0.1)
        with self.assertRaises(ValueError):
            validate_pricing_inputs(5, 10, 2.0)

    def test_extracted_helper_discount_calculation(self) -> None:
        """Verify the extracted discount calculation helper responsibility independently."""
        # Subtotal 30 with 10% discount -> 27.0
        self.assertEqual(calculate_discounted_subtotal(30.0, 0.1), 27.0)
        # Subtotal 100 with 0% discount -> 100.0
        self.assertEqual(calculate_discounted_subtotal(100.0, 0.0), 100.0)
        # Subtotal 50 with 100% discount -> 0.0
        self.assertEqual(calculate_discounted_subtotal(50.0, 1.0), 0.0)

    def test_refactoring_equivalence(self) -> None:
        """Verify the refactored function produces identical results to initial working code."""
        for case in EXPECTED_RESULTS:
            q = case["quantity"]
            up = case["unit_price"]
            disc = case["discount"]
            should_raise = case["should_raise"]

            if should_raise:
                with self.assertRaises(ValueError):
                    price(q, unit_price=up, discount=disc)
                with self.assertRaises(ValueError):
                    _initial_working_price(q, unit_price=up, discount=disc)
            else:
                refactored_result = price(q, unit_price=up, discount=disc)
                initial_result = _initial_working_price(q, unit_price=up, discount=disc)
                self.assertEqual(refactored_result, initial_result)
                self.assertEqual(refactored_result, case["expected"])


if __name__ == "__main__":
    unittest.main()
