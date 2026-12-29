"""Small helpers for parsing and formatting dates and times."""

from datetime import date, datetime, timedelta


def days_between(first: date, second: date) -> int:
    """Return the absolute number of days between two dates."""
    return abs((second - first).days)


def add_days(value: date, days: int) -> date:
    """Return a date shifted by the given number of days."""
    return value + timedelta(days=days)


def parse_date(value: str, fmt: str = "%Y-%m-%d") -> date:
    """Parse a date string using the supplied strftime format."""
    return datetime.strptime(value, fmt).date()


def format_datetime(value: datetime, fmt: str = "%Y-%m-%d %H:%M:%S") -> str:
    """Format a datetime using the supplied strftime format."""
    return value.strftime(fmt)


if __name__ == "__main__":
    today = date.today()
    print("Today:", today)
    print("In seven days:", add_days(today, 7))
    print("Days until the end of the year:", days_between(today, date(today.year, 12, 31)))
