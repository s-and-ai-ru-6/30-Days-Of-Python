"""Calculate and display the Day 1 arithmetic report."""


def calculate_arithmetic_report(first, second):
    """Return the sum, difference, and product for two integers."""
    return {
        "sum": first + second,
        "difference": first - second,
        "product": first * second,
    }


def main():
    """Print the captured examples in a fresh process."""
    for first, second in ((7, 3), (0, 0)):
        print(f"({first}, {second}) -> {calculate_arithmetic_report(first, second)}")


if __name__ == "__main__":
    main()
