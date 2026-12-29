"""A small arithmetic quiz for the terminal."""

import random
import time


def make_question() -> tuple[str, int]:
    operation = random.choice(["+", "-", "*"])
    if operation == "+":
        a, b = random.randint(1, 50), random.randint(1, 50)
        return f"{a} + {b}", a + b
    if operation == "-":
        a, b = random.randint(1, 50), random.randint(1, 50)
        return f"{a} - {b}", a - b
    a, b = random.randint(2, 12), random.randint(2, 12)
    return f"{a} × {b}", a * b


def main() -> None:
    print("=== Arithmetic Quiz ===")
    print("Answer as many questions as you like. Type q to finish.")

    correct = 0
    total = 0
    started = time.perf_counter()

    while True:
        question, expected = make_question()
        answer = input(f"\n{question} = ").strip().lower()

        if answer == "q":
            break

        total += 1
        try:
            if int(answer) == expected:
                correct += 1
                print("Correct!")
            else:
                print(f"Not quite. The answer is {expected}.")
        except ValueError:
            print("Please enter a whole number, or q to quit.")

    elapsed = time.perf_counter() - started
    print("\n=== Results ===")
    print(f"Correct answers: {correct}/{total}")
    if total:
        print(f"Accuracy: {correct / total * 100:.1f}%")
    print(f"Time: {elapsed:.1f} seconds")


if __name__ == "__main__":
    main()
