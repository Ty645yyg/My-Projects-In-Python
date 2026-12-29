"""A simplified animated model of the Solar System.

The sizes and distances are illustrative, not to scale.
This is an educational visualization, not a precise simulation.
"""

import math
import tkinter as tk

WIDTH, HEIGHT = 820, 620
CENTER = (WIDTH // 2, HEIGHT // 2 + 10)

PLANETS = [
    ("Mercury", 48, 5, "#aaa9a5", 0.047),
    ("Venus", 78, 8, "#e3b879", 0.035),
    ("Earth", 112, 9, "#4b91e8", 0.029),
    ("Mars", 148, 7, "#d66b4e", 0.024),
    ("Jupiter", 205, 17, "#d5a477", 0.013),
    ("Saturn", 263, 15, "#d9c28d", 0.010),
    ("Uranus", 315, 11, "#83d5d8", 0.007),
    ("Neptune", 360, 11, "#416bd1", 0.005),
]


def main():
    root = tk.Tk()
    root.title("Our Solar System")
    root.geometry(f"{WIDTH}x{HEIGHT}")
    canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT,
                       bg="#070b20", highlightthickness=0)
    canvas.pack(fill=tk.BOTH, expand=True)

    cx, cy = CENTER
    canvas.create_text(cx, 24, text="OUR SOLAR SYSTEM",
                       fill="white", font=("Arial", 18, "bold"))
    canvas.create_oval(cx - 22, cy - 22, cx + 22, cy + 22,
                       fill="#ffcc33", outline="#fff0a0", width=2)
    canvas.create_text(cx, cy + 34, text="Sun", fill="#ffe6a3",
                       font=("Arial", 9))

    for name, orbit, _size, _color, _speed in PLANETS:
        canvas.create_oval(cx - orbit, cy - orbit, cx + orbit, cy + orbit,
                           outline="#283451")

    planet_items = []
    for name, orbit, size, color, speed in PLANETS:
        body = canvas.create_oval(0, 0, size * 2, size * 2,
                                  fill=color, outline="")
        label = canvas.create_text(0, 0, text=name, fill="#dce5ff",
                                   font=("Arial", 8))
        planet_items.append((body, label, orbit, size, speed,
                             random_phase(name)))

    tick = 0

    def animate():
        nonlocal tick
        tick += 1
        for body, label, orbit, size, speed, phase in planet_items:
            angle = phase + tick * speed
            x = cx + math.cos(angle) * orbit
            y = cy + math.sin(angle) * orbit
            canvas.coords(body, x - size, y - size, x + size, y + size)
            canvas.coords(label, x, y + size + 12)
        root.after(30, animate)

    info = "Planet sizes and orbital distances are simplified for visibility."
    canvas.create_text(cx, HEIGHT - 20, text=info, fill="#9eabc9",
                       font=("Arial", 9))
    animate()
    root.mainloop()


def random_phase(name):
    """Return a stable starting angle for each planet."""
    return (sum(ord(char) for char in name) % 360) * math.pi / 180


if __name__ == "__main__":
    main()
