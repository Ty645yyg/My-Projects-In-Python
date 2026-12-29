"""Flip a virtual coin and keep a running score."""

import random


def flip() -> str:
    """Return either 'heads' or 'tails'."""
    return random.choice(("heads", "tails"))


def play() -> None:
    """Let the player guess coin flips until they quit."""
    score = 0
    print("Coin Flip! Guess heads or tails.")
    while True:
        guess = input("Your guess (or q to quit): ").strip().lower()
        if guess == "q":
            break
        if guess not in {"heads", "tails"}:
            print("Please enter heads or tails.")
            continue

        result = flip()
        print("The coin landed on:", result)
        if guess == result:
            score += 1
            print("Correct! Score:", score)
        else:
            print("Not this time. Score:", score)

    print("Final score:", score)


if __name__ == "__main__":
    play()
