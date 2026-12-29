"""An interactive particle fountain animation. Hold the mouse to move its emitter."""
import math
import random
import tkinter as tk

class Fountain:
    def __init__(self, root):
        root.title("Particle Fountain")
        root.geometry("760x500")
        self.canvas = tk.Canvas(root, bg="#101827", highlightthickness=0)
        self.canvas.pack(fill="both", expand=True)
        self.x, self.y = 380, 420
        self.particles = []
        self.running = True
        self.canvas.bind("<Motion>", self.aim)
        self.canvas.bind("<Button-1>", lambda e: self.burst(45))
        tk.Button(root, text="Burst!", command=lambda: self.burst(60)).place(x=10, y=10)
        tk.Button(root, text="Pause / resume", command=self.toggle).place(x=90, y=10)
        self.tick()

    def aim(self, e):
        self.x = e.x
        self.y = max(80, e.y)

    def toggle(self):
        self.running = not self.running

    def burst(self, count):
        for _ in range(count):
            angle = random.uniform(-math.pi*0.9, -math.pi*0.1)
            speed = random.uniform(2, 7)
            x, y = self.x, self.y
            r = random.randint(2, 5)
            color = random.choice(["#ffcf5a", "#ff7a7a", "#75d7ff", "#b58cff", "#78e0a0"])
            obj = self.canvas.create_oval(x-r, y-r, x+r, y+r, fill=color, outline="")
            self.particles.append([obj, x, y, math.cos(angle)*speed, math.sin(angle)*speed, r, 0])

    def tick(self):
        if self.running:
            if len(self.particles) < 180:
                self.burst(2)
            alive = []
            for p in self.particles:
                obj, x, y, vx, vy, r, age = p
                vy += 0.12
                x += vx
                y += vy
                age += 1
                self.canvas.coords(obj, x-r, y-r, x+r, y+r)
                if age < 100 and y < 520:
                    alive.append([obj, x, y, vx, vy, r, age])
                else:
                    self.canvas.delete(obj)
            self.particles = alive
        self.root.after(16, self.tick)

if __name__ == "__main__":
    root = tk.Tk()
    FountainApp = Fountain(root)
    root.mainloop()
