"""Independent inputs and expected results for the run-length lab."""

EXAMPLE_CASES = (
    ("aaabbc", [("a", 3), ("b", 2), ("c", 1)]),
    ("", []),
    ("aaa", [("a", 3)]),
)

SCALE_SIZES = (12, 120, 1200)
SCALE_CASES = tuple(
    ("x" * size, [("x", size)])
    for size in SCALE_SIZES
)
