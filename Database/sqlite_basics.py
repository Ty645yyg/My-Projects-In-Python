"""Create and query a tiny SQLite database in memory."""

import sqlite3


def main():
    with sqlite3.connect(":memory:") as connection:
        connection.execute(
            """
            CREATE TABLE tasks (
                id INTEGER PRIMARY KEY,
                title TEXT NOT NULL,
                completed INTEGER NOT NULL DEFAULT 0
            )
            """
        )

        connection.executemany(
            "INSERT INTO tasks (title, completed) VALUES (?, ?)",
            [
                ("Learn SQLite", 1),
                ("Build a Python project", 0),
                ("Write tests", 0),
            ],
        )

        rows = connection.execute(
            "SELECT id, title, completed FROM tasks ORDER BY id"
        ).fetchall()

        for task_id, title, completed in rows:
            status = "done" if completed else "pending"
            print(f"{task_id}. {title} [{status}]")


if __name__ == "__main__":
    main()
