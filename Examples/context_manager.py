"""Demonstrate a custom context manager for elapsed time."""

from time import perf_counter


class Timer:
    """Print the duration of a with-block when it finishes."""

    def __enter__(self) -> "Timer":
        self.started_at = perf_counter()
        return self

    def __exit__(self, exc_type, exc_value, traceback) -> bool:
        self.elapsed = perf_counter() - self.started_at
        print(f"Block completed in {self.elapsed:.6f} seconds")
        return False


if __name__ == "__main__":
    with Timer():
        total = sum(range(1_000_000))
    print("Total:", total)
