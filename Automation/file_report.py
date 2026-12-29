"""Create a simple report about files in a chosen directory.

This script only reads file metadata; it does not modify or delete files.
"""

from pathlib import Path


def get_file_report(directory):
    """Return file names and sizes for files directly inside a directory."""
    root = Path(directory).expanduser()
    if not root.exists():
        raise FileNotFoundError(root)
    if not root.is_dir():
        raise NotADirectoryError(root)

    report = []
    for path in sorted(root.iterdir()):
        if path.is_file():
            report.append({
                "name": path.name,
                "suffix": path.suffix or "(no extension)",
                "size_bytes": path.stat().st_size,
            })
    return report


if __name__ == "__main__":
    folder = input("Directory to inspect: ").strip() or "."
    try:
        for item in get_file_report(folder):
            print(
                f"{item['name']} | {item['suffix']} | "
                f"{item['size_bytes']} bytes"
            )
    except (OSError, ValueError) as error:
        print(f"Could not create report: {error}")
