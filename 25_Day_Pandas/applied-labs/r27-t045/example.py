"""R27-T045: group a CSV by category, count and sum amounts.

Malformed amounts are never dropped silently: each one is reported
with its 1-based line number.
Storage is injected (any file-like object), so tests use local fixtures.
"""
import csv
import io
from decimal import Decimal, InvalidOperation


def aggregate(source):
    """source: iterable of CSV lines (file object or io.StringIO).
    Returns (groups, errors).
    groups: {category: {"count": int, "sum": Decimal}}
    errors: list of (line_number, raw_line, reason)
    """
    groups, errors = {}, []
    reader = csv.reader(source)
    for row in reader:
        line_no = reader.line_num
        if not row:
            continue
        if len(row) != 2:
            errors.append((line_no, ",".join(row), "expected 2 fields"))
            continue
        category, amount = row[0].strip(), row[1].strip()
        if not category:
            errors.append((line_no, ",".join(row), "empty category"))
            continue
        try:
            value = Decimal(amount)
            if not value.is_finite():
                raise InvalidOperation
        except InvalidOperation:
            errors.append((line_no, ",".join(row), "malformed amount"))
            continue
        g = groups.setdefault(category, {"count": 0, "sum": Decimal("0")})
        g["count"] += 1
        g["sum"] += value
    return groups, errors


def format_report(groups, errors):
    lines = [f"{c}(count={g['count']},sum={g['sum']})"
             for c, g in sorted(groups.items())]
    lines += [f"line {n}: {reason}: {raw!r}" for n, raw, reason in errors]
    return "\n".join(lines)


if __name__ == "__main__":
    fixture = io.StringIO("A,2\nA,3\nB,4\nB,abc\n")
    print(format_report(*aggregate(fixture)))