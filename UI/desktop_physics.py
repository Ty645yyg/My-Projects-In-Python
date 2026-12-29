"""A tiny, safe Tkinter physics playground. Everything stays inside its own window."""
import random
import tkinter as tk

WIDTH, HEIGHT = 760, 480
RADIUS = 18

class PhysicsPlayground:
    def __init__(self, root):
        self.root = root
        root.title("Desktop Physics Playground")
        root.geometry(f"{WIDTH}x{HEIGHT}")
        self.canvas = tk.Canvas(root, bg="#202633", highlightthickness=0)
        self.canvas.pack(fill="both", expand=True)
        self.items = []
        self.dragging = None
        self.last = None
        bar = tk.Frame(root)
        bar.place(x=8, y=8)
        tk.Button(bar, text="Add block", command=lambda: self.spawn("block")).pack(side="left")
        tk.Button(bar, text="Add ball", command=lambda: self.spawn("ball")).pack(side="left")
        tk.Button(bar, text="Clear", command=self.clear).pack(side="left")
        self.canvas.bind("<Button-1>", self.press)
        self.canvas.bind("<B1-Motion>", self.move)
        self.canvas.bind("<ButtonRelease-1>", self.release)
        for _ in range(8):
            self.spawn(random.choice(["block", "ball"]))
        self.tick()

    def spawn(self, kind):
        x, y = random.randint(60, WIDTH-60), random.randint(90, HEIGHT-60)
        color = random.choice(["#55c7a5", "#f0b44d", "#73a9ed", "#d783d7"])
        if kind == "ball":
            obj = self.canvas.create_oval(x- RADIUS, y-RADIUS, x+RADIUS, y+RADIUS, fill=color, outline="")
        else:
            obj = self.canvas.create_rectangle(x-18, y-18, x+18, y+18, fill=color, outline="")
        self.items.append({"id": obj, "vx": random.uniform(-3, 3), "vy": random.uniform(-1, 1)})

    def clear(self):
        for item in self.items:
            self.canvas.delete(item["id"])
        self.items.clear()

    def press(self, event):
        found = self.canvas.find_closest(event.x, event.y)
        if found and found[0] in [i["id"] for i in self.items]:
            self.dragging = found[0]
            self.last = (event.x, event.y)

    def move(self, event):
        if self.dragging is not None:
            dx, dy = event.x-self.last[0], event.y-self.last[1]
            self.canvas.move(self.dragging, dx, dy)
            self.last = (event.x, event.y)

    def release(self, event):
        if self.dragging is not None:
            for item in self.items:
                if item["id"] == self.dragging:
                    item["vx"] = max(-12, min(12, (event.x-self.last[0])*1.8))
                    item["vy"] = max(-12, min(12, (event.y-self.last[1])*1.8))
                    break
        self.dragging = None

    def tick(self):
        w, h = self.canvas.winfo_width(), self.canvas.winfo_height()
        for item in self.items:
            if item["id"] == self.dragging:
                continue
            item["vy"] += 0.22
            self.canvas.move(item["id"], item["vx"], item["vy"])
            x1, y1, x2, y2 = self.canvas.coords(item["id"])
            if x1 < 0 or x2 > w:
                item["vx"] *= -0.82
                self.canvas.move(item["id"], max(0, -x1) if x1 < 0 else min(0, w-x2), 0)
            if y1 < 0 or y2 > h:
                item["vy"] *= -0.78
                if y2 > h:
                    item["vy"] *= 0.75
                    self.canvas.move(item["id"], 0, h-y2)
        self.root.after(16, self.tick)

if __name__ == "__main__":
    app = tk.Tk()
    PhysicsPlayground(app)
    app.mainloop()
