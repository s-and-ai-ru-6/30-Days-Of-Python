"""R27-T048 - Day 15 applied lab (added activity): specific error recovery.

parse_ints turns records into integers. Records that are not valid integers are
collected as (index, record) errors instead of stopping the run. Only
ValueError is handled, because that is what int() raises for a bad string.
Anything else (for example a TypeError from None) is a different bug and is
deliberately NOT swallowed. There is no bare `except`.
"""


def parse_ints(records):
    """Return (values, errors). errors is a list of (index, record) pairs."""
    values = []
    errors = []
    for index, record in enumerate(records):
        try:
            values.append(int(record))
        except ValueError:
            errors.append((index, record))
    return values, errors


def run_demo():
    """Failure first, then recovery on the next input, in the same process."""
    steps = []
    # 1. Failure / empty state: nothing valid, so no values, one error.
    steps.append(("bad", ["bad"], parse_ints(["bad"])))
    # 2. Recovery: the next input is parsed normally without restarting.
    records = ["3", "bad", "-2"]
    steps.append(("recovered", records, parse_ints(records)))
    return steps


if __name__ == "__main__":
    for label, records, (values, errors) in run_demo():
        print(f"{label:<9}: {records} -> values={values} errors={errors}")
