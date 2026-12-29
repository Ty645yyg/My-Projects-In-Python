"""A harmless fake-virus prank that duplicates its own windows.

This is only a visual Tkinter joke:
- OK opens another prank window.
- Exit closes every window created by this program.
- The number of windows is capped to keep the computer responsive.
- It does not access files, use the network, persist, or start automatically.

Run it manually with: python harmless_window_virus.py
"""

import tkinter as tk
from tkinter import messagebox

MAX_WINDOWS = 12


class WindowPrank:
    def __init__(self, root):
        self.root = root
        self.windows = set()
        self.closed = False
        self.open_window()

    def open_window(self):
        if self.closed:
            return

        if len(self.windows) >= MAX_WINDOWS:
            messagebox.showinfo(
                "Maximum reached",
                "That's enough clones! Press Exit to close them all.",
                parent=self.root,
            )
            return

        window = tk.Toplevel(self.root)
        window.title("Definitely Not A Virus")
        window.geometry("340x165")
        window.resizable(False, False)
        window.protocol("WM_DELETE_WINDOW", self.close_all)
        self.windows.add(window)

        tk.Label(
            window,
            text="Oops! I duplicated myself.",
            font=("Arial", 13, "bold"),
            wraplength=300,
        ).pack(pady=(22, 8))

        tk.Label(
            window,
            text=f"Window copies: {len(self.windows)} / {MAX_WINDOWS}",
            font=("Arial", 10),
        ).pack(pady=4)

        buttons = tk.Frame(window)
        buttons.pack(pady=12)

        tk.Button(
            buttons,
            text="OK",
            width=10,
            command=self.open_window,
        ).pack(side=tk.LEFT, padx=6)

        tk.Button(
            buttons,
            text="Exit all",
            width=10,
            command=self.close_all,
        ).pack(side=tk.LEFT, padx=6)

        window.bind("<Escape>", lambda _event: self.close_all())

    def close_all(self):
        if self.closed:
            return

        self.closed = True
        for window in list(self.windows):
            try:
                window.destroy()
            except tk.TclError:
                pass
        self.windows.clear()
        self.root.destroy()


def main():
    root = tk.Tk()
    root.withdraw()
    root.title("Prank controller")
    WindowPrank(root)
    root.mainloop()


if __name__ == "__main__":
    main()
