"""Day 13 Applied Lab (R27-T039): Filtered Comprehension — Input-Scale Experiment."""

SCALE_SIZES = (10, 100, 1000)


def even_squares(numbers):
    """Return a dictionary that maps each even integer in ``numbers`` to its square.

    - ``numbers`` is a collection of integers (a list is the usual choice).
    - Odd integers are skipped; negative even integers and 0 are included.
    - Empty or odd-only input gives ``{}``.
    - The input is only read, never changed, and a new dictionary is returned.
    - If the same even number appears twice, it is stored once (dictionary keys are unique).
    """
    return {n: n * n for n in numbers if n % 2 == 0}


def make_scale_input(size):
    """Return ``size`` consecutive integers starting at ``-(size // 2)``.

    The data is fixed (no randomness), so every run uses exactly the same input.
    Example: make_scale_input(10) -> [-5, -4, ..., 3, 4].
    """
    start = -(size // 2)
    return list(range(start, start + size))


def scale_report(size):
    """Run the experiment for one input size and return the counts.

    The comprehension looks at every input element once (``elements_checked``).
    Every even element becomes one dictionary entry. ``evens_inserted`` is counted
    separately with a plain loop, so it is not taken from the function's own output.
    """
    numbers = make_scale_input(size)
    result = even_squares(numbers)

    evens_inserted = 0
    for n in numbers:
        if n % 2 == 0:
            evens_inserted += 1

    return {
        "size": size,
        "elements_checked": len(numbers),
        "evens_inserted": evens_inserted,
        "dictionary_entries": len(result),
    }


if __name__ == "__main__":
    sample = [-2, -1, 0, 1, 2]
    print(f"Input:  {sample}")
    print(f"Result: {even_squares(sample)}")
    print(f"Input after: {sample}")
    print(f"Odd-only [1, 3, 5]: {even_squares([1, 3, 5])}")
    print()
    print("Input-scale experiment (counts, not timings):")
    for size in SCALE_SIZES:
        report = scale_report(size)
        print(
            f"  size={report['size']:>4}  checked={report['elements_checked']:>4}  "
            f"evens inserted={report['evens_inserted']:>3}  "
            f"entries={report['dictionary_entries']:>3}"
        )
