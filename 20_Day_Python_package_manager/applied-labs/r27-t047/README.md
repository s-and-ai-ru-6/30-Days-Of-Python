# R27-T047 - Isolated dependencies: text statistics (added activity)

Added applied lab for Day 20 (Python package manager); not an original numbered exercise.

- Input: `"one two two"`
- Expected: 3 words, 2 distinct words -> `{'words': 3, 'distinct': 2}`
- Declared dependency set: none (`requirements.txt` is intentionally empty, standard library only)

## Worked explanation (input -> intermediate state -> output)

Run `python3 example.py` and you get:

```
input   : 'one two two'
step 1  : split on whitespace -> ['one', 'two', 'two']
step 2  : word count = len(tokens) -> 3
step 3  : distinct = set(tokens) -> ['one', 'two'] -> 2
output  : {'words': 3, 'distinct': 2}
```

The tokens list is the intermediate state. Counting it gives the word total, and
turning it into a set removes the repeated `'two'`, which gives the distinct total.

## Run it in a clean virtual environment

From the repository root:

```
python3 -m venv /tmp/r27-t047-venv
/tmp/r27-t047-venv/bin/python -m unittest discover -s 20_Day_Python_package_manager/applied-labs/r27-t047 -p "test_*.py"
```

No `pip install` is needed because the dependency set is empty. The tests also check that
`import example` works with user-site packages disabled (`python -s -E`).
