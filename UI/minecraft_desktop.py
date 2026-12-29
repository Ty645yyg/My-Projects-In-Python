"""
Minecraft Desktop — beta
A small desktop-overlay toy. It stores its world in ~/Desktop/MinecraftDesktop/world.json.
It only edits that JSON file; it never scans, moves, or deletes other desktop files.
Requires Python 3 and Tkinter. Windows is the primary target.
"""

from __future__ import annotations

import json
import os
import tkinter as tk
from pathlib import Path
from tkinter import messagebox

APP_DIR = Path.home() / "Desktop" / "MinecraftDesktop"
WORLD_FILE = APP_DIR / "world.json"
BLOCK_SIZE = 34
BREAK_DISTANCE = 48
BREAK_DELAY_MS = 900

DEFAULT_WORLD = {
    "Steve": [[200, 160]],
    "GrassBlock": [[250, 160], [284, 160], [318, 160], [250, 194]],
    "DirtBlock": [[284, 194], [318, 194]],
    "StoneBlock": [[352, 194], [386, 194]],
}


def load_world() -> dict:
    APP_DIR.mkdir(parents=True, exist_ok=True)
    if not WORLD_FILE.exists():
        save_world(DEFAULT_WORLD)
    try:
        data = json.loads(WORLD_FILE.read_text(encoding="utf-8"))
        if not isinstance(data, dict) or not isinstance(data.get("Steve"), list):
            raise ValueError("world.json has an invalid structure")
        return data
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        messagebox.showwarning(
            "Minecraft Desktop",
            f"Could not load world.json: {exc}\nA fresh world will be created."
        )
        save_world(DEFAULT_WORLD)
        return json.loads(json.dumps(DEFAULT_WORLD))


def save_world(world: dict) -> None:
    APP_DIR.mkdir(parents=True, exist_ok=True)
    temp_file = WORLD_FILE.with_suffix(".json.tmp")
    temp_file.write_text(json.dumps(world, indent=4), encoding="utf-8")
    temp_file.replace(WORLD_FILE)


