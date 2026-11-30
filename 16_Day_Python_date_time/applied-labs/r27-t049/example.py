"""R27-T049 - Day 16 applied lab (added activity): timezone-aware timestamps.

Parse ISO-8601 timestamps that carry a UTC offset and compute elapsed seconds
in UTC. A timestamp with no offset is rejected, because it does not name a
single moment in time.

Input-scale experiment: run the same pair-processing at three bounded sizes and
report operation counts (parses and subtractions). Counts, not timings, are
reported, so the result is deterministic and no speed threshold is imposed.
"""
from datetime import datetime, timedelta, timezone

SIZES = (10, 100, 1000)


def parse_timestamp(text):
    """Return an aware datetime converted to UTC. Raise ValueError if no offset."""
    moment = datetime.fromisoformat(text)
    if moment.tzinfo is None or moment.utcoffset() is None:
        raise ValueError(f"timestamp has no UTC offset: {text!r}")
    return moment.astimezone(timezone.utc)


def elapsed_seconds(first, second, counts=None):
    """Seconds from `first` to `second`, both ISO-8601 with offsets."""
    a = parse_timestamp(first)
    b = parse_timestamp(second)
    if counts is not None:
        counts["parses"] += 2
        counts["subtractions"] += 1
    return (b - a).total_seconds()


def make_pairs(n):
    """n deterministic pairs; every pair differs by exactly 1800 seconds."""
    start = datetime(2024, 1, 1, tzinfo=timezone.utc)
    ist = timezone(timedelta(hours=5, minutes=30))
    pairs = []
    for i in range(n):
        moment = start + timedelta(minutes=i)
        pairs.append(
            (
                moment.astimezone(ist).isoformat(),
                (moment + timedelta(seconds=1800)).isoformat(),
            )
        )
    return pairs


def run_batch(n):
    """Process n pairs; return the size, total elapsed seconds and operation counts."""
    counts = {"parses": 0, "subtractions": 0}
    total = sum(elapsed_seconds(a, b, counts) for a, b in make_pairs(n))
    return {"pairs": n, "total_seconds": total, **counts}


if __name__ == "__main__":
    print(elapsed_seconds("2024-01-01T10:00:00+05:30", "2024-01-01T05:00:00+00:00"))
    for n in SIZES:
        print(run_batch(n))
