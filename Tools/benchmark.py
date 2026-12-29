"""Measure how long a callable takes to execute."""

from collections.abc import Callable
from time import perf_counter
from typing import Any


def benchmark(
    function: Callable[..., Any],
    *args: Any,
    repeat: int = 1,
    **kwargs: Any,
) -> tuple[Any, float]:
    """Run a function repeatedly and return its last result and total seconds."""
    if not isinstance(repeat, int) or isinstance(repeat, bool) or repeat < 1:
        raise ValueError("repeat must be a positive integer")

    start = perf_counter()
    result = None
    for _ in range(repeat):
        result = function(*args, **kwargs)
    elapsed = perf_counter() - start
    return result, elapsed


if __name__ == "__main__":
    result, seconds = benchmark(sum, range(100_000), repeat=100)
    print("Result:", result)
    print(f"Elapsed: {seconds:.6f} seconds")
