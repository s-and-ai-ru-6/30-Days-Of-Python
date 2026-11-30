"""Applied lab R27-T038: keyword merging, failure and recovery.

merge_options() rejects keys outside an explicit allowed set. run_requests()
and the stdin loop below show that a rejected request is reported, the last
good options are kept, and the next valid request succeeds in the same run.
"""
import json
import sys

DEFAULTS = {"limit": 10, "reverse": False}
ALLOWED = frozenset({"limit", "reverse"})


def merge_options(defaults, allowed, **overrides):
    """Return a new dict: defaults updated with overrides; unknown keys raise TypeError."""
    unknown = sorted(set(overrides) - set(allowed))
    if unknown:
        raise TypeError(f"unknown option(s): {', '.join(unknown)}")
    merged = dict(defaults)
    merged.update(overrides)
    return merged


def run_requests(defaults, allowed, requests):
    """Handle each overrides dict in turn without stopping on a bad one.

    Returns (current options, log). A rejected request leaves the current
    options as they were, so the next valid request recovers.

    >>> current, log = run_requests(DEFAULTS, ALLOWED, [{'limt': 3}, {'limit': 3}])
    >>> log
    [('rejected', 'unknown option(s): limt'), ('ok', {'limit': 3, 'reverse': False})]
    >>> current
    {'limit': 3, 'reverse': False}
    """
    current = dict(defaults)
    log = []
    for overrides in requests:
        try:
            current = merge_options(defaults, allowed, **overrides)
            log.append(("ok", current))
        except TypeError as error:
            log.append(("rejected", str(error)))
    return current, log


def parse_line(line):
    """Turn 'limit=3 reverse=true' into {'limit': 3, 'reverse': True}."""
    overrides = {}
    for pair in line.split():
        key, sep, value = pair.partition("=")
        if not sep:
            raise ValueError(f"expected key=value, got {pair!r}")
        overrides[key] = json.loads(value)
    return overrides


def main(lines, out=sys.stdout):
    """One request per line; errors are printed and the loop keeps going."""
    current = dict(DEFAULTS)
    print("start:", current, file=out)
    for line in lines:
        try:
            current = merge_options(DEFAULTS, ALLOWED, **parse_line(line))
            print(f"{line.strip()!r} -> {current}", file=out)
        except (TypeError, ValueError) as error:
            print(f"{line.strip()!r} -> rejected: {error} | keeping {current}", file=out)
    return current


if __name__ == "__main__":
    main(sys.stdin if not sys.stdin.isatty() else ["limt=3", "limit=3"])
