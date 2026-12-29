"""A small collection of reusable text-processing utilities.

Example:
    from text_utils import word_count, is_palindrome

    print(word_count("Hello, Python!"))
    print(is_palindrome("Never odd or even"))
"""

from collections import Counter
import re


def word_count(text):
    """Return the number of words in a string."""
    return len(re.findall(r"\b\w+\b", text, flags=re.UNICODE))


def character_count(text, include_spaces=True):
    """Return the number of characters, optionally excluding whitespace."""
    if include_spaces:
        return len(text)
    return sum(not char.isspace() for char in text)


def reverse_text(text):
    """Return the text with its characters in reverse order."""
    return text[::-1]


def is_palindrome(text):
    """Check whether text is a palindrome, ignoring case and punctuation."""
    normalized = re.sub(r"[^\w]", "", text, flags=re.UNICODE).casefold()
    return normalized == normalized[::-1]


def most_common_words(text, limit=5):
    """Return up to 'limit' most common words as (word, count) pairs."""
    if limit < 0:
        raise ValueError("limit must be >= 0")

    words = re.findall(r"\b\w+\b", text.casefold(), flags=re.UNICODE)
    return Counter(words).most_common(limit)


if __name__ == "__main__":
    sample = "Hello, Python! Python is fun."
    print("Sample text:", sample)
    print("Words:", word_count(sample))
    print("Characters:", character_count(sample))
    print("Most common words:", most_common_words(sample))
    print('Is "Never odd or even" a palindrome?', is_palindrome("Never odd or even"))
