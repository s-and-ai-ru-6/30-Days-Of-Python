cat << 'EOF' > 18_Day_Regular_expressions/applied-labs/r27-t057/README.md
# Applied Lab R27-T057: Regular-Expression Named Groups — Executable Lesson Example

## Overview
This added activity extends Day 18 (Regular Expressions) by separating syntactic token extraction (using named regex groups `(?P<year>\d{4})-(?P<month>\d{2})-(?P<day>\d{2})`) from semantic calendar date validation (`datetime.date`).

## Worked Explanation (Input -> Intermediate State -> Output)
1. **Valid Leap Date (`"Leap year checkpoint on 2024-02-29 passed."`)**
   - **Intermediate State:** `matched_token = "2024-02-29"`, `groups = {"year": "2024", "month": "02", "day": "29"}`.
   - **Calendar Validation:** `date(2024, 2, 29)` succeeds -> `is_valid_date = True`, `validated_iso_date = "2024-02-29"`.
2. **Invalid Leap Date (`"Invalid non-leap date 2023-02-29 in log."`)**
   - **Intermediate State:** `matched_token = "2023-02-29"`, `groups = {"year": "2023", "month": "02", "day": "29"}`.
   - **Calendar Validation:** `date(2023, 2, 29)` raises `ValueError` -> `is_valid_date = False`, `validated_iso_date = None`.
3. **No Token (`"Plain log line without any date token."`)**
   - **Intermediate State:** `matched_token = None`, `groups = None`.
   - **Calendar Validation:** Skipped -> `is_valid_date = False`, `validated_iso_date = None`.

## Run & Test
```bash
python3 18_Day_Regular_expressions/applied-labs/r27-t057/example.py
python3 -m unittest discover -s 18_Day_Regular_expressions/applied-labs/r27-t057 -p "test_*.py"
---

### Step 3: Link the applied lab in `18_Day_Regular_expressions/18_regular_expressions.md`
Run this command in your terminal to append the link section cleanly to the bottom of `18_Day_Regular_expressions/18_regular_expressions.md` without altering any original lesson content:

```bash
cat << 'EOF' >> 18_Day_Regular_expressions/18_regular_expressions.md

---

## Added Activity: Regular-Expression Groups — Executable Lesson Example (`R27-T057`)

* **Lab Directory:** [applied-labs/r27-t057](./applied-labs/r27-t057/README.md)
* **Script:** [example.py](./applied-labs/r27-t057/example.py)
* **Inputs:** Three sample strings containing `"2024-02-29"`, `"2023-02-29"`, and no date token.
* **Expected Result:** Named regex groups extract the `YYYY-MM-DD` token and separate calendar validation accepts `2024-02-29` (`is_valid_date: true`), rejects `2023-02-29` (`is_valid_date: false`), and returns `null` (`None`) when no token is matched.
EOF