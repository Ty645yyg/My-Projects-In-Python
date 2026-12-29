"""A tiny terminal countdown timer."""

import time


def format_time(seconds: int) -> str:
    minutes, remaining_seconds = divmod(seconds, 60)
    hours, minutes = divmod(minutes, 60)
    return f"{hours:02}:{minutes:02}:{remaining_seconds:02}"


def main() -> None:
    print("=== Countdown Timer ===")
    print("Enter a duration in seconds, or q to quit.")

    while True:
        raw = input("\nDuration: ").strip().lower()
        if raw == "q":
            print("Goodbye!")
            return

        try:
            total = int(raw)
            if total < 0:
                raise ValueError
        except ValueError:
            print("Please enter a non-negative whole number.")
            continue

        try:
            while total > 0:
                print(f"\rRemaining: {format_time(total)}", end="", flush=True)
                time.sleep(1)
                total -= 1

            print("\rRemaining: 00:00:00")
            print("\aTime is up!")
        except KeyboardInterrupt:
            print("\nTimer cancelled.")


if __name__ == "__main__":
    main()
