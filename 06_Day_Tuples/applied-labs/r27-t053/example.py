"""Applied lab r27-t053: 2D point translation with immutable tuples (Day 6 - Tuples).

Translates a tuple of 2D points by a shift vector (dx, dy), returning new tuples.
Because tuples are immutable in Python, the input tuples remain unchanged.

Contribution focus
------------------
Provide a small independent expected-result table and a simpler reference
implementation for the defined behavior, and compare against them.

Contract
--------
- Input:
  - points: a tuple of 2D points, where each point is a 2-tuple (x, y) of numbers.
  - shift: a 2-tuple (dx, dy) representing the translation offset.
- Output:
  - A new tuple of translated 2D point tuples: ((x1 + dx, y1 + dy), ...).
- Immutability:
  - The input `points` tuple and its coordinate tuples remain completely unchanged.
"""

from __future__ import annotations

from typing import Tuple

Point2D = Tuple[float, float]
PointsTuple = Tuple[Point2D, ...]
Shift2D = Tuple[float, float]

# Independent expected-result table for the defined behavior
EXPECTED_RESULTS: list[dict] = [
    {
        "description": "Standard two-point translation",
        "points": ((1, 2), (3, 4)),
        "shift": (2, -1),
        "expected": ((3, 1), (5, 3)),
    },
    {
        "description": "Single point with zero shift",
        "points": ((0, 0),),
        "shift": (0, 0),
        "expected": ((0, 0),),
    },
    {
        "description": "Negative coordinates and positive offset",
        "points": ((-2, 5), (4, -3)),
        "shift": (3, 2),
        "expected": ((1, 7), (7, -1)),
    },
    {
        "description": "Empty points tuple",
        "points": (),
        "shift": (10, -5),
        "expected": (),
    },
]


def reference_translate_points(points: tuple, shift: tuple) -> tuple:
    """Simpler reference implementation using an explicit step-by-step loop.

    Used as an independent reference to compare against the primary implementation.
    """
    dx, dy = shift
    result = []
    for pt in points:
        x, y = pt
        result.append((x + dx, y + dy))
    return tuple(result)


def translate_points(points: tuple, shift: tuple) -> tuple:
    """Translate a tuple of 2D points by (dx, dy), returning new tuples.

    The original points tuple is not modified.
    """
    dx, dy = shift
    return tuple((x + dx, y + dy) for x, y in points)


def compare_with_reference(points: tuple, shift: tuple) -> bool:
    """Compare primary implementation against the simpler reference implementation."""
    actual = translate_points(points, shift)
    reference = reference_translate_points(points, shift)
    return actual == reference


def main() -> None:
    """Demonstrate point translation and comparison against reference and expected results."""
    print("=== Applied Lab r27-t053: 2D Point Translation (Day 6 - Tuples) ===\n")
    print("Comparing implementation against expected-result table and reference implementation:\n")

    for entry in EXPECTED_RESULTS:
        pts = entry["points"]
        s = entry["shift"]
        expected = entry["expected"]

        # Keep original copy to verify immutability
        orig_copy = tuple(pts)

        actual = translate_points(pts, s)
        ref = reference_translate_points(pts, s)
        matches_table = (actual == expected)
        matches_ref = (actual == ref)
        input_unchanged = (pts == orig_copy)

        print(f"Case: {entry['description']}")
        print(f"  Input points:      {pts}")
        print(f"  Shift (dx, dy):    {s}")
        print(f"  Expected:          {expected}")
        print(f"  Actual:            {actual}")
        print(f"  Reference:         {ref}")
        print(f"  Matches Expected:  {matches_table}")
        print(f"  Matches Reference: {matches_ref}")
        print(f"  Input Unchanged:   {input_unchanged}\n")


if __name__ == "__main__":
    main()
