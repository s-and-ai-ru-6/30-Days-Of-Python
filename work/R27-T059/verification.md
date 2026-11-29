# Verification Evidence — R27-T059

## Inputs
- Boundary checks: `49.99`, `50`, `99.99`, `100`, and `-1`
- Sequential cart progression: `49.99 -> 50.00 -> 99.99 -> 100.00`

## Expected vs. Actual Results
- **Expected:** `49.99 -> 10`, `50 -> 5`, `99.99 -> 5`, `100 -> 0`, `-1` raises `ValueError`, and invariants hold across all 4 sequential states. `unittest` exits with status `0` across 3 tests.
- **Actual:** Verified in `actual_output.json` and `test_results.txt` (all 3 unit tests passed).
