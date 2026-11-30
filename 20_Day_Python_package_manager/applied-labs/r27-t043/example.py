"""Day 20 Applied Lab (R27-T043): Isolated Dependencies — Reference Comparison Lab.

Standard library only: no third-party package is needed or imported.
"""

import string
from typing import Dict


def text_statistics(text: str) -> Dict[str, int]:
    """Count the words and the distinct words in ``text``.

    Contract:
    - ``text`` must be a ``str``; anything else raises ``TypeError``.
    - Words are separated by any run of whitespace (spaces, tabs, newlines).
    - Leading/trailing ASCII punctuation is stripped from each word, so
      ``"two,"`` and ``"two"`` are the same word. Punctuation inside a word
      is kept (``"don't"`` is one word). A token that is only punctuation
      (``"--"``) is not a word and is not counted.
    - Comparison is case-insensitive: ``"Two"`` and ``"two"`` are the same
      distinct word.
    - Empty or whitespace-only text has 0 words and 0 distinct words.

    Returns ``{"word_count": int, "unique_word_count": int}``.
    """
    if not isinstance(text, str):
        raise TypeError(f"text must be a str, got {type(text).__name__}.")

    words = []
    for token in text.split():
        word = token.strip(string.punctuation).lower()
        if word:
            words.append(word)

    return {"word_count": len(words), "unique_word_count": len(set(words))}


if __name__ == "__main__":
    sample = "one two two"
    print(f"Input:  {sample!r}")
    print(f"Result: {text_statistics(sample)}")
