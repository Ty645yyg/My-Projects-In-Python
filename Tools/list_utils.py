"""Reusable helpers for working with Python lists and iterables."""

from collections.abc import Iterable
from typing import TypeVar

T = TypeVar("T")


def remove_duplicates(items: Iterable[T]) -> list[T]:
    """Return unique items while preserving their original order."""
    result = []
    seen = set()
    for item in items:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result


def flatten(nested: Iterable[Iterable[T]]) -> list[T]:
    """Flatten a one-level nested iterable."""
    return [item for group in nested for item in group]


def chunk(items: list[T], size: int) -> list[list[T]]:
    """Split a list into smaller lists of the requested size."""
    if not isinstance(size, int) or isinstance(size, bool):
        raise TypeError("size must be an integer")
    if size <= 0:
        raise ValueError("size must be positive")
    return [items[index:index + size] for index in range(0, len(items), size)]


def rotate(items: list[T], steps: int = 1) -> list[T]:
    """Return a copy of items rotated to the left by steps positions."""
    if not items:
        return []
    steps %= len(items)
    return items[steps:] + items[:steps]


if __name__ == "__main__":
    print(remove_duplicates([1, 2, 1, 3, 2]))
    print(flatten([[1, 2], [3], [4, 5]]))
    print(chunk([1, 2, 3, 4, 5], 2))
    print(rotate([1, 2, 3, 4], 1))
