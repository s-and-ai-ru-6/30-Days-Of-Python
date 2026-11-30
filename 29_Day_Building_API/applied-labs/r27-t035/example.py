"""Applied lab R27-T035: an installable word-count package with a CLI.

Storage (reading a file), stdin and stdout are injected into main() so the
tests can swap them for in-memory fakes; nothing here touches time or network.
"""
import argparse
import sys
from pathlib import Path


def count_words(text):
    """Count whitespace-separated words: count_words("a b a") == 3."""
    return len(text.split())


def read_file(path):
    return Path(path).read_text(encoding="utf-8")


def main(argv=None, read=read_file, stdin=None, stdout=None):
    stdin = stdin or sys.stdin
    stdout = stdout or sys.stdout
    parser = argparse.ArgumentParser(
        prog="wordcount",
        description="Count whitespace-separated words in TEXT, a file, or stdin.",
    )
    parser.add_argument("text", nargs="*", help="words to count, e.g. a b a")
    parser.add_argument("--file", help="count the words in this file instead")
    args = parser.parse_args(argv)

    if args.file:
        try:
            text = read(args.file)
        except OSError as error:
            parser.exit(1, f"wordcount: cannot read {args.file}: {error}\n")
    elif args.text:
        text = " ".join(args.text)
    else:
        text = stdin.read()

    print(count_words(text), file=stdout)
    return 0


if __name__ == "__main__":
    sys.exit(main())
