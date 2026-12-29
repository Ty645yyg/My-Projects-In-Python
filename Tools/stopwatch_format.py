"""Format elapsed time values for readable output."""


def format_duration(seconds: float) -> str:
    """Format seconds as HH:MM:SS, with optional milliseconds."""
    if seconds < 0:
        raise ValueError("seconds cannot be negative")

    total_ms = round(seconds * 1000)
    whole_seconds, milliseconds = divmod(total_ms, 1000)
    hours, remainder = divmod(whole_seconds, 3600)
    minutes, secs = divmod(remainder, 60)
    return f"{hours:02}:{minutes:02}:{secs:02}.{milliseconds:03}"


if __name__ == "__main__":
    print(format_duration(3661.527))
