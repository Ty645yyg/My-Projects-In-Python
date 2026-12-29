"""A tiny graphical counter built with Tkinter."""

import tkinter as tk


def main():
    root = tk.Tk()
    root.title("Counter")
    root.geometry("320x220")
    root.resizable(False, False)

    count = tk.IntVar(value=0)

    title = tk.Label(root, text="Counter", font=("Arial", 20, "bold"))
    title.pack(pady=(20, 8))

    value_label = tk.Label(root, textvariable=count, font=("Arial", 32))
    value_label.pack(pady=8)

    buttons = tk.Frame(root)
    buttons.pack(pady=12)

    tk.Button(
        buttons,
        text="-",
        width=5,
        command=lambda: count.set(count.get() - 1),
    ).pack(side=tk.LEFT, padx=5)

    tk.Button(
        buttons,
        text="Reset",
        command=lambda: count.set(0),
    ).pack(side=tk.LEFT, padx=5)

    tk.Button(
        buttons,
        text="+",
        width=5,
        command=lambda: count.set(count.get() + 1),
    ).pack(side=tk.LEFT, padx=5)

    root.mainloop()


if __name__ == "__main__":
    main()
