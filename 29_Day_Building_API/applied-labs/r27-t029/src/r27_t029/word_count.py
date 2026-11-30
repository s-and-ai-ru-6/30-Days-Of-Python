"""Count whitespace-separated words in text."""


def count_words(text: str) -> int:
    """Count runs of non-whitespace characters in ``text``."""
    if not isinstance(text, str):
        raise TypeError("text must be a string")

    word_count = 0
    in_word = False

    for character in text:
        if character.isspace():
            in_word = False
        elif not in_word:
            word_count += 1
            in_word = True

    return word_count