class MinecraftDesktop:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.world = load_world()
        self.screen_w = root.winfo_screenwidth()
        self.screen_h = root.winfo_screenheight()
        self.dragging = False
        self.break_job = None
        self.break_target = None
        self.break_started = None

        root.title("Minecraft Desktop Beta")
        root.overrideredirect(True)
        root.geometry(f"{self.screen_w}x{self.screen_h}+0+0")
        root.configure(bg="#ff00ff")
        root.attributes("-topmost", True)
        try:
            root.wm_attributes("-transparentcolor", "#ff00ff")
        except tk.TclError:
            root.overrideredirect(False)
            root.geometry(f"{self.screen_w}x{self.screen_h}+0+0")
            messagebox.showinfo(
                "Minecraft Desktop Beta",
                "Transparent desktop overlay is not supported by this window system. "
                "The game will run in a normal window."
            )

        self.canvas = tk.Canvas(
            root, bg="#ff00ff", highlightthickness=0,
            width=self.screen_w, height=self.screen_h
        )
        self.canvas.pack(fill="both", expand=True)
        self.canvas.bind("<ButtonPress-1>", self.on_press)
        self.canvas.bind("<B1-Motion>", self.on_drag)
        self.canvas.bind("<ButtonRelease-1>", self.on_release)
        root.bind("<Escape>", lambda _event: self.close())
        root.bind("<F5>", lambda _event: self.reload_world())

        self.status = self.canvas.create_text(
            12, 12, anchor="nw", fill="white",
            text="MINECRAFT DESKTOP BETA  |  Drag Steve  |  ESC: close  |  F5: reload",
            font=("Segoe UI", 10, "bold")
        )
        self.draw_world()

    def steve_pos(self):
        return tuple(self.world["Steve"][0])

    def block_positions(self):
        for kind, positions in self.world.items():
            if kind == "Steve" or not isinstance(positions, list):
                continue
            for pos in positions:
                if isinstance(pos, list) and len(pos) == 2:
                    yield kind, pos

    def draw_block(self, kind, x, y):
        s = BLOCK_SIZE
        colors = {
            "GrassBlock": ("#4caf35", "#80512d", "#3c8b2c"),
            "DirtBlock": ("#98602f", "#704321", "#b4773b"),
            "StoneBlock": ("#999999", "#666666", "#bcbcbc"),
        }
        top, side, edge = colors.get(kind, ("#aaaaaa", "#666666", "#dddddd"))
        self.canvas.create_rectangle(x, y, x+s, y+s, fill=side, outline="#222222", width=2)
        if kind == "GrassBlock":
            self.canvas.create_rectangle(x, y, x+s, y+9, fill=top, outline="")
        else:
            self.canvas.create_rectangle(x+3, y+3, x+s-3, y+s-3, fill=top, outline="")
        self.canvas.create_line(x+4, y+s-7, x+s-5, y+s-7, fill=edge, width=2)

    def draw_steve(self, x, y):
        # Simple pixel-art Steve; x/y mark the top-left corner.
        self.canvas.create_rectangle(x+8, y, x+27, y+18, fill="#bd8056", outline="#222222")
        self.canvas.create_rectangle(x+8, y+18, x+27, y+42, fill="#2875b9", outline="#222222")
        self.canvas.create_rectangle(x+3, y+19, x+8, y+39, fill="#bd8056", outline="#222222")
        self.canvas.create_rectangle(x+27, y+19, x+32, y+39, fill="#bd8056", outline="#222222")
        self.canvas.create_rectangle(x+9, y+42, x+17, y+57, fill="#343b78", outline="#222222")
        self.canvas.create_rectangle(x+18, y+42, x+26, y+57, fill="#343b78", outline="#222222")
        self.canvas.create_rectangle(x+12, y+7, x+14, y+9, fill="white", outline="")
        self.canvas.create_rectangle(x+21, y+7, x+23, y+9, fill="white", outline="")

    def draw_world(self):
        self.canvas.delete("world")
        # Draw all objects on the desktop overlay.
        for kind, pos in self.block_positions():
            self.draw_block(kind, int(pos[0]), int(pos[1]))
        sx, sy = self.steve_pos()
        self.draw_steve(sx, sy)
        # Bring the help text to the front.
        self.canvas.tag_raise(self.status)

    def hit_steve(self, x, y):
        sx, sy = self.steve_pos()
        return sx - 5 <= x <= sx + 40 and sy - 5 <= y <= sy + 62

    def on_press(self, event):
        if self.hit_steve(event.x, event.y):
            self.dragging = True
            self.drag_offset = (event.x - self.steve_pos()[0],
                                event.y - self.steve_pos()[1])
            self.cancel_break()

    def on_drag(self, event):
        if not self.dragging:
            return
        x = max(0, min(self.screen_w - 40, event.x - self.drag_offset[0]))
        y = max(25, min(self.screen_h - 65, event.y - self.drag_offset[1]))
        self.world["Steve"] = [[int(x), int(y)]]
        self.draw_world()

    def on_release(self, _event):
        if not self.dragging:
            return
        self.dragging = False
        self.check_nearby_block()

    def check_nearby_block(self):
        sx, sy = self.steve_pos()
        nearest = None
        nearest_distance = BREAK_DISTANCE
        for kind, pos in self.block_positions():
            bx, by = int(pos[0]), int(pos[1])
            distance = ((sx - bx) ** 2 + (sy - by) ** 2) ** 0.5
            if distance < nearest_distance:
                nearest = (kind, pos)
                nearest_distance = distance
        if nearest:
            self.break_target = nearest
            self.canvas.itemconfigure(
                self.status,
                text=f"Steve is breaking {nearest[0]}...  |  ESC: close"
            )
            self.break_job = self.root.after(BREAK_DELAY_MS, self.finish_break)
        else:
            self.canvas.itemconfigure(
                self.status,
                text="No block nearby. Drag Steve next to a block.  |  ESC: close"
            )
        save_world(self.world)

    def finish_break(self):
        if not self.break_target:
            return
        kind, pos = self.break_target
        # Only remove a matching coordinate from our own JSON world data.
        positions = self.world.get(kind, [])
        for index, candidate in enumerate(positions):
            if candidate == pos:
                del positions[index]
                break
        if not positions:
            self.world.pop(kind, None)
        self.break_target = None
        self.break_job = None
        save_world(self.world)
        self.draw_world()
        self.canvas.itemconfigure(self.status, text=f"Block broken!  |  ESC: close  |  F5: reload")

    def cancel_break(self):
        if self.break_job is not None:
            self.root.after_cancel(self.break_job)
        self.break_job = None
        self.break_target = None

    def reload_world(self):
        self.cancel_break()
        self.world = load_world()
        self.draw_world()

    def close(self):
        self.cancel_break()
        save_world(self.world)
        self.root.destroy()


def main():
    root = tk.Tk()
    MinecraftDesktop(root)
    root.mainloop()


if __name__ == "__main__":
    main()
