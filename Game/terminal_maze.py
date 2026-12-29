"""A tiny randomly generated maze game for the terminal.

Move with W/A/S/D and reach E. Press Q to quit.
"""

import random

WIDTH = 21
HEIGHT = 11


def generate_maze() -> list[list[str]]:
    grid = [["#" for _ in range(WIDTH)] for _ in range(HEIGHT)]
    start = (1, 1)
    grid[start[1]][start[0]] = " "

    stack = [start]
    while stack:
        x, y = stack[-1]
        directions = [(0, -2), (0, 2), (-2, 0), (2, 0)]
        random.shuffle(directions)

        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            if 1 <= nx < WIDTH - 1 and 1 <= ny < HEIGHT - 1:
                if grid[ny][nx] == "#":
                    grid[y + dy // 2][x + dx // 2] = " "
                    grid[ny][nx] = " "
                    stack.append((nx, ny))
                    break
        else:
            stack.pop()

    grid[HEIGHT - 2][WIDTH - 2] = "E"
    return grid


def draw(grid: list[list[str]], player: tuple[int, int]) -> None:
    px, py = player
    for y, row in enumerate(grid):
        line = "".join("P" if (x, y) == (px, py) else cell
                       for x, cell in enumerate(row))
        print(line)


def main() -> None:
    maze = generate_maze()
    player = (1, 1)
    print("=== Terminal Maze ===")
    print("Reach E. Move with W/A/S/D; Q quits.")

    while True:
        print()
        draw(maze, player)
        move = input("Move: ").strip().lower()[:1]

        if move == "q":
            print("Maze abandoned. Goodbye!")
            return

        offsets = {"w": (0, -1), "s": (0, 1), "a": (-1, 0), "d": (1, 0)}
        if move not in offsets:
            print("Use W, A, S, D, or Q.")
            continue

        dx, dy = offsets[move]
        nx, ny = player[0] + dx, player[1] + dy
        if maze[ny][nx] == "#":
            print("A wall blocks the way.")
            continue

        if maze[ny][nx] == "E":
            print("You escaped the maze! Congratulations!")
            return

        player = (nx, ny)


if __name__ == "__main__":
    main()
