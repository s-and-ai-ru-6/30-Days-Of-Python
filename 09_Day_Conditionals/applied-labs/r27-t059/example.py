import json


def calculate_shipping(order_total):
    """Return shipping cost by order total band; reject negative totals."""
    if order_total < 0:
        raise ValueError(f"Order total cannot be negative: {order_total}")
    if order_total >= 100:
        return 0
    if order_total >= 50:
        return 5
    return 10


def evaluate_cart_sequence():
    """Track input/state -> output invariants across a short sequence of operations."""
    events = [
        ("initial_item", 49.99),
        ("add_tiny_item", 0.01),
        ("add_bundle", 49.99),
        ("reach_free_shipping", 0.01),
    ]
    running_total = 0.0
    trace = []

    for step_name, delta in events:
        running_total = round(running_total + delta, 2)
        shipping = calculate_shipping(running_total)
        # Invariant: shipping is always in {0, 5, 10} and monotonically non-increasing
        assert shipping in (0, 5, 10)
        if trace:
            assert shipping <= trace[-1]["shipping_cost"]
        trace.append(
            {
                "step": step_name,
                "order_total": running_total,
                "shipping_cost": shipping,
                "grand_total": round(running_total + shipping, 2),
            }
        )

    return trace


if __name__ == "__main__":
    print(json.dumps(evaluate_cart_sequence(), indent=2))
