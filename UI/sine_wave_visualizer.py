"""Sine Wave Visualizer — explore y = A * sin(f*x + phase).

Controls:
  Left / Right : change phase
  Up / Down    : change amplitude
  + / -        : change frequency
  Space        : pause / resume animation
  R            : reset values
"""

import math
import tkinter as tk


WIDTH = 760
HEIGHT = 440
CENTER_Y = HEIGHT // 2
PLOT_LEFT = 55
PLOT_RIGHT = WIDTH - 25
PLOT_TOP = 45
PLOT_BOTTOM = HEIGHT - 45


class SineWaveVisualizer:
    def __init__(self, root):
        self.root = root
        self.root.title("Sine Wave Visualizer")
        self.root.resizable(False, False)

        self.canvas = tk.Canvas(
            root, width=WIDTH, height=HEIGHT,
            bg="#101820", highlightthickness=0
        )
        self.canvas.pack()

        self.amplitude = 1.0
        self.frequency = 1.0
        self.phase = 0.0
        self.running = True

        self.root.bind("<Left>", lambda _e: self.change_phase(-0.2))
        self.root.bind("<Right>", lambda _e: self.change_phase(0.2))
        self.root.bind("<Up>", lambda _e: self.change_amplitude(0.1))
        self.root.bind("<Down>", lambda _e: self.change_amplitude(-0.1))
        self.root.bind("<plus>", lambda _e: self.change_frequency(0.1))
        self.root.bind("<equal>", lambda _e: self.change_frequency(0.1))
        self.root.bind("<minus>", lambda _e: self.change_frequency(-0.1))
        self.root.bind("<space>", self.toggle)
        self.root.bind("r", self.reset)
        self.root.bind("R", self.reset)

        self.draw()
        self.animate()

    def change_phase(self, amount):
        self.phase += amount
        self.draw()

    def change_amplitude(self, amount):
        self.amplitude = max(0.1, min(2.0, self.amplitude + amount))
        self.draw()

    def change_frequency(self, amount):
        self.frequency = max(0.1, min(4.0, self.frequency + amount))
        self.draw()

    def toggle(self, _event=None):
        self.running = not self.running
        self.draw()

    def reset(self, _event=None):
        self.amplitude = 1.0
        self.frequency = 1.0
        self.phase = 0.0
        self.running = True
        self.draw()

    def draw(self):
        self.canvas.delete("all")

        scale_y = 145
        scale_x = (PLOT_RIGHT - PLOT_LEFT) / (4 * math.pi)

        # Grid and axes.
        for i in range(9):
            x = PLOT_LEFT + i * (PLOT_RIGHT - PLOT_LEFT) / 8
            self.canvas.create_line(x, PLOT_TOP, x, PLOT_BOTTOM,
                                    fill="#263746", dash=(2, 4))
        for value in (-2, -1, 0, 1, 2):
            y = CENTER_Y - value * scale_y / 2
            self.canvas.create_line(PLOT_LEFT, y, PLOT_RIGHT, y,
                                    fill="#263746" if value else "#8193a5",
                                    dash=(3, 3) if value else ())
            self.canvas.create_text(
                PLOT_LEFT - 12, y, text=str(value),
                fill="#aab7c4", anchor="e", font=("Arial", 9)
            )

        self.canvas.create_text(
            WIDTH // 2, 18, text="y = A · sin(f · x + phase)",
            fill="white", font=("Arial", 15, "bold")
        )

        points = []
        for pixel_x in range(PLOT_LEFT, PLOT_RIGHT + 1, 2):
            x = (pixel_x - PLOT_LEFT) / scale_x
            y_value = self.amplitude * math.sin(
                self.frequency * x + self.phase
            )
            pixel_y = CENTER_Y - y_value * scale_y
            points.extend((pixel_x, pixel_y))

        if len(points) >= 4:
            self.canvas.create_line(
                *points, fill="#45c8ff", width=3, smooth=True
            )

        status = (
            f"A = {self.amplitude:.1f}    "
            f"f = {self.frequency:.1f}    "
            f"phase = {self.phase:.2f}    "
            f"{'RUNNING' if self.running else 'PAUSED'}"
        )
        self.canvas.create_text(
            WIDTH // 2, HEIGHT - 20, text=status,
            fill="#d8e2ec", font=("Arial", 11)
        )
        self.canvas.create_text(
            WIDTH // 2, HEIGHT - 2,
            text="Arrows: amplitude/phase    +/-: frequency    Space: pause    R: reset",
            fill="#91a0ae", font=("Arial", 8)
        )

    def animate(self):
        if self.running:
            self.phase += 0.035
            self.draw()
        self.root.after(30, self.animate)


if __name__ == "__main__":
    app = tk.Tk()
    SineWaveVisualizer(app)
    app.mainloop()
