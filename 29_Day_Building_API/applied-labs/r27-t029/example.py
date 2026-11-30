"""Demonstrate the installable r27_t029 word-count package."""

from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parent / "src"))

from fixtures import EXPECTED_COUNTS
from r27_t029 import count_words


def main() -> None:
    for text, expected in EXPECTED_COUNTS:
        actual = count_words(text)
        if actual != expected:
            raise AssertionError(f"{text!r}: expected {expected}, got {actual}")
        print(f"input={text!r} expected={expected} actual={actual}")


if __name__ == "__main__":
    main()
