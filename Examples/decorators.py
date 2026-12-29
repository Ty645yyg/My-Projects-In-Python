"""Practical examples of simple Python decorators."""

from functools import wraps
from time import perf_counter
from collections.abc import Callable
from typing import Any


def announce(function: Callable[..., Any]) -> Callable[..., Any]:
    """Print a message before calling the decorated function."""
    @wraps(function)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        print(f"Calling {function.__name__}...")
        return function(*args, **kwargs)
    return wrapper


def timed(function: Callable[..., Any]) -> Callable[..., Any]:
    """Print the execution time of the decorated function."""
    @wraps(function)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        start = perf_counter()
        try:
            return function(*args, **kwargs)
        finally:
            print(f"{function.__name__} took {perf_counter() - start:.6f}s")
    return wrapper


@announce
@timed
def calculate_total(limit: int) -> int:
    """Return the sum of integers below limit."""
    return sum(range(limit))


if __name__ == "__main__":
    print("Result:", calculate_total(100_000))
