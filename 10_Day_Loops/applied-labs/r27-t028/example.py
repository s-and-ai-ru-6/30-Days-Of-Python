"""Run-length encode text and count the input-symbol loop visits."""

from __future__ import annotations

from fixtures import EXAMPLE_CASES, SCALE_CASES


def run_length_encode_with_operation_count(
    text: str,
) -> tuple[list[tuple[str, int]], int]:
    """Return (symbol/count pairs, number of input symbols visited).

    The counter records iterations of the loop over the input. It is an
    operation count for this implementation, not a wall-clock benchmark.
    """
    if not isinstance(text, str):
        raise TypeError("text must be a string")

    encoded = []
    current_symbol = None
    run_length = 0
    symbol_visits = 0

    for symbol in text:
        symbol_visits += 1
        if current_symbol is None:
            current_symbol = symbol
            run_length = 1
        elif symbol == current_symbol:
            run_length += 1
        else:
            encoded.append((current_symbol, run_length))
            current_symbol = symbol
            run_length = 1

    if current_symbol is not None:
        encoded.append((current_symbol, run_length))

    return encoded, symbol_visits


def run_length_encode(text: str) -> list[tuple[str, int]]:
    """Return consecutive runs as (symbol, count) pairs."""
    encoded, _ = run_length_encode_with_operation_count(text)
    return encoded


def main() -> None:
    for text, expected in EXAMPLE_CASES:
        actual, visits = run_length_encode_with_operation_count(text)
        if actual != expected:
            raise AssertionError(f"{text!r}: expected {expected!r}, got {actual!r}")
        print(
            f"input={text!r} expected={expected!r} "
            f"actual={actual!r} symbol_visits={visits}"
        )

    for text, expected in SCALE_CASES:
        actual, visits = run_length_encode_with_operation_count(text)
        if actual != expected:
            raise AssertionError(f"scale {len(text)}: expected {expected!r}, got {actual!r}")
        print(
            f"input_size={len(text)} expected={expected!r} "
            f"actual={actual!r} symbol_visits={visits}"
        )


if __name__ == "__main__":
    main()
