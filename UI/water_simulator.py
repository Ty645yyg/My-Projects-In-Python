"""Water Simulator — a small interactive cellular-automata sandbox.

Controls:
  Left mouse button : pour water
  Right mouse button: erase water
  Space              : pause / resume
  C                  : clear the simulation
  + / -              : change brush size
"""

import random
import tkinter as tk

CELL = 6
COLS = 100
ROWS = 70
WIDTH = COLS * CELL
HEIGHT = ROWS * CELL
TICK_MS = 30


class WaterSimulator:
    def __init__(self, root):
        self.root = root
        self.root.title("Water Simulator")
        self.root.resizable(False, False)

        self.grid = [[False for _ in range(COLS)] for _ in range(ROWS)]
        self.rectangles = []
        self.brush_size = 3
        self.paused = False

        self.canvas = tk.Canvas(
            root, width=WIDTH, height=HEIGHT,
            bg="#172333", highlightthickness=0
        )
        self.canvas.pack()
        self.status = tk.Label(
            root, text="", anchor="w", padx=8, pady=5
        )
        self.status.pack(fill="x")

        self.canvas.bind("<B1-Motion>", self.pour)
        self.canvas.bind("<Button-1>", self.pour)
        self.canvas.bind("<B3-Motion>", self.erase)
        self.canvas.bind("<Button-3>", self.erase)
        self.root.bind("<space>", self.toggle_pause)
        self.root.bind("c", self.clear)
        self.root.bind("C", self.clear)
        self.root.bind("+", self.increase_brush)
        self.root.bind("-", self.decrease_brush)

        self.update_loop()

    def cell_from_event(self, event):
        return event.x // CELL, event.y // CELL

    def pour(self, event):
        cx, cy = self.cell_from_event(event)
        radius = self.brush_size
        for y in range(max(0, cy - radius), min(ROWS, cy + radius + 1)):
            for x in range(max(0, cx - radius), min(COLS, cx + radius + 1)):
                if (x - cx) ** 2 + (y - cy) ** 2 <= radius ** 2:
                    self.grid[y][x] = True
        self.draw()

    def erase(self, event):
        cx, cy = self.cell_from_event(event)
        radius = self.brush_size + 1
        for y in range(max(0, cy - radius), min(ROWS, cy + radius + 1)):
            for x in range(max(0, cx - radius), min(COLS, cx + radius + 1)):
                if (x - cx) ** 2 + (y - cy) ** 2 <= radius ** 2:
                    self.grid[y][x] = False
        self.draw()

    def toggle_pause(self, _event=None):
        self.paused = not self.paused
        self.update_status()

    def clear(self, _event=None):
        self.grid = [[False for _ in range(COLS)] for _ in range(ROWS)]
        self.draw()

    def increase_brush(self, _event=None):
        self.brush_size = min(12, self.brush_size + 1)
        self.update_status()

    def decrease_brush(self, _event=None):
        self.brush_size = max(1, self.brush_size - 1)
        self.update_status()

    def step(self):
        # Bottom-up processing lets water fall naturally during each tick.
        for y in range(ROWS - 2, -1, -1):
            left_to_right = random.choice((True, False))
            xs = range(COLS) if left_to_right else range(COLS - 1, -1, -1)

            for x in xs:
                if not self.grid[y][x]:
                    continue

                if not self.grid[y + 1][x]:
                    self.grid[y][x] = False
                    self.grid[y + 1][x] = True
                    continue

                directions = (-1, 1)
                if random.choice((True, False)):
                    directions = directions[::-1]

                moved = False
                for dx in directions:
                    nx = x + dx
                    if 0 <= nx < COLS and not self.grid[y + 1][nx]:
                        self.grid[y][x] = False
                        self.grid[y + 1][nx] = True
                        moved = True
                        break

                if moved:
                    continue

                # If downward movement is blocked, spread sideways.
                for dx in directions:
                    nx = x + dx
                    if 0 <= nx < COLS and not self.grid[y][nx]:
                        self.grid[y][x] = False
                        self.grid[y][nx] = True
                        break

    def draw(self):
        positions = [
            (x, y)
            for y, row in enumerate(self.grid)
            for x, filled in enumerate(row) if filled
        ]

        while len(self.rectangles) < len(positions):
            item = self.canvas.create_rectangle(
                0, 0, CELL, CELL, fill="#36a9e8", outline=""
            )
            self.rectangles.append(item)

        while len(self.rectangles) > len(positions):
            self.canvas.delete(self.rectangles.pop())

        for item, (x, y) in zip(self.rectangles, positions):
            x1, y1 = x * CELL, y * CELL
            self.canvas.coords(item, x1, y1, x1 + CELL, y1 + CELL)

        self.update_status(len(positions))

    def update_status(self, water_count=None):
        if water_count is None:
            water_count = sum(sum(row) for row in self.grid)
        state = "PAUSED" if self.paused else "RUNNING"
        self.status.config(
            text=f"{state} | Water cells: {water_count} | "
                 f"Brush: {self.brush_size} | "
                 "Space: pause  C: clear  +/-: brush size"
        )

    def update_loop(self):
        if not self.paused:
            self.step()
            self.draw()
        else:
            self.update_status()
        self.root.after(TICK_MS, self.update_loop)


if __name__ == "__main__":
    app = tk.Tk()
    WaterSimulator(app)
    app.mainloop()
