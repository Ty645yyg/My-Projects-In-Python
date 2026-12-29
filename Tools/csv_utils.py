"""Small helpers for reading and writing CSV files."""

import csv
from pathlib import Path
from collections.abc import Iterable, Mapping


def read_csv(path: str | Path) -> list[dict[str, str]]:
    """Read a CSV file with a header row into dictionaries."""
    with Path(path).open("r", encoding="utf-8-sig", newline="") as file:
        return list(csv.DictReader(file))


def write_csv(
    path: str | Path,
    rows: Iterable[Mapping[str, object]],
    fieldnames: list[str],
) -> None:
    """Write dictionaries to a CSV file using the provided column names."""
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    with target.open("w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    people = [{"name": "Alex", "age": 20}, {"name": "Sam", "age": 25}]
    write_csv("data/people.csv", people, ["name", "age"])
    print(read_csv("data/people.csv"))
