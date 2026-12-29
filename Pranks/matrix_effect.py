"""A lightweight Matrix-inspired falling character animation."""

import random
import tkinter as tk

WIDTH = 720
HEIGHT = 440
CHARS = "01アイウエオカキクケコ"


def main():
    root = tk.Tk()
    root.title("Digital Rain")
    canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg="#020702",
                       highlightthickness=0)
    canvas.pack()

    columns = list(range(0, WIDTH, 18))
    drops = [random.randint(-HEIGHT, 0) for _ in columns]
    items = [
        canvas.create_text(x, y, text=random.choice(CHARS),
                           fill="#38e66b", font=("Courier New", 13))
        for x, y in zip(columns, drops)
    ]

    running = True

    def close(_event=None):
        nonlocal running
        running = False
        root.destroy()

    root.bind("<Escape>", close)

    def animate():
        if not running:
            return
        for i, item in enumerate(items):
            drops[i] += random.randint(9, 19)
            if drops[i] > HEIGHT:
                drops[i] = random.randint(-120, -10)
            canvas.coords(item, columns[i], drops[i])
            canvas.itemconfigure(item, text=random.choice(CHARS))
        root.after(65, animate)

    animate()
    root.mainloop()


if __name__ == "__main__":
    main()
