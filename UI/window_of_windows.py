"""A playful desktop made from separate Tkinter windows.

The background, each menu button, and each destination panel are independent
native windows. Close the background window to close the whole mini-desktop.
"""
import tkinter as tk


class WindowDesktop:
    def __init__(self, root):
        self.root = root
        self.root.title("Window Desktop — BG")
        self.root.geometry("620x390+180+140")
        self.root.configure(bg="#172033")
        self.root.protocol("WM_DELETE_WINDOW", self.close_all)
        self.windows = [root]
        self.panels = {}

        tk.Label(
            root, text="WINDOW DESKTOP", bg="#172033", fg="#f3f6ff",
            font=("Arial", 22, "bold")
        ).pack(pady=(75, 8))
        tk.Label(
            root, text="Every menu button lives in its own window.",
            bg="#172033", fg="#aebbd2", font=("Arial", 11)
        ).pack()

        self.make_button_window("START GAME", 245, 210, self.start_game, "#3c9b72")
        self.make_button_window("SETTINGS", 245, 265, self.settings, "#4c78b8")
        self.make_button_window("EXIT", 245, 320, self.close_all, "#b64e58")

        hint = tk.Label(root, text="Move the little windows around • Esc closes everything",
                        bg="#172033", fg="#8795ad", font=("Arial", 9))
        hint.pack(side="bottom", pady=12)
        root.bind("<Escape>", lambda _event: self.close_all())

    def make_button_window(self, title, x, y, command, color):
        win = tk.Toplevel(self.root)
        win.title(title.lower().replace(" ", "_"))
        win.geometry(f"160x48+{x}+{y}")
        win.resizable(False, False)
        win.configure(bg=color)
        win.protocol("WM_DELETE_WINDOW", win.withdraw)
        self.windows.append(win)
        button = tk.Button(
            win, text=title, command=command, bg=color, fg="white",
            activebackground=color, activeforeground="white",
            relief="flat", font=("Arial", 10, "bold"), cursor="hand2"
        )
        button.pack(fill="both", expand=True, padx=3, pady=3)
        return win

    def show_panel(self, key, title, message, size="360x210"):
        existing = self.panels.get(key)
        if existing is not None and existing.winfo_exists():
            existing.deiconify()
            existing.lift()
            return

        win = tk.Toplevel(self.root)
        win.title(title)
        win.geometry(size)
        win.configure(bg="#202b40")
        self.panels[key] = win
        self.windows.append(win)
        tk.Label(win, text=title, bg="#202b40", fg="white",
                 font=("Arial", 17, "bold")).pack(pady=(28, 12))
        tk.Label(win, text=message, bg="#202b40", fg="#c5d0e3",
                 wraplength=310, justify="center").pack(padx=18, pady=8)
        tk.Button(win, text="Close this window", command=win.destroy).pack(pady=16)

    def start_game(self):
        self.show_panel(
            "game", "GAME WINDOW",
            "The game window is ready! This is a placeholder for your future game."
        )

    def settings(self):
        self.show_panel(
            "settings", "SETTINGS WINDOW",
            "Settings panel placeholder. You can add sound, theme and display options here."
        )

    def close_all(self):
        # Destroy every independent window, including panels and menu buttons.
        for win in list(self.windows):
            try:
                if win.winfo_exists():
                    win.destroy()
            except tk.TclError:
                pass


if __name__ == "__main__":
    root = tk.Tk()
    WindowDesktop(root)
    root.mainloop()
