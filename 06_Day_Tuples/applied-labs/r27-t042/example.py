"""Day 6 Applied Lab (R27-T042): Coordinate Tuples — Boundary-Focused Lab."""

import math
from typing import Tuple, Union

Number = Union[int, float]
Point = Tuple[Number, Number]


def _validate_number(value: object, name: str) -> Number:
    """Validate that a coordinate or offset is a finite int or float (not bool)."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(
            f"{name} must be an int or float, got {type(value).__name__}."
        )
    if not math.isfinite(value):
        raise ValueError(f"{name} must be a finite number, got {value!r}.")
    return value


def translate_points(
    points: Tuple[Point, ...], dx: Number, dy: Number
) -> Tuple[Point, ...]:
    """Translate a tuple of 2D (x, y) coordinate tuples by (dx, dy).

    Returns a new tuple of translated (x + dx, y + dy) tuples without
    modifying the original input tuple.

    Boundary & Invalid-Input Contract:
    - Empty tuple ``()`` returns ``()``.
    - Non-tuple ``points`` or non-tuple elements raise ``TypeError``.
    - Elements with length != 2 raise ``ValueError``.
    - Non-numeric (including ``bool``) coordinates or offsets raise ``TypeError``.
    - Non-finite float values (``NaN``, ``inf``) raise ``ValueError``.
    """
    if not isinstance(points, tuple):
        raise TypeError(
            f"points must be a tuple of (x, y) tuples, got {type(points).__name__}."
        )

    valid_dx = _validate_number(dx, "dx")
    valid_dy = _validate_number(dy, "dy")

    translated = []
    for index, point in enumerate(points):
        if not isinstance(point, tuple):
            raise TypeError(
                f"points[{index}] must be a tuple, got {type(point).__name__}."
            )
        if len(point) != 2:
            raise ValueError(
                f"points[{index}] must have exactly 2 elements (x, y), got {len(point)}."
            )
        x = _validate_number(point[0], f"points[{index}][0]")
        y = _validate_number(point[1], f"points[{index}][1]")
        translated.append((x + valid_dx, y + valid_dy))

    return tuple(translated)


if __name__ == "__main__":
    sample_points = ((1, 2), (3, 4))
    offset_x = 2
    offset_y = -1
    result = translate_points(sample_points, offset_x, offset_y)
    print(f"Input points:  {sample_points}")
    print(f"Offset (dx, dy): ({offset_x}, {offset_y})")
    print(f"Translated:    {result}")
    print(f"Original intact: {sample_points}")
