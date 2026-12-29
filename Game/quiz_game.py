"""A small multiple-choice quiz game."""

QUESTIONS = [
    ("Which keyword defines a function in Python?", ("func", "def", "function"), "b"),
    ("Which type stores unique items?", ("list", "tuple", "set"), "c"),
    ("What does len() return?", ("Item count", "An item", "A type"), "a"),
    ("Which symbol starts a comment?", ("//", "#", "/*"), "b"),
]


def play() -> None:
    """Ask each question and show the final score."""
    score = 0
    for number, (question, choices, answer) in enumerate(QUESTIONS, start=1):
        print(f"\n{number}. {question}")
        for label, choice in zip("abc", choices):
            print(f"  {label}) {choice}")

        guess = input("Your answer: ").strip().lower()
        if guess == answer:
            print("Correct!")
            score += 1
        else:
            print(f"Incorrect. The answer was {answer.upper()}.")

    print(f"\nFinal score: {score}/{len(QUESTIONS)}")


if __name__ == "__main__":
    play()
