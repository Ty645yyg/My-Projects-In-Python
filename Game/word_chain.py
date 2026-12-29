"""Word Chain — a small terminal word game.

Enter an English word that starts with the last letter of the previous word.
The computer will then choose a word of its own. No word can be reused.
"""

import random

WORDS = [
    "apple", "elephant", "tiger", "rabbit", "tree", "eagle", "engine",
    "earth", "house", "egg", "garden", "night", "table", "energy",
    "yellow", "window", "water", "river", "robot", "train", "number",
    "rain", "nest", "star", "rocket", "kiwi", "island", "dragon",
    "notebook", "keyboard", "door", "ring", "grape", "planet", "tomato",
    "orange", "emerald", "desk", "kite", "envelope", "echo", "owl",
]


def available_words(used, first_letter=None):
    return [
        word for word in WORDS
        if word not in used and (first_letter is None or word.startswith(first_letter))
    ]


def main():
    print("=== WORD CHAIN ===")
    print("Type a word that starts with the last letter of the previous word.")
    print("Words cannot be repeated. Type 'quit' to leave.\n")

    used = set()
    current = random.choice(WORDS)
    used.add(current)
    print(f"Computer starts: {current}")

    while True:
        required = current[-1]
        player = input(f"Your word (starts with '{required}'): ").strip().lower()

        if player == "quit":
            print(f"Thanks for playing! You used {len(used) - 1} words.")
            break
        if not player.isalpha():
            print("Please enter a word using letters only.")
            continue
        if not player.startswith(required):
            print(f"That word must start with '{required}'.")
            continue
        if player not in WORDS:
            print("That word is not in this game's word list.")
            continue
        if player in used:
            print("That word has already been used.")
            continue

        used.add(player)
        current = player
        choices = available_words(used, current[-1])

        if not choices:
            print("No words left for the computer. You win!")
            break

        current = random.choice(choices)
        used.add(current)
        print(f"Computer: {current}")
        print(f"Words used: {len(used)}")


if __name__ == "__main__":
    main()
