"""A small planet information viewer using Tkinter."""

import tkinter as tk
from tkinter import ttk

PLANETS = {
    "Mercury": "The smallest planet and the closest to the Sun.",
    "Venus": "A rocky planet with a very dense, hot atmosphere.",
    "Earth": "Our home planet, with liquid water on its surface.",
    "Mars": "A cold, rocky world known as the Red Planet.",
    "Jupiter": "The largest planet in the Solar System; a gas giant.",
    "Saturn": "A gas giant famous for its extensive ring system.",
    "Uranus": "An ice giant that rotates on a strongly tilted axis.",
    "Neptune": "A distant, cold ice giant with powerful winds.",
}


def main():
    root = tk.Tk()
    root.title("Solar System Explorer")
    root.geometry("460x280")

    ttk.Label(root, text="Explore the planets",
              font=("Arial", 18, "bold")).pack(pady=(20, 12))

    selected = tk.StringVar(value="Earth")
    chooser = ttk.Combobox(root, textvariable=selected,
                           values=list(PLANETS), state="readonly")
    chooser.pack(padx=20, fill=tk.X)

    description = tk.StringVar(value=PLANETS["Earth"])
    ttk.Label(root, textvariable=description, wraplength=390,
              justify=tk.CENTER).pack(padx=24, pady=28)

    def show_planet(_event=None):
        description.set(PLANETS[selected.get()])

    chooser.bind("<<ComboboxSelected>>", show_planet)
    ttk.Button(root, text="Show facts", command=show_planet).pack()
    root.mainloop()


if __name__ == "__main__":
    main()
