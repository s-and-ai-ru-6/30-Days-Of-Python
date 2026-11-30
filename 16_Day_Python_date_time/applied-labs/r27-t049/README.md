# R27-T049 - Timezone-aware timestamps: input-scale experiment (added activity)

Added applied lab for Day 16 (date and time); not an original numbered exercise.

- Inputs: `2024-01-01T10:00:00+05:30` and `2024-01-01T05:00:00+00:00`
- Expected: they differ by **1800 seconds** (the first is 04:30 UTC, the second 05:00 UTC)
- A timestamp with no offset (for example `2024-01-01T10:00:00`) raises `ValueError`

## Input-scale experiment

The same pair-processing runs at three bounded sizes (10, 100 and 1000 pairs). Every
pair differs by exactly 1800 seconds, so the tests assert the totals and the operation
counts. Counts are reported instead of timings, so no speed threshold is imposed:

```
1800.0
{'pairs': 10, 'total_seconds': 18000.0, 'parses': 20, 'subtractions': 10}
{'pairs': 100, 'total_seconds': 180000.0, 'parses': 200, 'subtractions': 100}
{'pairs': 1000, 'total_seconds': 1800000.0, 'parses': 2000, 'subtractions': 1000}
```

For `n` pairs there are `2n` parses and `n` subtractions, and the total is `1800 * n` seconds.

## Run the check

From the repository root:

```
python3 -m unittest discover -s 16_Day_Python_date_time/applied-labs/r27-t049 -p "test_*.py"
```
