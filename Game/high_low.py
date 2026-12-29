"""Guess whether the next card value will be higher or lower."""

import random


def play() -> None:
    """Play until a guess is incorrect or the player quits."""
    current = random.randint(1, 13)
    score = 0
    print("High or Low? Card values range from 1 to 13.")

    while True:
        print("Current card:", current)
        guess = input("Will the next card be higher or lower? (h/l/q): ").strip().lower()
        if guess == "q":
            break
        if guess not in {"h", "l"}:
            print("Enter h, l, or q.")
            continue

        next_card = random.randint(1, 13)
        print("Next card:", next_card)
        if next_card == current:
            print("It's a tie. No point awarded.")
        elif (guess == "h" and next_card > current) or (guess == "l" and next_card < current):
            score += 1
            print("Correct! Score:", score)
        else:
            print("That guess was incorrect.")
            break
        current = next_card

    print("Final score:", score)


if __name__ == "__main__":
    play()
