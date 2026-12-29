"""A simple to-do list GUI using Tkinter."""

import tkinter as tk
from tkinter import messagebox


def main():
    root = tk.Tk()
    root.title("My To-Do List")
    root.geometry("420x420")

    entry = tk.Entry(root, font=("Arial", 12))
    entry.pack(fill=tk.X, padx=12, pady=(14, 8))

    tasks = tk.Listbox(root, font=("Arial", 12), height=13)
    tasks.pack(fill=tk.BOTH, expand=True, padx=12, pady=8)

    def add_task():
        text = entry.get().strip()
        if not text:
            messagebox.showinfo("Empty task", "Type a task first.")
            return
        tasks.insert(tk.END, text)
        entry.delete(0, tk.END)

    def remove_task():
        selected = tasks.curselection()
        if not selected:
            messagebox.showinfo("No selection", "Select a task to remove.")
            return
        tasks.delete(selected[0])

    def clear_tasks():
        if tasks.size() and messagebox.askyesno(
            "Clear list", "Remove every task?"
        ):
            tasks.delete(0, tk.END)

    buttons = tk.Frame(root)
    buttons.pack(pady=(4, 14))

    tk.Button(buttons, text="Add", command=add_task).pack(
        side=tk.LEFT, padx=4
    )
    tk.Button(buttons, text="Remove selected", command=remove_task).pack(
        side=tk.LEFT, padx=4
    )
    tk.Button(buttons, text="Clear all", command=clear_tasks).pack(
        side=tk.LEFT, padx=4
    )

    entry.bind("<Return>", lambda _event: add_task())
    root.mainloop()


if __name__ == "__main__":
    main()
