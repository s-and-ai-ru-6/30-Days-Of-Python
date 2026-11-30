"""Calculate a discounted currency amount using Decimal arithmetic."""

from decimal import Decimal, ROUND_HALF_UP

from fixtures import REFERENCE_CASES


CENT = Decimal("0.01")
ONE_HUNDRED = Decimal("100")


def calculate_discount(amount: Decimal, percent: Decimal) -> Decimal:
    """Apply a percentage discount and round the result to currency cents.

    Both inputs must be finite Decimal values. The discount percentage is
    inclusive from 0 through 100. Results use explicit ROUND_HALF_UP rounding.
    """
    if not isinstance(amount, Decimal) or not isinstance(percent, Decimal):
        raise TypeError("amount and percent must be Decimal values")
    if not amount.is_finite() or not percent.is_finite():
        raise ValueError("amount and percent must be finite")
    if percent < 0 or percent > ONE_HUNDRED:
        raise ValueError("percent must be between 0 and 100 inclusive")

    discounted_amount = amount * (ONE_HUNDRED - percent) / ONE_HUNDRED
    return discounted_amount.quantize(CENT, rounding=ROUND_HALF_UP)


if __name__ == "__main__":
    for amount, percent, expected in REFERENCE_CASES:
        actual = calculate_discount(amount, percent)
        print(
            "{amount} at {percent}%: expected {expected}, actual {actual}".format(
                amount=amount,
                percent=percent,
                expected=expected,
                actual=actual,
            )
        )
        if actual != expected:
            raise AssertionError("discount result did not match the reference table")
