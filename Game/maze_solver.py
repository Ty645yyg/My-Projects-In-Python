"""Terminal maze generator and solver.

Creates a random maze, finds a route with breadth-first search,
and prints the maze with the route marked by dots.
"""

from collections import deque
import random

WALL = "#"
OPEN = " "
START = "S"
EXIT = "E"
PATH = "."


def make_maze(width=31, height=15):
    if width < 5 or height < 5:
        raise ValueError("Maze dimensions must be at least 5.")
    if width % 2 == 0:
        width += 1
    if height % 2 == 0:
        height += 1

    grid = [[WALL for _ in range(width)] for _ in range(height)]
    start = (1, 1)
    grid[1][1] = OPEN
    stack = [start]

    while stack:
        x, y = stack[-1]
        neighbors = []
        for dx, dy in ((2, 0), (-2, 0), (0, 2), (0, -2)):
            nx, ny = x + dx, y + dy
            if 1 <= nx < width - 1 and 1 <= ny < height - 1:
                if grid[ny][nx] == WALL:
                    neighbors.append((nx, ny, dx, dy))

        if not neighbors:
            stack.pop()
            continue

        nx, ny, dx, dy = random.choice(neighbors)
        grid[y + dy // 2][x + dx // 2] = OPEN
        grid[ny][nx] = OPEN
        stack.append((nx, ny))

    grid[height - 2][width - 2] = OPEN
    return grid, start, (width - 2, height - 2)


def solve_maze(grid, start, goal):
    queue = deque([start])
    previous = {start: None}

    while queue:
        x, y = queue.popleft()
        if (x, y) == goal:
            break

        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nxt = (x + dx, y + dy)
            nx, ny = nxt
            if (0 <= ny < len(grid) and 0 <= nx < len(grid[0])
                    and grid[ny][nx] != WALL and nxt not in previous):
                previous[nxt] = (x, y)
                queue.append(nxt)

    if goal not in previous:
        return None

    path = []
    point = goal
    while point is not None:
        path.append(point)
        point = previous[point]
    return path[::-1]


def print_maze(grid, start, goal, path=None):
    display = [row[:] for row in grid]
    if path:
        for x, y in path:
            if (x, y) not in (start, goal):
                display[y][x] = PATH
    sx, sy = start
    gx, gy = goal
    display[sy][sx] = START
    display[gy][gx] = EXIT
    for row in display:
        print("".join(row))


def main():
    print("=== MAZE SOLVER ===")
    try:
        width = int(input("Maze width (default 31): ") or "31")
        height = int(input("Maze height (default 15): ") or "15")
        grid, start, goal = make_maze(width, height)
    except ValueError as error:
        print(f"Invalid dimensions: {error}")
        return

    print("\nGenerated maze (# = wall, S = start, E = exit):")
    print_maze(grid, start, goal)

    path = solve_maze(grid, start, goal)
    if path is None:
        print("\nNo route found.")
        return

    print(f"\nSolved! Route length: {len(path) - 1} steps.")
    print_maze(grid, start, goal, path)


if __name__ == "__main__":
    main()
