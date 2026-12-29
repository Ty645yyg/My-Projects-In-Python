"""Helpers for loading and saving JSON files."""

import json
from pathlib import Path
from typing import Any


def load_json(path: str | Path) -> Any:
    """Load and return JSON data from a UTF-8 file."""
    with Path(path).open("r", encoding="utf-8") as file:
        return json.load(file)


def save_json(path: str | Path, data: Any, *, indent: int = 4) -> None:
    """Save data as readable UTF-8 JSON, creating parent folders."""
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    with target.open("w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=indent)
        file.write("\n")


if __name__ == "__main__":
    sample = {"project": "My Python Projects", "active": True}
    save_json("data/sample.json", sample)
    print(load_json("data/sample.json"))
