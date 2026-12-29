"""Word scramble game for the terminal."""

import random

WORDS = [
    "python",
    "keyboard",
    "desktop",
    "minecraft",
    "variable",
    "function",
    "computer",
    "programming",
    "algorithm",
    "window",
]


def scramble(word: str) -> str:
    letters = list(word)
    shuffled = letters[:]
    while shuffled == letters:
        random.shuffle(shuffled)
    return "".join(shuffled)


def main() -> None:
    print("=== Word Scramble ===")
    print("Unscramble the word. Type 'q' to quit.")
    score = 0
    rounds = 0

    while True:
        word = random.choice(WORDS)
        mixed = scramble(word)
        print(f"\nScrambled word: {mixed}")
        answer = input("Your answer: ").strip().lower()

        if answer == "q":
            break

        rounds += 1
        if answer == word:
            score += 1
            print("Correct!")
        else:
            print(f"Not quite! The word was: {word}")

    print(f"\nFinal score: {score}/{rounds}")
    print("Thanks for playing!")


if __name__ == "__main__":
    main()
