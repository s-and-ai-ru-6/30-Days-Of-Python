from datetime import date
import json
import re

DATE_TOKEN_PATTERN = re.compile(
    r"(?<!\d)(?P<year>\d{4})-(?P<month>\d{2})-(?P<day>\d{2})(?!\d)"
)


def extract_and_validate_date(text):
    """Extract YYYY-MM-DD via named groups, then validate the calendar date separately."""
    match = DATE_TOKEN_PATTERN.search(text)
    if match is None:
        return {
            "input": text,
            "matched_token": None,
            "groups": None,
            "is_valid_date": False,
            "validated_iso_date": None,
            "reason": "no_pattern_match",
        }

    groups = match.groupdict()
    year = int(groups["year"])
    month = int(groups["month"])
    day = int(groups["day"])

    try:
        parsed = date(year, month, day)
        return {
            "input": text,
            "matched_token": match.group(0),
            "groups": groups,
            "is_valid_date": True,
            "validated_iso_date": parsed.isoformat(),
            "reason": "valid_calendar_date",
        }
    except ValueError as exc:
        return {
            "input": text,
            "matched_token": match.group(0),
            "groups": groups,
            "is_valid_date": False,
            "validated_iso_date": None,
            "reason": str(exc),
        }


def run_worked_examples():
    samples = [
        "Leap year checkpoint on 2024-02-29 passed.",
        "Invalid non-leap date 2023-02-29 in log.",
        "Plain log line without any date token.",
    ]
    return [extract_and_validate_date(item) for item in samples]


if __name__ == "__main__":
    print(json.dumps(run_worked_examples(), indent=2))