"""Sine Water Simulator — cellular water with a travelling sine-wave current.

Controls:
  Left mouse button : pour water
  Right mouse button: erase water
  Left / Right      : change wave phase
  Up / Down         : change wave amplitude
  + / -             : change wave frequency
  Space             : pause / resume
  C                 : clear water
  R                 : reset wave settings
  [ / ]             : change brush size
"""

import math
import random
import tkinter as tk

CELL = 6
COLS = 120
ROWS = 76
WIDTH = COLS * CELL
HEIGHT = ROWS * CELL
TICK_MS = 30


class SineWaterSimulator:
    def __init__(self, root):
        self.root = root
        self.root.title("Sine Water Simulator")
        self.root.resizable(False, False)

        self.water = [[False] * COLS for _ in range(ROWS)]
        self.items = []
        self.brush = 3
        self.paused = False
        self.amplitude = 1.0
        self.frequency = 0.10
        self.phase = 0.0
        self.wave_speed = 0.045

        self.canvas = tk.Canvas(
            root, width=WIDTH, height=HEIGHT,
            bg="#101d2b", highlightthickness=0
        )
        self.canvas.pack()
        self.status = tk.Label(root, anchor="w", padx=8, pady=5)
        self.status.pack(fill="x")

        self.canvas.bind("<Button-1>", self.pour)
        self.canvas.bind("<B1-Motion>", self.pour)
        self.canvas.bind("<Button-3>", self.erase)
        self.canvas.bind("<B3-Motion>", self.erase)

        for key, callback in {
            "<Left>": lambda: self.adjust("phase", -0.2),
            "<Right>": lambda: self.adjust("phase", 0.2),
            "<Up>": lambda: self.adjust("amplitude", 0.1),
            "<Down>": lambda: self.adjust("amplitude", -0.1),
            "<plus>": lambda: self.adjust("frequency", 0.01),
            "<equal>": lambda: self.adjust("frequency", 0.01),
            "<minus>": lambda: self.adjust("frequency", -0.01),
            "[": lambda: self.change_brush(-1),
            "]": lambda: self.change_brush(1),
        }.items():
            self.root.bind(key, lambda _e, fn=callback: fn())

        self.root.bind("<space>", self.toggle_pause)
        self.root.bind("c", self.clear)
        self.root.bind("C", self.clear)
        self.root.bind("r", self.reset_wave)
        self.root.bind("R", self.reset_wave)

        self.draw()
        self.loop()

    def cell_at(self, event):
        return event.x // CELL, event.y // CELL

    def paint(self, event, value):
        cx, cy = self.cell_at(event)
        radius = self.brush
        for y in range(max(0, cy - radius), min(ROWS, cy + radius + 1)):
            for x in range(max(0, cx - radius), min(COLS, cx + radius + 1)):
                if (x - cx) ** 2 + (y - cy) ** 2 <= radius ** 2:
                    self.water[y][x] = value
        self.draw()

    def pour(self, event):
        self.paint(event, True)

    def erase(self, event):
        self.paint(event, False)

    def adjust(self, name, amount):
        if name == "amplitude":
            self.amplitude = max(0.0, min(3.0, self.amplitude + amount))
        elif name == "frequency":
            self.frequency = max(0.02, min(0.35, self.frequency + amount))
        else:
            self.phase += amount
        self.draw()

    def change_brush(self, amount):
        self.brush = max(1, min(12, self.brush + amount))
        self.update_status()

    def toggle_pause(self, _event=None):
        self.paused = not self.paused
        self.update_status()

    def clear(self, _event=None):
        self.water = [[False] * COLS for _ in range(ROWS)]
        self.draw()

    def reset_wave(self, _event=None):
        self.amplitude = 1.0
        self.frequency = 0.10
        self.phase = 0.0
        self.draw()

    def wave(self, x):
        return math.sin(self.frequency * x + self.phase)

    def step(self):
        # A travelling sine wave biases sideways water movement.
        self.phase += self.wave_speed

        for y in range(ROWS - 2, -1, -1):
            left_first = random.choice((True, False))
            xs = range(COLS) if left_first else range(COLS - 1, -1, -1)

            for x in xs:
                if not self.water[y][x]:
                    continue

                # Gravity has priority.
                if not self.water[y + 1][x]:
                    self.water[y][x] = False
                    self.water[y + 1][x] = True
                    continue

                # The local sine value steers the preferred direction.
                wave_push = self.amplitude * self.wave(x)
                preferred = 1 if wave_push >= 0 else -1
                directions = (preferred, -preferred)

                moved = False
                for dx in directions:
                    nx = x + dx
                    if 0 <= nx < COLS and not self.water[y + 1][nx]:
                        self.water[y][x] = False
                        self.water[y + 1][nx] = True
                        moved = True
                        break

                if moved:
                    continue

                # Surface flow: stronger wave amplitude makes sideways
                # spreading more likely, while the sine chooses direction.
                spread_chance = min(0.95, 0.35 + self.amplitude * 0.18)
                if random.random() < spread_chance:
                    for dx in directions:
                        nx = x + dx
                        if 0 <= nx < COLS and not self.water[y][nx]:
                            self.water[y][x] = False
                            self.water[y][nx] = True
                            break

    def draw(self):
        positions = [
            (x, y)
            for y, row in enumerate(self.water)
            for x, filled in enumerate(row) if filled
        ]

        while len(self.items) < len(positions):
            self.items.append(self.canvas.create_rectangle(
                0, 0, CELL, CELL, fill="#35aeea", outline=""
            ))
        while len(self.items) > len(positions):
            self.canvas.delete(self.items.pop())

        for item, (x, y) in zip(self.items, positions):
            x1, y1 = x * CELL, y * CELL
            self.canvas.coords(item, x1, y1, x1 + CELL, y1 + CELL)

        # Draw a subtle sine trace near the top of the water field.
        # It visualizes the travelling wave that drives the lateral flow.
        points = []
        mid_y = 22
        scale = 9 * self.amplitude
        for px in range(0, WIDTH + 1, 4):
            grid_x = px / CELL
            py = mid_y - scale * self.wave(grid_x)
            points.extend((px, py))
        self.canvas.delete("wave")
        if len(points) >= 4:
            self.canvas.create_line(
                *points, fill="#f5d76e", width=2, smooth=True, tags="wave"
            )

        self.update_status(len(positions))

    def update_status(self, count=None):
        if count is None:
            count = sum(sum(row) for row in self.water)
        state = "PAUSED" if self.paused else "RUNNING"
        self.status.config(
            text=(f"{state} | Water: {count} | Brush: {self.brush} | "
                  f"A={self.amplitude:.1f}  f={self.frequency:.2f}  "
                  "Arrows: wave  +/-: frequency  Space: pause  C: clear  R: reset")
        )

    def loop(self):
        if not self.paused:
            self.step()
            self.draw()
        else:
            self.update_status()
        self.root.after(TICK_MS, self.loop)


if __name__ == "__main__":
    root = tk.Tk()
    SineWaterSimulator(root)
    root.mainloop()
