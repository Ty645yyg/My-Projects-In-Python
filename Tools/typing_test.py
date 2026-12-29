"""A small terminal typing-speed test.

Run with: python typing_test.py
The test uses only the standard library.
"""

import random
import time

SENTENCES = [
    "Python makes it easy to build useful little tools.",
    "A tiny program can turn an ordinary day into an experiment.",
    "Debugging is the process of teaching a computer what you meant.",
    "Keep learning, keep testing, and remember to save your work.",
    "A good variable name explains more than a long comment.",
]


def main() -> None:
    sentence = random.choice(SENTENCES)

    print("=== Python Typing Test ===")
    print("Type the sentence below as accurately as you can.")
    print("\n" + sentence + "\n")
    input("Press Enter when you are ready...")

    start = time.perf_counter()
    typed = input("\n> ")
    elapsed = max(time.perf_counter() - start, 0.001)

    correct_chars = sum(
        1 for expected, actual in zip(sentence, typed)
        if expected == actual
    )
    accuracy = (correct_chars / max(len(sentence), len(typed), 1)) * 100
    words_per_minute = (len(typed.split()) / elapsed) * 60

    print("\n=== Results ===")
    print(f"Time: {elapsed:.1f} seconds")
    print(f"Accuracy: {accuracy:.1f}%")
    print(f"Speed: {words_per_minute:.1f} words per minute")

    if typed == sentence:
        print("Perfect match! Nice work.")
    else:
        print("Not an exact match. Keep practising!")


if __name__ == "__main__":
    main()
