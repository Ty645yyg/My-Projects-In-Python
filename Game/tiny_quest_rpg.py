"""Tiny Quest — a turn-based fantasy RPG for the terminal.

Explore a small world, collect coins, find a potion, and face a
fantasy boss. Combat is abstract and non-graphic.
"""

import random

def choose(options):
    while True:
        answer = input("> ").strip().lower()
        if answer in options:
            return answer
        print("Choose: " + ", ".join(options))


def main():
    print("=== TINY QUEST ===")
    print("You are an adventurer on a quest to find the Crystal Crown.")
    name = input("Hero name: ").strip() or "Wanderer"
    hp, max_hp, coins, potions, xp = 30, 30, 0, 1, 0

    print(f"\nWelcome, {name}! Your journey begins in the Green Valley.")

    while hp > 0:
        print(f"\nHP: {hp}/{max_hp} | Coins: {coins} | Potions: {potions} | XP: {xp}")
        print("\n1) Explore the forest")
        print("2) Visit the village")
        print("3) Check status")
        print("4) Quit")
        action = choose({"1", "2", "3", "4"})

        if action == "1":
            event = random.choice(["slime", "chest", "herbs", "quiet"])
            if event == "slime":
                enemy_hp = random.randint(9, 15)
                print("\nA bouncy slime appears!")
                while enemy_hp > 0 and hp > 0:
                    print(f"Your HP: {hp} | Slime HP: {enemy_hp}")
                    print("1) Spark spell  2) Guard  3) Potion")
                    move = choose({"1", "2", "3"})
                    if move == "1":
                        damage = random.randint(4, 8)
                        enemy_hp -= damage
                        print(f"Your spell deals {damage} points.")
                    elif move == "2":
                        print("You prepare a guard. The next hit is reduced.")
                    elif potions:
                        potions -= 1
                        healed = min(10, max_hp - hp)
                        hp += healed
                        print(f"You recover {healed} HP.")
                    else:
                        print("You have no potions.")
                    if enemy_hp > 0:
                        damage = random.randint(2, 5)
                        if move == "2":
                            damage = max(1, damage // 2)
                        hp -= damage
                        print(f"The slime bumps into you: -{damage} HP.")
                if hp > 0:
                    reward = random.randint(4, 8)
                    coins += reward
                    xp += 5
                    print(f"You win! Found {reward} coins and gained 5 XP.")
            elif event == "chest":
                reward = random.randint(5, 12)
                coins += reward
                print(f"You found a treasure chest with {reward} coins!")
            elif event == "herbs":
                potions += 1
                print("You found herbs and made one potion.")
            else:
                print("The forest is peaceful. You enjoy the quiet.")

        elif action == "2":
            print("\nVillage shop: 1) Buy potion (6 coins)  2) Leave")
            shop = choose({"1", "2"})
            if shop == "1":
                if coins >= 6:
                    coins -= 6
                    potions += 1
                    print("Potion purchased!")
                else:
                    print("You need 6 coins.")
        elif action == "3":
            print(f"\n{ name } — Level {1 + xp // 20}, XP {xp}, HP {hp}/{max_hp}")
        else:
            print("Thanks for playing Tiny Quest!")
            return

    print("\nYour adventure has ended. Try again and explore a different path!")


if __name__ == "__main__":
    main()
