# Applied Lab R27-T056: Safe Environment Reporting & Input-Scale Experiment

## Overview
This added activity extends Day 23 (Virtual Environment) by inspecting the active Python interpreter (`executable`, `version`, `system`) as structured JSON while filtering out unknown environment variables and credentials.

## Input-Scale Experiment
The script evaluates three bounded input sizes `(1, 5, 10)` and reports deterministic operation counts (`2 * size` per batch, totaling `32` operations) instead of timing thresholds.

## Run & Test
```bash
python3 23_Day_Virtual_environment/applied-labs/r27-t056/example.py
python3 -m unittest discover -s 23_Day_Virtual_environment/applied-labs/r27-t056 -p "test_*.py"

---

### Step 3: Link the applied lab in `23_Day_Virtual_environment/23_virtual_environment.md`
1. Open `23_Day_Virtual_environment/23_virtual_environment.md` in VS Code.
2. Scroll to the very bottom of the file (keep all original lesson content intact).
3. Add this section at the end:

```markdown

---

## Added Activity: Environment Reporting — Input-Scale Experiment (`R27-T056`)

* **Lab Directory:** [applied-labs/r27-t056](./applied-labs/r27-t056/README.md)
* **Script:** [example.py](./applied-labs/r27-t056/example.py)
* **Inputs:** Three bounded input sizes `(1, 5, 10)` and filtered environment metadata (`VIRTUAL_ENV`, `CONDA_DEFAULT_ENV` only; unknown variables/credentials excluded).
* **Expected Result:** Structured JSON containing `executable`, `version`, `system`, and `scale_experiment` with operation counts `[2, 10, 20]` (`total_operations: 32`).