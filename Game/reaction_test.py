"""Reaction-time test for the terminal.

Press Enter as soon as the GO signal appears.
This program is a simple game and does not measure medical reflexes.
"""

import random
import time


def main() -> None:
    print("=== Reaction Time Test ===")
    print("Press Enter when the GO signal appears.")
    input("Press Enter to get ready...")

    delay = random.uniform(2.0, 5.0)
    print("Wait for it...")
    time.sleep(delay)

    print("\nGO!")
    start = time.perf_counter()
    input()
    elapsed = time.perf_counter() - start

    print(f"Your reaction time: {elapsed * 1000:.0f} ms")

    if elapsed < 0.20:
        print("Lightning fast!")
    elif elapsed < 0.35:
        print("Nice reaction!")
    elif elapsed < 0.60:
        print("Good try!")
    else:
        print("Keep practising!")

    print("(The result includes a little keyboard and terminal delay.)")


if __name__ == "__main__":
    main()
