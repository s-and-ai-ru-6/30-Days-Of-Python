import unittest
from example import calculate_shipping, evaluate_cart_sequence


class TestShippingBandsAndInvariants(unittest.TestCase):
    def test_exact_boundary_bands(self):
        self.assertEqual(calculate_shipping(49.99), 10)
        self.assertEqual(calculate_shipping(50), 5)
        self.assertEqual(calculate_shipping(99.99), 5)
        self.assertEqual(calculate_shipping(100), 0)

    def test_negative_total_raises_value_error(self):
        with self.assertRaises(ValueError):
            calculate_shipping(-1)

    def test_state_and_invariant_across_operation_sequence(self):
        trace = evaluate_cart_sequence()
        self.assertEqual(len(trace), 4)
        self.assertEqual(
            [(row["order_total"], row["shipping_cost"]) for row in trace],
            [
                (49.99, 10),
                (50.0, 5),
                (99.99, 5),
                (100.0, 0),
            ],
        )
        # Verify invariant: grand_total always equals order_total + shipping_cost
        for row in trace:
            self.assertEqual(row["grand_total"], round(row["order_total"] + row["shipping_cost"], 2))


if __name__ == "__main__":
    unittest.main()
