"""Pocket Dungeon — a tiny turn-based terminal RPG.

Explore rooms, collect equipment, and defeat the dungeon guardian.
Combat is abstract and non-graphic. Everything is stored in memory.
"""

import random

ROOMS = [
    ("Quiet chamber", "Nothing moves here. You catch your breath.", "rest"),
    ("Old chest", "You discover a dusty treasure chest.", "treasure"),
    ("Mossy corner", "A patch of healing herbs grows between the stones.", "herbs"),
    ("Training room", "A practice dummy helps you improve your skills.", "training"),
    ("Goblin guard", "A mischievous goblin challenges you to a duel.", "battle"),
]


def ask(prompt, choices):
    while True:
        value = input(prompt).strip().lower()
        if value in choices:
            return value
        print("Choose " + " or ".join(choices) + ".")


def battle(hero):
    enemy_hp = random.randint(10, 16)
    print("\nA dungeon goblin appears!")
    while enemy_hp > 0 and hero["hp"] > 0:
        print(f"\nYour HP: {hero['hp']} | Goblin HP: {enemy_hp}")
        print("1) Strike  2) Defend  3) Use potion")
        move = ask("> ", {"1", "2", "3"})
        defending = move == "2"

        if move == "1":
            damage = random.randint(4, 8) + hero["bonus"]
            enemy_hp -= damage
            print(f"You score {damage} points.")
        elif move == "2":
            print("You prepare to block the next hit.")
        elif hero["potions"] > 0:
            hero["potions"] -= 1
            healed = min(12, hero["max_hp"] - hero["hp"])
            hero["hp"] += healed
            print(f"You recover {healed} HP.")
        else:
            print("No potions left!")

        if enemy_hp > 0:
            damage = random.randint(2, 6)
            if defending:
                damage = max(1, damage // 2)
            hero["hp"] -= damage
            print(f"The goblin scores {damage} points.")

    if hero["hp"] > 0:
        hero["gold"] += 5
        hero["xp"] += 8
        print("Victory! You earned 5 gold and 8 XP.")
        if hero["xp"] >= hero["level"] * 15:
            hero["level"] += 1
            hero["max_hp"] += 5
            hero["hp"] = hero["max_hp"]
            hero["bonus"] += 1
            print(f"LEVEL UP! You are now level {hero['level']}.")


def main():
    print("=== POCKET DUNGEON ===")
    name = input("Name your adventurer: ").strip() or "Explorer"
    hero = {
        "name": name, "hp": 30, "max_hp": 30, "potions": 2,
        "gold": 0, "xp": 0, "level": 1, "bonus": 0,
    }
    rooms = 0

    print(f"\nWelcome, {name}. Find the guardian's chamber!")
    while hero["hp"] > 0:
        print(
            f"\nHP {hero['hp']}/{hero['max_hp']} | "
            f"Level {hero['level']} | XP {hero['xp']} | "
            f"Gold {hero['gold']} | Potions {hero['potions']}"
        )
        print("1) Explore  2) Rest (3 gold)  3) Quit")
        choice = ask("> ", {"1", "2", "3"})

        if choice == "3":
            print("You leave the dungeon with your collected treasure.")
            break
        if choice == "2":
            if hero["gold"] >= 3:
                hero["gold"] -= 3
                hero["hp"] = min(hero["max_hp"], hero["hp"] + 10)
                print("You rest and recover up to 10 HP.")
            else:
                print("Resting costs 3 gold.")
            continue

        rooms += 1
        room_name, description, event = random.choice(ROOMS)
        print(f"\n--- {room_name} ---\n{description}")
        if event == "treasure":
            found = random.randint(3, 9)
            hero["gold"] += found
            print(f"You found {found} gold!")
        elif event == "herbs":
            hero["potions"] += 1
            print("You made one potion.")
        elif event == "training":
            hero["xp"] += 3
            print("You gained 3 XP from practice.")
        elif event == "battle":
            battle(hero)
        elif event == "rest":
            hero["hp"] = min(hero["max_hp"], hero["hp"] + 3)
            print("You recover 3 HP.")

        if rooms >= 8 and hero["hp"] > 0:
            print("\nA huge stone guardian blocks the next doorway!")
            print("The guardian is a final challenge. You can prepare first.")
            if ask("Challenge it? (y/n): ", {"y", "n"}) == "y":
                guardian_hp = 28
                while guardian_hp > 0 and hero["hp"] > 0:
                    print(f"\nYour HP: {hero['hp']} | Guardian HP: {guardian_hp}")
                    print("1) Strike  2) Defend  3) Potion")
                    move = ask("> ", {"1", "2", "3"})
                    defending = move == "2"
                    if move == "1":
                        hit = random.randint(5, 9) + hero["bonus"]
                        guardian_hp -= hit
                        print(f"You score {hit} points.")
                    elif move == "2":
                        print("You brace for the guardian's move.")
                    elif hero["potions"]:
                        hero["potions"] -= 1
                        healed = min(12, hero["max_hp"] - hero["hp"])
                        hero["hp"] += healed
                        print(f"You recover {healed} HP.")
                    else:
                        print("No potions left!")
                    if guardian_hp > 0:
                        hit = random.randint(3, 7)
                        if defending:
                            hit = max(1, hit // 2)
                        hero["hp"] -= hit
                        print(f"The guardian scores {hit} points.")
                if hero["hp"] > 0:
                    print("\nYOU WIN! The dungeon guardian gives you the Crystal Key!")
                    print(f"Final score: {hero['gold']} gold, {hero['xp']} XP.")
                    return
            else:
                print("You decide to explore a little longer.")

    if hero["hp"] <= 0:
        print("\nYour expedition is over. The dungeon remains a mystery.")


if __name__ == "__main__":
    main()
