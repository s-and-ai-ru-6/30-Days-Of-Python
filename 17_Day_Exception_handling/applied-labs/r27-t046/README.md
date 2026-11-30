# R27-T046 - Keyword merging with an allowed-key set (added activity)

Added applied lab for Day 17 (exception handling); not an original numbered exercise.

- Inputs: `defaults={"limit": 10, "reverse": False}`, override `limit=3`
- Expected: `{"limit": 3, "reverse": False}`
- Unknown key `limt` raises `UnknownOptionError`

`example.py` keeps the original working version (`merge_options_original`) and the
refactored `merge_options`, which extracts `reject_unknown_keys` (validation) from the
merge. Tests run the same fixture against both versions to show the contract is unchanged.

Run from the repository root:

    python3 -m unittest discover -s 17_Day_Exception_handling/applied-labs/r27-t046 -p "test_*.py"
