"""Roll one or more dice from the command line."""

import random


def roll_dice(count: int = 1, sides: int = 6) -> list[int]:
    """Return count random dice results, each between 1 and sides."""
    if not isinstance(count, int) or isinstance(count, bool) or count < 1:
        raise ValueError("count must be a positive integer")
    if not isinstance(sides, int) or isinstance(sides, bool) or sides < 2:
        raise ValueError("sides must be an integer of at least 2")
    return [random.randint(1, sides) for _ in range(count)]


def main() -> None:
    """Ask for dice settings and display the results."""
    try:
        count = int(input("Number of dice: "))
        sides = int(input("Number of sides per die: "))
        results = roll_dice(count, sides)
    except ValueError as error:
        print("Invalid input:", error)
        return

    print("Results:", results)
    print("Total:", sum(results))


if __name__ == "__main__":
    main()
