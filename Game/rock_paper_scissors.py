"""Play Rock, Paper, Scissors against the computer."""

import random

CHOICES = ("rock", "paper", "scissors")
BEATS = {"rock": "scissors", "paper": "rock", "scissors": "paper"}


def get_result(player: str, computer: str) -> str:
    """Return 'win', 'lose', or 'draw' for a valid round."""
    if player not in CHOICES or computer not in CHOICES:
        raise ValueError("Both choices must be rock, paper, or scissors")
    if player == computer:
        return "draw"
    return "win" if BEATS[player] == computer else "lose"


def play() -> None:
    """Run an interactive game until the player quits."""
    print("Rock, Paper, Scissors!")
    while True:
        player = input("Choose rock, paper, scissors, or q to quit: ").strip().lower()
        if player == "q":
            print("Thanks for playing!")
            return
        if player not in CHOICES:
            print("Invalid choice. Please try again.")
            continue

        computer = random.choice(CHOICES)
        result = get_result(player, computer)
        print(f"Computer chose {computer}.")
        print({"win": "You win!", "lose": "You lose!", "draw": "It's a draw!"}[result])


if __name__ == "__main__":
    play()
