"""Basic statistical functions without third-party dependencies."""

from collections.abc import Iterable
from statistics import median, mode, multimode


def summary(values: Iterable[float]) -> dict[str, float]:
    """Return count, minimum, maximum, mean, and median."""
    data = list(values)
    if not data:
        raise ValueError("values cannot be empty")
    return {
        "count": len(data),
        "min": min(data),
        "max": max(data),
        "mean": sum(data) / len(data),
        "median": float(median(data)),
    }


def modes(values: Iterable[float]) -> list[float]:
    """Return all values that occur most frequently."""
    data = list(values)
    if not data:
        raise ValueError("values cannot be empty")
    return multimode(data)


if __name__ == "__main__":
    numbers = [2, 4, 4, 6, 8, 8, 10]
    print(summary(numbers))
    print("Modes:", modes(numbers))
