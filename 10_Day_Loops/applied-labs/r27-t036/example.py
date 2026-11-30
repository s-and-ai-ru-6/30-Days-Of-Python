"""Applied lab R27-T036: run-length encoding with loops, then a small refactor.

encode_original() is the working starting point, kept so the tests can
capture its behaviour. encode() has the same contract but moves one
responsibility, "how long is the run starting here?", into run_length_at().
"""
import sys


def encode_original(text):
    """Working version: one loop does both the scanning and the counting."""
    pairs = []
    for char in text:
        if pairs and pairs[-1][0] == char:
            pairs[-1] = (char, pairs[-1][1] + 1)
        else:
            pairs.append((char, 1))
    return pairs


def run_length_at(text, start):
    """Count how many times text[start] repeats from index start onwards."""
    end = start
    while end < len(text) and text[end] == text[start]:
        end += 1
    return end - start


def encode(text):
    """Refactored version: "aaabbc" -> [('a', 3), ('b', 2), ('c', 1)]."""
    pairs = []
    i = 0
    while i < len(text):
        count = run_length_at(text, i)
        pairs.append((text[i], count))
        i += count
    return pairs


if __name__ == "__main__":
    for text in sys.argv[1:] or ["aaabbc", "", "aaa"]:
        print(repr(text), "->", encode(text))
