"""Applied lab r27-t052: statistics with missing values (Day 24 - Statistics).

Calculates count, missing_count, mean and median for a list of numeric
observations where ``None`` marks a missing value.

Contract
--------
- count:      number of non-missing (numeric) observations
- missing_count: number of ``None`` observations
- mean:       arithmetic mean of the numeric observations, or ``None`` when
              there are no numeric observations
- median:     median of the numeric observations, or ``None`` when there are
              no numeric observations

Boundary condition (the focus of this lab)
------------------------------------------
Mean and median are defined only when at least one numeric observation is
present. The exact boundary is: if the number of numeric observations is zero
(all values missing, or the input is empty), mean and median are ``None``
(null). count and missing_count are still reported: for an empty input both
are 0; for an all-missing input count is 0 and missing_count equals the input
length.

Invalid input: any element that is neither a number (int/float) nor None is
rejected with a ValueError.
"""

from __future__ import annotations

from statistics import mean as _mean, median as _median
from typing import Optional


def summarize(observations: list) -> dict:
    """Return count, missing_count, mean and median for *observations*.

    ``None`` values are treated as missing and excluded from the mean and
    median. When there are no numeric observations, mean and median are
    ``None`` (null).
    """
    numeric: list[float] = []
    missing_count = 0

    for value in observations:
        if value is None:
            missing_count += 1
        elif isinstance(value, bool) or not isinstance(value, (int, float)):
            raise ValueError(
                f"invalid observation {value!r}: expected a number or None"
            )
        else:
            numeric.append(float(value))

    count = len(numeric)

    # Boundary condition: no numeric observations -> mean/median undefined.
    if count == 0:
        mean: Optional[float] = None
        median: Optional[float] = None
    else:
        mean = _mean(numeric)
        median = _median(numeric)

    return {
        "count": count,
        "missing_count": missing_count,
        "mean": mean,
        "median": median,
    }


def main() -> None:
    """Demonstrate the contract with the lab's fixture cases."""
    cases = [
        [1, None, 3, 5],
        [None, None],
        [],
    ]
    for observations in cases:
        result = summarize(observations)
        print(f"observations = {observations}")
        print(f"  count        = {result['count']}")
        print(f"  missing_count= {result['missing_count']}")
        print(f"  mean         = {result['mean']}")
        print(f"  median       = {result['median']}")
        print()


if __name__ == "__main__":
    main()
