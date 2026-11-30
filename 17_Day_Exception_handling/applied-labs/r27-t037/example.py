"""Applied lab R27-T037: merge defaults with keyword overrides.

Uses two Day 17 topics: packing keyword arguments (**overrides) and
raising / catching an exception for a key that is not allowed.
"""

DEFAULTS = {"limit": 10, "reverse": False}
ALLOWED = frozenset({"limit", "reverse"})


def merge_options(defaults, allowed, **overrides):
    """Return a new dict: defaults updated with overrides.

    Any override whose key is not in allowed raises TypeError, and the
    defaults dict is never changed.

    >>> merge_options(DEFAULTS, ALLOWED, limit=3)
    {'limit': 3, 'reverse': False}
    >>> merge_options(DEFAULTS, ALLOWED, limt=3)
    Traceback (most recent call last):
    ...
    TypeError: unknown option(s): limt
    """
    unknown = sorted(set(overrides) - set(allowed))
    if unknown:
        raise TypeError(f"unknown option(s): {', '.join(unknown)}")
    merged = dict(defaults)
    merged.update(overrides)
    return merged


if __name__ == "__main__":
    print(merge_options(DEFAULTS, ALLOWED, limit=3))
    try:
        merge_options(DEFAULTS, ALLOWED, limt=3)
    except TypeError as error:
        print("rejected:", error)
