# Verification Evidence — R27-T058

## Inputs
- Step 1 (Empty state): `""`
- Step 2 (Failure and recovery): `"A,2\nB,not_a_number\nA,3\nB,4\n"`

## Expected vs. Actual Results
- **Expected:** Step 1 returns `state: "empty"` with `{}`. Step 2 flags line `2` (`malformed_amount:not_a_number`) and recovers on lines 3–4 to produce `A(count=2, sum=5)` and `B(count=1, sum=4)`. `unittest` exits with status `0` across 3 tests.
- **Actual:** Verified in `actual_output.json` and `test_results.txt` (all 3 unit tests passed).
