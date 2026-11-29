import csv
import io
import json


def analyze_csv_stream(csv_text, has_header=False):
    """Group CSV rows by category, track count/sum, and record malformed line numbers."""
    reader = csv.reader(io.StringIO(csv_text))
    summary = {}
    errors = []

    for line_number, row in enumerate(reader, start=1):
        if has_header and line_number == 1:
            continue

        if not row or all(not cell.strip() for cell in row):
            errors.append(
                {
                    "line": line_number,
                    "raw": row,
                    "reason": "empty_row",
                }
            )
            continue

        if len(row) != 2:
            errors.append(
                {
                    "line": line_number,
                    "raw": row,
                    "reason": "expected_two_columns",
                }
            )
            continue

        category = row[0].strip()
        raw_amount = row[1].strip()

        if not category:
            errors.append(
                {
                    "line": line_number,
                    "raw": row,
                    "reason": "missing_category",
                }
            )
            continue

        try:
            amount = int(raw_amount) if raw_amount.lstrip("-").isdigit() else float(raw_amount)
        except ValueError:
            errors.append(
                {
                    "line": line_number,
                    "raw": row,
                    "reason": f"malformed_amount:{raw_amount}",
                }
            )
            continue

        if category not in summary:
            summary[category] = {"count": 0, "sum": 0}
        summary[category]["count"] += 1
        summary[category]["sum"] += amount

    state = "empty" if not summary and not errors else ("recovered_with_errors" if errors and summary else ("error_only" if errors else "ok"))
    return {
        "state": state,
        "categories": summary,
        "errors": errors,
    }


def run_failure_and_recovery_demo():
    """Demonstrate an empty/error state followed by recovery on valid input in one session."""
    empty_batch = analyze_csv_stream("")
    malformed_and_recovered_batch = analyze_csv_stream("A,2\nB,not_a_number\nA,3\nB,4\n")
    return {
        "step_1_empty_state": empty_batch,
        "step_2_failure_and_recovery": malformed_and_recovered_batch,
    }


if __name__ == "__main__":
    print(json.dumps(run_failure_and_recovery_demo(), indent=2))
