"""R27-T046 - Day 17 applied lab (added activity): keyword merging.

Merge defaults with keyword overrides using an explicit allowed-key set.
Unknown keys are rejected with a clear exception.

The module keeps the original working version (merge_options_original) next to
the refactored one (merge_options). The refactor extracts one responsibility,
reject_unknown_keys, without changing the contract.
"""

DEFAULTS = {"limit": 10, "reverse": False}
ALLOWED_KEYS = frozenset(DEFAULTS)


class UnknownOptionError(KeyError):
    """Raised when an override key is not in the allowed set."""


def merge_options_original(defaults, **overrides):
    """Working version: validation and merging are tangled together."""
    allowed = set(defaults)
    merged = dict(defaults)
    for key, value in overrides.items():
        if key not in allowed:
            raise UnknownOptionError(key)
        merged[key] = value
    return merged


def reject_unknown_keys(overrides, allowed):
    """Extracted responsibility: raise UnknownOptionError for any key not allowed."""
    for key in overrides:
        if key not in allowed:
            raise UnknownOptionError(key)


def merge_options(defaults, **overrides):
    """Refactored version: validate first, then merge. Same contract."""
    reject_unknown_keys(overrides, set(defaults))
    return {**defaults, **overrides}


if __name__ == "__main__":
    print(merge_options(DEFAULTS, limit=3))  # {'limit': 3, 'reverse': False}
    try:
        merge_options(DEFAULTS, limt=3)
    except UnknownOptionError as error:
        print("rejected:", error)
