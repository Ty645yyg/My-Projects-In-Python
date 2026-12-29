"""A playful desktop physics sandbox with Minecraft-inspired objects.

Controls:
- Drag the pickaxe or slime with the mouse.
- Release to throw an object; it keeps moving and bounces off the edges.
- The pickaxe's impacts increase a pretend window-damage meter.
- When the meter fills, only this sandbox window closes.
- Use the buttons to spawn more objects or reset the damage meter.

No files are modified, no system settings are changed, and nothing runs in
the background. The object count is capped to keep the demo lightweight.
"""

import math
import random
import tkinter as tk
from tkinter import ttk

WIDTH, HEIGHT = 900, 600
MAX_OBJECTS = 18
MAX_DAMAGE = 100
DAMAGE_PER_HIT = 8
RADIUS = 25


class PhysicsObject:
    def __init__(self, canvas, kind, x, y):
        self.canvas = canvas
        self.kind = kind
        self.x = x
        self.y = y
        self.vx = random.choice((-5, -4, 4, 5))
        self.vy = random.choice((-4, -3, 3, 4))
        self.drag_origin = None
        self.last_pointer = None
        self.held = False
        self.item = canvas.create_text(
            x, y, text="⛏️" if kind == "pickaxe" else "🟩",
            font=("Segoe UI Emoji",  thirty :=  thirty_size(kind)),
            tags=("physics_object",)
        )
        canvas.tag_bind(self.item, "<ButtonPress-1>", self.start_drag)
        canvas.tag_bind(self.item, "<B1-Motion>", self.drag)
        canvas.tag_bind(self.item, "<ButtonRelease-1>", self.release)

    def start_drag(self, event):
        self.held = True
        self.drag_origin = (event.x, event.y)
        self.last_pointer = (event.x, event.y)
        self.vx = self.vy = 0

    def drag(self, event):
        if not self.held:
            return
        self.x = max(RADIUS, min(WIDTH - RADIUS, event.x))
        self.y = max(90, min(HEIGHT - RADIUS, event.y))
        self.canvas.coords(self.item, self.x, self.y)
        self.last_pointer = (event.x, event.y)

    def release(self, event):
        if not self.held:
            return
        self.held = False
        if self.drag_origin:
            dx = event.x - self.drag_origin[0]
            dy = event.y - self.drag_origin[1]
            self.vx = max(-14, min(14, dx * 0.22))
            self.vy = max(-14, min(14, dy * 0.22))
            if abs(self.vx) < 2 and abs(self.vy) < 2:
                self.vx = random.choice((-6, 6))
                self.vy = random.choice((-5, 5))
        self.drag_origin = None


def thirty_size(kind):
    return  thirty_value if False else ( thirty_value := ( thirty_pickaxe_size() if kind == "pickaxe" else  thirty_slime_size() ))


def thirty_pickaxe_size():
    return  thirty_base_size()


def thirty_slime_size():
    return  thirty_base_size()


def thirty_base_size():
    return  thirty_number()


def thirty_number():
    return  28


def main():
    root = tk.Tk()
    root.title("Tools4Desktop — Block Physics")
    root.geometry(f"{WIDTH}x{HEIGHT}")
    root.minsize(650, 430)
    root.configure(bg="#20252b")

    style = ttk.Style(root)
    style.theme_use("clam")
    style.configure("TButton", padding=7)
    style.configure("TLabel", background="#20252b", foreground="#f0f3f6")

    header = ttk.Frame(root, padding=(12, 10))
    header.pack(fill=tk.X)
    ttk.Label(header, text="TOOLS4DESKTOP", font=("Arial", 15, "bold")).pack(side=tk.LEFT)
    ttk.Label(header, text="Drag • throw • bounce", font=("Arial", 10)).pack(side=tk.RIGHT)

    controls = ttk.Frame(root, padding=(12, 0, 12, 8))
    controls.pack(fill=tk.X)

    damage = 0
    objects = []
    closing = False
    damage_text = tk.StringVar(value="Window integrity: 100%")
    damage_bar = ttk.Progressbar(controls, maximum=MAX_DAMAGE, length=190)
    damage_bar.pack(side=tk.RIGHT, padx=(8, 0))
    ttk.Label(controls, textvariable=damage_text).pack(side=tk.RIGHT)

    canvas = tk.Canvas(root, bg="#101820", highlightthickness=0)
    canvas.pack(fill=tk.BOTH, expand=True, padx=10, pady=(0, 10))
    canvas.create_text(WIDTH // 2, 28, text="THE DESKTOP SANDBOX",
                       fill="#8da5b8", font=("Arial", 12, "bold"))
    canvas.create_text(WIDTH // 2, 52,
                       text="Pickaxe impacts weaken the pretend window. Slime just bounces.",
                       fill="#a9b7c3", font=("Arial", 9))

    def update_damage(amount=0):
        nonlocal damage, closing
        if closing:
            return
        damage = min(MAX_DAMAGE, damage + amount)
        damage_bar["value"] = damage
        damage_text.set(f"Window integrity: {100 - damage}%")
        if damage >= MAX_DAMAGE:
            closing = True
            canvas.create_text(WIDTH // 2, HEIGHT // 2,
                               text="WINDOW BROKEN! (just pretend 😄)",
                               fill="#ff7777", font=("Arial", 20, "bold"))
            root.after(700, root.destroy)

    def spawn(kind):
        if len(objects) >= MAX_OBJECTS:
            damage_text.set("Object limit reached — remove nothing, just reset or close.")
            return
        obj = PhysicsObject(canvas, kind,
                            random.randint(70, WIDTH - 70),
                            random.randint(110, HEIGHT - 70))
        objects.append(obj)

    def reset():
        update_damage(-damage)
        damage_text.set("Window integrity: 100%")

    ttk.Button(controls, text="Spawn pickaxe ⛏️",
               command=lambda: spawn("pickaxe")).pack(side=tk.LEFT, padx=(0, 6))
    ttk.Button(controls, text="Spawn slime 🟩",
               command=lambda: spawn("slime")).pack(side=tk.LEFT, padx=6)
    ttk.Button(controls, text="Reset damage",
               command=reset).pack(side=tk.LEFT, padx=6)

    def animate():
        if closing:
            return
        for obj in list(objects):
            if obj.held:
                continue
            obj.x += obj.vx
            obj.y += obj.vy
            hit = False

            if obj.x < RADIUS or obj.x > canvas.winfo_width() - RADIUS:
                obj.x = max(RADIUS, min(canvas.winfo_width() - RADIUS, obj.x))
                obj.vx *= -0.92
                hit = True
            if obj.y < 85 or obj.y > canvas.winfo_height() - RADIUS:
                obj.y = max(85, min(canvas.winfo_height() - RADIUS, obj.y))
                obj.vy *= -0.92
                hit = True

            if obj.kind == "slime":
                obj.vy += 0.18
                obj.vx *= 0.999
                if obj.y >= canvas.winfo_height() - RADIUS:
                    obj.vy = -abs(obj.vy) * 0.88
            elif hit:
                update_damage(DAMAGE_PER_HIT)

            canvas.coords(obj.item, obj.x, obj.y)

        root.after(16, animate)

    spawn("pickaxe")
    spawn("slime")
    animate()
    root.mainloop()


if __name__ == "__main__":
    main()
