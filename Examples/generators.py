"""Examples of memory-friendly Python generators."""

from collections.abc import Iterator


def count_up_to(limit: int) -> Iterator[int]:
    """Yield integers from zero up to, but not including, limit."""
    yield from range(limit)


def read_chunks(text: str, size: int) -> Iterator[str]:
    """Yield a string in chunks of the requested size."""
    if size <= 0:
        raise ValueError("size must be positive")
    for start in range(0, len(text), size):
        yield text[start:start + size]


def fibonacci(limit: int) -> Iterator[int]:
    """Yield Fibonacci numbers until limit values have been produced."""
    a, b = 0, 1
    for _ in range(limit):
        yield a
        a, b = b, a + b


if __name__ == "__main__":
    print(list(count_up_to(5)))
    print(list(read_chunks("abcdefgh", 3)))
    print(list(fibonacci(10)))
