"""Independent expected results for the discount lab."""

from decimal import Decimal


# These values are stated directly as expected outputs, not calculated by the
# implementation under test.
REFERENCE_CASES = (
    (Decimal("100.00"), Decimal("15"), Decimal("85.00")),
    (Decimal("100.00"), Decimal("0"), Decimal("100.00")),
    (Decimal("100.00"), Decimal("100"), Decimal("0.00")),
    (Decimal("0.03"), Decimal("50"), Decimal("0.02")),
)
