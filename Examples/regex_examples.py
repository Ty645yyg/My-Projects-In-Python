"""Useful introductory examples of Python regular expressions."""

import re


def find_numbers(text: str) -> list[int]:
    """Extract whole numbers from text."""
    return [int(match) for match in re.findall(r"\b\d+\b", text)]


def find_words_starting_with(text: str, letter: str) -> list[str]:
    """Find words beginning with a given letter, ignoring case."""
    if len(letter) != 1 or not letter.isalpha():
        raise ValueError("letter must be one alphabetic character")
    pattern = rf"\b{re.escape(letter)}\w*"
    return re.findall(pattern, text, flags=re.IGNORECASE)


if __name__ == "__main__":
    sample = "Python 3 has 100 reasons to be useful."
    print(find_numbers(sample))
    print(find_words_starting_with("Python projects are pretty practical.", "p"))
