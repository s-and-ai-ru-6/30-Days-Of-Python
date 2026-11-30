"""Tests for applied lab r27-t050: signed stock changes with atomic validation.

These tests assert every expected result in the fixture and cover the
assigned contribution focus:
- Prompt contract success case
- Prompt contract rejection case with immutability verification
- All fixture entries in EXPECTED_RESULTS
- Focused test passing on correct implementation and failing on decisive-condition mutant
- Boundary (stock reaching 0) and atomicity (multi-item partial failure rollback)
"""

import unittest

from example import (
    DECISIVE_CONDITION,
    EXPECTED_RESULTS,
    ONE_LINE_MUTANT,
    apply_stock_changes,
    apply_stock_changes_mutant,
)


class TestStockChanges(unittest.TestCase):
    def test_prompt_contract_success(self):
        """{tea: 3} plus {tea: -2, coffee: 4} yields {tea: 1, coffee: 4}."""
        stock = {"tea": 3}
        changes = {"tea": -2, "coffee": 4}

        result = apply_stock_changes(stock, changes)

        # Expected result matches contract
        self.assertEqual(result, {"tea": 1, "coffee": 4})
        # Original dictionary modified in-place to expected result
        self.assertEqual(stock, {"tea": 1, "coffee": 4})

    def test_prompt_contract_rejection_leaves_original_unchanged(self):
        """{tea: -4} raises ValueError and leaves the original {tea: 3} unchanged."""
        stock = {"tea": 3}
        changes = {"tea": -4}

        with self.assertRaises(ValueError):
            apply_stock_changes(stock, changes)

        # Invariant: original dictionary must remain unchanged when rejected
        self.assertEqual(stock, {"tea": 3})

    def test_all_fixture_cases(self):
        """Assert every expected result in the independent EXPECTED_RESULTS fixture table."""
        self.assertGreaterEqual(len(EXPECTED_RESULTS), 3)

        for entry in EXPECTED_RESULTS:
            with self.subTest(case=entry["description"]):
                stock = dict(entry["initial_stock"])
                changes = dict(entry["changes"])
                expected = entry["expected"]

                if entry["should_raise"]:
                    with self.assertRaises(ValueError):
                        apply_stock_changes(stock, changes)
                    # Original stock must be preserved on rejection
                    self.assertEqual(stock, expected)
                else:
                    result = apply_stock_changes(stock, changes)
                    self.assertEqual(result, expected)
                    self.assertEqual(stock, expected)

    def test_contribution_focus_focused_test_on_mutant(self):
        """Contribution focus: focused test passes on correct example and fails on mutant.

        Decisive condition:
            if new_qty < 0:
        One-line mutant:
            if False:  # bypasses negative stock check

        When testing the decisive negative-stock rejection ({tea: 3} with {tea: -4}):
        1. Correct implementation raises ValueError and leaves stock unchanged (PASSES).
        2. Mutant fails to raise ValueError, allowing invalid state {tea: -1} (FAILS).
        """
        # 1. Passes on correct implementation
        correct_stock = {"tea": 3}
        with self.assertRaises(ValueError):
            apply_stock_changes(correct_stock, {"tea": -4})
        self.assertEqual(correct_stock, {"tea": 3})

        # 2. Fails on the one-line mutant
        mutant_stock = {"tea": 3}
        try:
            apply_stock_changes_mutant(mutant_stock, {"tea": -4})
            mutant_failed_to_raise = True
        except ValueError:
            mutant_failed_to_raise = False

        self.assertTrue(
            mutant_failed_to_raise,
            f"The mutant replacing '{DECISIVE_CONDITION}' with '{ONE_LINE_MUTANT}' "
            "must fail the focused test by not raising ValueError.",
        )
        # Mutant allowed negative stock
        self.assertEqual(mutant_stock.get("tea"), -1)

    def test_zero_stock_boundary(self):
        """Stock reducing to exactly zero is allowed (0 is non-negative)."""
        stock = {"tea": 3}
        result = apply_stock_changes(stock, {"tea": -3})
        self.assertEqual(result, {"tea": 0})
        self.assertEqual(stock, {"tea": 0})

    def test_atomic_rollback_on_partial_failure(self):
        """When multiple changes are passed, any negative stock rejects the entire batch."""
        stock = {"tea": 5, "coffee": 2}
        changes = {"tea": -2, "coffee": -5}  # tea would become 3, coffee would become -3

        with self.assertRaises(ValueError):
            apply_stock_changes(stock, changes)

        # Neither tea nor coffee should be modified
        self.assertEqual(stock, {"tea": 5, "coffee": 2})

    def test_input_type_validation(self):
        """Rejects non-dictionary inputs or non-integer values with TypeError."""
        with self.assertRaises(TypeError):
            apply_stock_changes("not-a-dict", {"tea": 1})  # type: ignore

        with self.assertRaises(TypeError):
            apply_stock_changes({"tea": 3}, "not-a-dict")  # type: ignore

        with self.assertRaises(TypeError):
            apply_stock_changes({"tea": 3}, {"tea": "two"})  # type: ignore

        with self.assertRaises(TypeError):
            apply_stock_changes({"tea": 3}, {"tea": True})  # bool is not allowed


if __name__ == "__main__":
    unittest.main()
