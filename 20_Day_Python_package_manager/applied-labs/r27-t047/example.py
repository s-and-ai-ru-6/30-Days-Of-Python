"""R27-T047 - Day 20 applied lab (added activity): isolated dependencies.

A small text-statistics function that runs in a clean virtual environment.
It has an empty declared dependency set (see requirements.txt): standard
library only, so importing it works even with user-site packages disabled.

Worked example, input -> intermediate state -> output:

    input   : "one two two"
    step 1  : split on whitespace      -> ['one', 'two', 'two']
    step 2  : word count = len(tokens) -> 3
    step 3  : distinct = set(tokens)   -> {'one', 'two'} -> 2
    output  : {'words': 3, 'distinct': 2}
"""


def tokenize(text):
    """Intermediate state 1: the list of words."""
    return text.split()


def text_stats(text):
    """Return the number of words and the number of distinct words."""
    tokens = tokenize(text)
    return {"words": len(tokens), "distinct": len(set(tokens))}


def explain(text):
    """Return the worked explanation for `text` as printable lines."""
    tokens = tokenize(text)
    distinct = sorted(set(tokens))
    stats = text_stats(text)
    return [
        f"input   : {text!r}",
        f"step 1  : split on whitespace -> {tokens}",
        f"step 2  : word count = len(tokens) -> {stats['words']}",
        f"step 3  : distinct = set(tokens) -> {distinct} -> {stats['distinct']}",
        f"output  : {stats}",
    ]


if __name__ == "__main__":
    print("\n".join(explain("one two two")))
