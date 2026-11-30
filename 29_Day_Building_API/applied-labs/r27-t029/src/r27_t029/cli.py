"""Command-line interface for the word-count package."""

import argparse

from . import count_words


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        prog="word-count",
        description="Count whitespace-separated words in text.",
    )
    parser.add_argument("text", help="Text to count as one quoted argument")
    arguments = parser.parse_args(argv)
    print(count_words(arguments.text))
    return 0
