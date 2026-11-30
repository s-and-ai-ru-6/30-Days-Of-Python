"""Return the three basic arithmetic results for two integer operands."""

from typing import Dict


def arithmetic_report(first: int, second: int) -> Dict[str, int]:
    """Return sum, difference, and product for exactly two integers.

    Python's ``bool`` is a subclass of ``int``, but booleans are not accepted
    as arithmetic-report inputs because the contract requires integer values.
    """
    if type(first) is not int or type(second) is not int:
        raise TypeError("both operands must be integers")

    return {
        "sum": first + second,
        "difference": first - second,
        "product": first * second,
    }


if __name__ == "__main__":
    print(arithmetic_report(7, 3))
    print(arithmetic_report(0, 0))
