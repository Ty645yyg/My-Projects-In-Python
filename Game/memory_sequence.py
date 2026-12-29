"""Terminal memory sequence game.

Memorize the displayed sequence, then type it back.
"""

import random
import time

SYMBOLS = ["A", "S", "D", "F", "J", "K", "L"]


def make_sequence(length: int) -> str:
    return "".join(random.choice(SYMBOLS) for _ in range(length))


def main() -> None:
    print("=== Memory Sequence ===")
    print("Memorize the sequence, then type it exactly.")
    level = 1

    while True:
        sequence = make_sequence(level + 2)
        print(f"\nLevel {level}")
        print("Remember:", sequence)
        time.sleep(1.5 + level * 0.25)
        print("\n" * 35)

        answer = input("Sequence: ").strip().upper()
        if answer != sequence:
            print(f"Not quite! The sequence was {sequence}.")
            print(f"You reached level {level}.")
            break

        print("Correct! Next level...")
        level += 1
        time.sleep(0.7)


if __name__ == "__main__":
    main()
