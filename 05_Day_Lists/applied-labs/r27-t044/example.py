"""Day 5 Applied Lab (R27-T044): Ordered Deduplication — State/Invariant Lab."""


def remove_duplicates(items):
    """Return a new list with duplicates removed, keeping first occurrences.

    Assumptions (the contract):
    - ``items`` is a list; anything else raises ``TypeError``.
    - Two items are duplicates when ``a == b`` (list equality semantics), so
      ``1``, ``1.0`` and ``True`` count as the same item, while ``1`` and
      ``'1'`` do not. The first one seen is the one kept.
    - Only ``==`` and ``in`` are used (no hashing), so unhashable items such
      as nested lists work too.
    - The input list is never modified. The result is a new list; its items
      are the same objects as in the input (a shallow copy).
    - ``[]`` returns ``[]``.
    """
    if not isinstance(items, list):
        raise TypeError(f"items must be a list, got {type(items).__name__}.")

    result = []
    for item in items:
        # Invariant: before each iteration, `result` holds exactly the
        # distinct items among the elements processed so far, in the order
        # they were first seen. So `item` is appended only if it is new,
        # and an already-seen item leaves `result` unchanged.
        if item not in result:
            result.append(item)
    return result


if __name__ == "__main__":
    numbers = [3, 1, 3, 2, 1]
    print(f"Input:  {numbers}")
    for step in range(1, len(numbers) + 1):
        print(f"Step {step}: element {numbers[step - 1]} -> {remove_duplicates(numbers[:step])}")
    result = remove_duplicates(numbers)
    print(f"Result: {result}")
    print(f"Original after: {numbers}")
    print(f"Empty:  {remove_duplicates([])}")
