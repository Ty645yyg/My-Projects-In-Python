"""Convenient helpers for reading and writing UTF-8 text files."""

from pathlib import Path


def read_text(path: str | Path) -> str:
    """Read a UTF-8 text file and return its contents."""
    return Path(path).read_text(encoding="utf-8")


def write_text(path: str | Path, content: str) -> None:
    """Write text to a file, creating parent directories when needed."""
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(content, encoding="utf-8")


def count_lines(path: str | Path) -> int:
    """Count the lines in a UTF-8 text file."""
    with Path(path).open("r", encoding="utf-8") as file:
        return sum(1 for _ in file)


def list_files(directory: str | Path, pattern: str = "*") -> list[Path]:
    """List files matching a glob pattern in one directory."""
    folder = Path(directory)
    if not folder.is_dir():
        raise NotADirectoryError(folder)
    return sorted(item for item in folder.glob(pattern) if item.is_file())


if __name__ == "__main__":
    sample = Path("sample_data/example.txt")
    write_text(sample, "First line\nSecond line\n")
    print(read_text(sample))
    print("Line count:", count_lines(sample))
