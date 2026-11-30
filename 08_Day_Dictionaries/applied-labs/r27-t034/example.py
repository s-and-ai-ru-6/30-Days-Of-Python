"""Applied lab R27-T034: inventory mapping with a dictionary.

Invariant, checked after every operation:
  1. every count in the stock is >= 0
  2. a successful change: total(after) == total(before) + sum(changes)
  3. a rejected change raises ValueError and leaves the stock exactly as it was
"""


def total(stock):
    return sum(stock.values())


def apply_changes(stock, changes):
    """Return a new stock dict with signed changes applied.

    >>> apply_changes({'tea': 3}, {'tea': -2, 'coffee': 4})
    {'tea': 1, 'coffee': 4}
    """
    updated = dict(stock)  # work on a copy so a rejected batch never touches stock
    for item, delta in changes.items():
        updated[item] = updated.get(item, 0) + delta
    negative = sorted(item for item, count in updated.items() if count < 0)
    if negative:
        raise ValueError(f"stock would go negative: {', '.join(negative)}")
    return updated


if __name__ == "__main__":
    stock = {"tea": 3}
    print("start:", stock)
    for changes in [{"tea": -2, "coffee": 4}, {"tea": -4}]:
        try:
            stock = apply_changes(stock, changes)
            print(changes, "->", stock)
        except ValueError as error:
            print(changes, "-> rejected:", error, "| stock still", stock)
