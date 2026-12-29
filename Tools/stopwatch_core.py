"""A small reusable stopwatch class based on a monotonic clock."""

from time import monotonic


class Stopwatch:
    """Measure elapsed time with start, stop, and reset operations."""

    def __init__(self) -> None:
        self._started_at: float | None = None
        self._elapsed = 0.0

    @property
    def running(self) -> bool:
        """Return whether the stopwatch is currently running."""
        return self._started_at is not None

    @property
    def elapsed(self) -> float:
        """Return elapsed time in seconds."""
        if self._started_at is None:
            return self._elapsed
        return self._elapsed + monotonic() - self._started_at

    def start(self) -> None:
        """Start or resume the stopwatch."""
        if not self.running:
            self._started_at = monotonic()

    def stop(self) -> float:
        """Stop the stopwatch and return the elapsed time."""
        if self._started_at is not None:
            self._elapsed += monotonic() - self._started_at
            self._started_at = None
        return self._elapsed

    def reset(self) -> None:
        """Reset elapsed time and stop the stopwatch."""
        self._started_at = None
        self._elapsed = 0.0


if __name__ == "__main__":
    watch = Stopwatch()
    watch.start()
    input("Press Enter to stop...")
    print(f"Elapsed: {watch.stop():.3f} seconds")
