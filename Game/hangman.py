"""A simple text-based word guessing game."""

import random

WORDS = ("python", "computer", "keyboard", "function", "variable", "internet")


def play() -> None:
    """Run one round of the word guessing game."""
    secret = random.choice(WORDS)
    guessed: set[str] = set()
    attempts_left = 7

    print("Guess the hidden word, one letter at a time!")
    while attempts_left > 0:
        display = " ".join(letter if letter in guessed else "_" for letter in secret)
        print("\nWord:", display)
        print("Attempts left:", attempts_left)

        if all(letter in guessed for letter in secret):
            print("You won! The word was:", secret)
            return

        guess = input("Enter a letter (or q to quit): ").strip().lower()
        if guess == "q":
            print("The word was:", secret)
            return
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter one letter.")
            continue
        if guess in guessed:
            print("You already tried that letter.")
            continue

        guessed.add(guess)
        if guess not in secret:
            attempts_left -= 1
            print("Not in the word.")

    print("Game over! The word was:", secret)


if __name__ == "__main__":
    play()
