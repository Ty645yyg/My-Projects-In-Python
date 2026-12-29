"""A harmless fake 'hacking' terminal animation.

It performs no scans, network requests, file access, or system changes.
Press Esc or close the window to stop the animation.
"""

import random
import tkinter as tk

MESSAGES = [
    "Initializing totally-not-real cyber engine...",
    "Connecting to the imaginary mainframe...",
    "Decrypting the pizza menu...",
    "Bypassing the firewall of awkwardness...",
    "Downloading 42 gigabytes of memes...",
    "Access granted: FRIENDSHIP LEVEL 9000",
    "Just kidding. This is a visual prank.",
]


def main():
    root = tk.Tk()
    root.title("Totally Real Hacker Console (NOT REAL)")
    root.geometry("650x390")
    root.configure(bg="#080d08")
    root.bind("<Escape>", lambda _event: root.destroy())

    output = tk.Text(
        root, bg="#080d08", fg="#66ff88", insertbackground="#66ff88",
        font=("Courier New", 11), relief=tk.FLAT, wrap=tk.WORD
    )
    output.pack(fill=tk.BOTH, expand=True, padx=12, pady=12)
    output.insert(tk.END, "SIMULATION MODE — no hacking is happening.\n\n")

    index = 0

    def add_line():
        nonlocal index
        if not root.winfo_exists():
            return
        message = MESSAGES[index % len(MESSAGES)]
        output.insert(tk.END, f"[SIM] {message}\n")
        output.see(tk.END)
        index += 1
        root.after(random.randint(450, 950), add_line)

    tk.Label(
        root, text="PRESS ESC TO CLOSE • JUST A JOKE",
        bg="#080d08", fg="#b5c9b8", font=("Arial", 9)
    ).pack(pady=(0, 8))

    root.after(500, add_line)
    root.mainloop()


if __name__ == "__main__":
    main()
