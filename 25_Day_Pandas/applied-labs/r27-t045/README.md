# R27-T045 – Group a CSV by category (added activity)

Added applied lab, not an original numbered exercise.

- Input: CSV rows `category,amount`, e.g. `A,2 / A,3 / B,4`
- Expected: `A(count=2,sum=5)`, `B(count=1,sum=4)`
- Malformed amounts are reported with their line number, never dropped silently.
- Storage is injected (file-like object), so tests use local in-memory fixtures;
  two separate processes produce identical output.

Run: `python3 -m unittest discover -s 25_Day_Pandas/applied-labs/r27-t045 -p "test_*.py"`