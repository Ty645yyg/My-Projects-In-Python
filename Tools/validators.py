"""Reusable validation helpers for common input types."""

import re


def is_valid_email(value: str) -> bool:
    """Perform a practical, basic email-format check."""
    if not isinstance(value, str) or len(value) > 254:
        return False
    return re.fullmatch(r"[^\s@]+@[^\s@]+\.[^\s@]+", value) is not None


def is_valid_username(value: str) -> bool:
    """Allow 3-20 letters, digits, or underscores; require a letter first."""
    return (
        isinstance(value, str)
        and re.fullmatch(r"[A-Za-z][A-Za-z0-9_]{2,19}", value) is not None
    )


def is_integer(value: str) -> bool:
    """Return whether a string can be parsed as an integer."""
    if not isinstance(value, str):
        return False
    try:
        int(value.strip())
        return True
    except ValueError:
        return False


if __name__ == "__main__":
    print(is_valid_email("hello@example.com"))
    print(is_valid_username("python_dev"))
    print(is_integer("42"))
