"""A simple gravity playground with draggable planets and a central star."""
import math
import random
import tkinter as tk

class GravityPlayground:
    def __init__(self, root):
        root.title("Gravity Playground")
        root.geometry("760x560")
        self.canvas = tk.Canvas(root, bg="#080d20", highlightthickness=0)
        self.canvas.pack(fill="both", expand=True)
        self.bodies = []
        self.drag = None
        self.last = (0, 0)
        self.spawn_star()
        for _ in range(7):
            self.spawn_planet()
        self.canvas.bind("<Button-1>", self.press)
        self.canvas.bind("<B1-Motion>", self.move)
        self.canvas.bind("<ButtonRelease-1>", self.release)
        tk.Button(root, text="Add planet", command=self.spawn_planet).place(x=10, y=10)
        tk.Button(root, text="Reset", command=self.reset).place(x=105, y=10)
        self.tick()

    def spawn_star(self):
        self.star = (380, 280)
        self.canvas.create_oval(360, 260, 400, 300, fill="#ffd34e", outline="#fff0a0", width=2)

    def spawn_planet(self):
        x, y = random.randint(100, 660), random.randint(100, 470)
        r = random.randint(7, 13)
        obj = self.canvas.create_oval(x-r, y-r, x+r, y+r, fill=random.choice(["#65a9e8", "#d78c67", "#a88be8", "#67c9a5"]), outline="")
        self.bodies.append({"id": obj, "x": float(x), "y": float(y), "vx": random.uniform(-1.5, 1.5), "vy": random.uniform(-1.5, 1.5), "r": r})

    def reset(self):
        for body in self.bodies:
            self.canvas.delete(body["id"])
        self.bodies.clear()
        for _ in range(7):
            self.spawn_planet()

    def press(self, e):
        for b in reversed(self.bodies):
            if math.hypot(e.x-b["x"], e.y-b["y"]) <= b["r"]+5:
                self.drag = b
                self.last = (e.x, e.y)
                break

    def move(self, e):
        if self.drag:
            self.drag["x"], self.drag["y"] = e.x, e.y
            self.drag["vx"] = self.drag["vy"] = 0
            self.last = (e.x, e.y)

    def release(self, e):
        self.drag = None

    def tick(self):
        w, h = self.canvas.winfo_width(), self.canvas.winfo_height()
        sx, sy = self.star
        for b in self.bodies:
            if b is self.drag:
                continue
            dx, dy = sx-b["x"], sy-b["y"]
            d2 = max(500, dx*dx+dy*dy)
            force = 170 / d2
            b["vx"] += dx * force
            b["vy"] += dy * force
            b["x"] += b["vx"]
            b["y"] += b["vy"]
            if b["x"] < b["r"] or b["x"] > w-b["r"]:
                b["vx"] *= -0.9
            if b["y"] < b["r"] or b["y"] > h-b["r"]:
                b["vy"] *= -0.9
            b["x"] = min(w-b["r"], max(b["r"], b["x"]))
            b["y"] = min(h-b["r"], max(b["r"], b["y"]))
            self.canvas.coords(b["id"], b["x"]-b["r"], b["y"]-b["r"], b["x"]+b["r"], b["y"]+b["r"])
        self.root.after(16, self.tick)

if __name__ == "__main__":
    root = tk.Tk()
    GravityPlayground(root)
    root.mainloop()
