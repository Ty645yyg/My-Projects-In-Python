"""A friendly, user-triggered surprise message window."""

import random
import tkinter as tk

MESSAGES = [
    "Breaking news: you are officially awesome.",
    "A wild potato has appeared. It believes in you.",
    "System alert: insufficient snacks detected.",
    "Achievement unlocked: opened a Python program.",
    "Your computer says: take a tiny stretch break!",
]


def main():
    root = tk.Tk()
    root.title("Important Totally Serious Notice")
    root.geometry("420x220")
    root.resizable(False, False)

    title = tk.Label(root, text="IMPORTANT SYSTEM MESSAGE",
                     font=("Arial", 14, "bold"))
    title.pack(pady=(22, 12))

    message = tk.StringVar(value="Click the button for a surprise.")
    tk.Label(root, textvariable=message, wraplength=360,
             font=("Arial", 12)).pack(pady=12)

    def surprise():
        message.set(random.choice(MESSAGES))

    tk.Button(root, text="Reveal surprise", command=surprise).pack(pady=12)
    tk.Button(root, text="Close", command=root.destroy).pack()
    root.mainloop()


if __name__ == "__main__":
    main()
