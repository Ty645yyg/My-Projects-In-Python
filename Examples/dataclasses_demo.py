"""Demonstrate dataclasses for structured Python data."""

from dataclasses import dataclass


@dataclass
class Task:
    """Represent a simple task."""
    title: str
    completed: bool = False

    def mark_done(self) -> None:
        """Mark this task as completed."""
        self.completed = True


def main() -> None:
    """Create, update, and display a task."""
    task = Task("Read the Python documentation")
    print(task)
    task.mark_done()
    print(task)


if __name__ == "__main__":
    main()
