"""Convenient random selection and shuffling helpers."""

import random
from collections.abc import Sequence
from typing import TypeVar

T = TypeVar("T")


def pick(items: Sequence[T]) -> T:
    """Return one random item from a non-empty sequence."""
    if not items:
        raise ValueError("items cannot be empty")
    return random.choice(items)


def sample(items: Sequence[T], count: int) -> list[T]:
    """Return count unique random items from a sequence."""
    if count < 0 or count > len(items):
        raise ValueError("count must be between zero and the sequence length")
    return random.sample(items, count)


def shuffled(items: Sequence[T]) -> list[T]:
    """Return a shuffled copy without changing the original sequence."""
    result = list(items)
    random.shuffle(result)
    return result


if __name__ == "__main__":
    names = ["Alex", "Sam", "Taylor", "Jordan"]
    print("Pick:", pick(names))
    print("Sample:", sample(names, 2))
    print("Shuffled:", shuffled(names))
