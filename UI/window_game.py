"""Window Game: a tiny game built entirely from separate Tkinter windows.

The game field, HUD, WASD script monitor, instructions, and each control button
are independent native windows. No embedded menu panel is used.
"""
import random
import tkinter as tk


class WindowGame:
    WIDTH = 620
    HEIGHT = 410
    SPEED = 5

    def __init__(self, root):
        self.root = root
        self.root.withdraw()  # The hidden root only owns the independent windows.
        self.windows = []
        self.keys = set()
        self.running = False
        self.score = 0
        self.player_x = 90
        self.player_y = 90
        self.coins = []
        self.walls = [(180, 80, 210, 290), (330, 150, 360, 370), (440, 45, 470, 220)]
        self.make_game_window()
        self.make_hud_window()
        self.make_script_window()
        self.make_help_window()
        self.make_button_window("button_startgame", "START / RESUME", 40, 60, self.start_game, "#27865e")
        self.make_button_window("button_pause", "PAUSE", 40, 118, self.pause_game, "#b17a2d")
        self.make_button_window("button_reset", "RESET", 40, 176, self.reset_game, "#456da8")
        self.make_button_window("button_exit", "EXIT", 40, 234, self.close_all, "#a84450")
        self.spawn_coins()
        self.update_loop()

    def register(self, win):
        self.windows.append(win)
        win.protocol("WM_DELETE_WINDOW", self.close_all if win is self.game else win.withdraw)
        return win

    def make_game_window(self):
        self.game = self.register(tk.Toplevel(self.root))
        self.game.title("BG — GAME FIELD")
        self.game.geometry(f"{self.WIDTH}x{self.HEIGHT}+260+100")
        self.game.configure(bg="#172033")
        self.canvas = tk.Canvas(self.game, width=self.WIDTH, height=self.HEIGHT,
                                bg="#172033", highlightthickness=0)
        self.canvas.pack(fill="both", expand=True)
        self.game.bind("<FocusIn>", lambda _e: self.canvas.focus_set())
        self.canvas.bind("<Button-1>", lambda _e: self.canvas.focus_set())
        self.draw_scene()

    def make_hud_window(self):
        self.hud = self.register(tk.Toplevel(self.root))
        self.hud.title("window_hud")
        self.hud.geometry("220x145+900+105")
        self.hud.configure(bg="#202b40")
        self.hud_score = tk.Label(self.hud, text="COINS: 0", bg="#202b40", fg="#ffe08a",
                                  font=("Consolas", 17, "bold"))
        self.hud_score.pack(pady=(22, 8))
        self.hud_state = tk.Label(self.hud, text="STATUS: STOPPED", bg="#202b40", fg="#c5d0e3",
                                  font=("Consolas", 10))
        self.hud_state.pack(pady=4)
        self.hud_pos = tk.Label(self.hud, text="PLAYER: 90, 90", bg="#202b40", fg="#c5d0e3",
                                font=("Consolas", 9))
        self.hud_pos.pack(pady=4)

    def make_script_window(self):
        self.script = self.register(tk.Toplevel(self.root))
        self.script.title("SCRIPTWINDOW — WASD CONTROLS")
        self.script.geometry("330x265+900+270")
        self.script.configure(bg="#111820")
        tk.Label(self.script, text="SCRIPT MONITOR", bg="#111820", fg="#80e6b2",
                 font=("Consolas", 13, "bold")).pack(pady=(12, 6))
        code = (
            'while game_running:\n'
            '    if "w" in keys: player.y -= speed\n'
            '    if "s" in keys: player.y += speed\n'
            '    if "a" in keys: player.x -= speed\n'
            '    if "d" in keys: player.x += speed\n'
            '    collect_coins()\n'
        )
        tk.Label(self.script, text=code, justify="left", anchor="w",
                 bg="#111820", fg="#d2d9e5", font=("Consolas", 9)).pack(padx=14, anchor="w")
        tk.Label(self.script, text="KEY STATE", bg="#111820", fg="#80e6b2",
                 font=("Consolas", 10, "bold")).pack(pady=(10, 3))
        self.key_display = tk.Label(self.script, text="W: -   A: -   S: -   D: -",
                                    bg="#111820", fg="#ffcf70", font=("Consolas", 10))
        self.key_display.pack()
        tk.Label(self.script, text="Click this window to take control. Move it anywhere.",
                 bg="#111820", fg="#8b9bb2", font=("Consolas", 8)).pack(pady=(8, 0))
        # Keyboard input is intentionally captured ONLY while SCRIPTWINDOW has focus.
        self.script.bind("<KeyPress>", self.key_down)
        self.script.bind("<KeyRelease>", self.key_up)
        self.script.bind("<FocusOut>", self.clear_keys)
        for widget in self.script.winfo_children():
            widget.bind("<Button-1>", lambda _event: self.script.focus_force())

    def make_help_window(self):
        self.help = self.register(tk.Toplevel(self.root))
        self.help.title("window_help")
        self.help.geometry("220x150+900+555")
        self.help.configure(bg="#202b40")
        tk.Label(self.help, text="HOW TO PLAY", bg="#202b40", fg="white",
                 font=("Arial", 12, "bold")).pack(pady=(15, 8))
        tk.Label(self.help, text="W A S D — move\nCollect the yellow coins.\nAvoid the blue walls.",
                 bg="#202b40", fg="#c5d0e3", justify="left").pack()

    def make_button_window(self, title, text, x, y, command, color):
        win = self.register(tk.Toplevel(self.root))
        win.title(title)
        win.geometry(f"175x48+{x}+{y}")
        win.resizable(False, False)
        win.configure(bg=color)
        tk.Button(win, text=text, command=command, bg=color, fg="white",
                  activebackground=color, activeforeground="white", relief="flat",
                  font=("Arial", 9, "bold")).pack(fill="both", expand=True, padx=3, pady=3)

    def spawn_coins(self):
        self.coins = []
        for _ in range(7):
            while True:
                x, y = random.randint(35, self.WIDTH-35), random.randint(35, self.HEIGHT-35)
                if not any(x1-25 < x < x2+25 and y1-25 < y < y2+25
                           for x1, y1, x2, y2 in self.walls):
                    break
            self.coins.append((x, y))

    def draw_scene(self):
        self.canvas.delete("all")
        for x in range(20, self.WIDTH, 30):
            self.canvas.create_line(x, 0, x, self.HEIGHT, fill="#202c40")
        for y in range(20, self.HEIGHT, 30):
            self.canvas.create_line(0, y, self.WIDTH, y, fill="#202c40")
        for x1, y1, x2, y2 in self.walls:
            self.canvas.create_rectangle(x1, y1, x2, y2, fill="#416b9b", outline="#8bb9e8", width=2)
        for x, y in self.coins:
            self.canvas.create_oval(x-8, y-8, x+8, y+8, fill="#ffd34e", outline="#fff0a0", width=2)
        self.canvas.create_oval(self.player_x-12, self.player_y-12,
                                self.player_x+12, self.player_y+12,
                                fill="#55d6a3", outline="white", width=2)
        self.canvas.create_text(12, 12, anchor="nw", text="COLLECT THE COINS",
                                fill="#c5d0e3", font=("Consolas", 10, "bold"))

    def clear_keys(self, _event=None):
        self.keys.clear()
        self.update_key_display()

    def key_down(self, event):
        key = event.keysym.lower()
        if key in ("w", "a", "s", "d"):
            self.keys.add(key)
            self.update_key_display()

    def key_up(self, event):
        key = event.keysym.lower()
        self.keys.discard(key)
        self.update_key_display()

    def update_key_display(self):
        self.key_display.config(text="   ".join(f"{k.upper()}: {'DOWN' if k in self.keys else '-'}"
                                                  for k in "wasd"))

    def start_game(self):
        self.running = True
        self.hud_state.config(text="STATUS: RUNNING")

    def pause_game(self):
        self.running = False
        self.hud_state.config(text="STATUS: PAUSED")

    def reset_game(self):
        self.running = False
        self.score = 0
        self.player_x, self.player_y = 90, 90
        self.spawn_coins()
        self.hud_state.config(text="STATUS: STOPPED")
        self.draw_scene()
        self.update_hud()

    def update_hud(self):
        self.hud_score.config(text=f"COINS: {self.score}")
        self.hud_pos.config(text=f"PLAYER: {int(self.player_x)}, {int(self.player_y)}")

    def update_loop(self):
        if self.running:
            dx = (("d" in self.keys) - ("a" in self.keys)) * self.SPEED
            dy = (("s" in self.keys) - ("w" in self.keys)) * self.SPEED
            nx = max(14, min(self.WIDTH-14, self.player_x + dx))
            ny = max(14, min(self.HEIGHT-14, self.player_y + dy))
            # Keep the player outside the wall rectangles.
            blocked = any(x1-12 < nx < x2+12 and y1-12 < ny < y2+12
                          for x1, y1, x2, y2 in self.walls)
            if not blocked:
                self.player_x, self.player_y = nx, ny
            remaining = []
            for x, y in self.coins:
                if abs(self.player_x-x) < 17 and abs(self.player_y-y) < 17:
                    self.score += 1
                else:
                    remaining.append((x, y))
            self.coins = remaining
            if not self.coins:
                self.running = False
                self.hud_state.config(text="STATUS: YOU WIN!")
            self.draw_scene()
            self.update_hud()
        self.root.after(16, self.update_loop)

    def close_all(self):
        for win in list(self.windows):
            try:
                if win.winfo_exists():
                    win.destroy()
            except tk.TclError:
                pass
        try:
            self.root.destroy()
        except tk.TclError:
            pass


if __name__ == "__main__":
    root = tk.Tk()
    WindowGame(root)
    root.mainloop()
