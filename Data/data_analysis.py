"""Simple data analysis using only the Python standard library."""

from statistics import mean, median, pstdev


def summarize(values):
    """Return common descriptive statistics for a non-empty sequence."""
    if not values:
        raise ValueError("values must not be empty")
    return {
        "count": len(values),
        "minimum": min(values),
        "maximum": max(values),
        "mean": mean(values),
        "median": median(values),
        "population_std_dev": pstdev(values),
    }


if __name__ == "__main__":
    measurements = [12, 15, 13, 18, 14, 16, 12]
    for name, value in summarize(measurements).items():
        print(f"{name}: {value}")
