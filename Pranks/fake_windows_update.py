"""A harmless, clearly simulated Windows-update-style screen. Press Esc to close."""
import random
import tkinter as tk

MESSAGES = [
    "Preparing absolutely unnecessary features...",
    "Counting imaginary pixels...",
    "Teaching the progress bar patience...",
    "Polishing virtual loading dots...",
    "Almost certainly doing something...",
]

class FakeUpdate:
    def __init__(self, root):
        self.root = root
        root.title("Update Simulator (PRANK)")
        root.geometry("620x390")
        root.configure(bg="#0878c9")
        root.resizable(False, False)
        root.bind("<Escape>", lambda _e: root.destroy())
        tk.Label(root, text="Update Simulator", bg="#0878c9", fg="white", font=("Arial", 23)).pack(pady=(55, 12))
        tk.Label(root, text="This is only a visual joke. No system updates are running.", bg="#0878c9", fg="white", font=("Arial", 10)).pack()
        self.status = tk.Label(root, text=MESSAGES[0], bg="#0878c9", fg="white", font=("Arial", 12))
        self.status.pack(pady=35)
        self.value = 0
        self.bar = tk.Canvas(root, width=430, height=12, bg="#065b9b", highlightthickness=0)
        self.bar.pack()
        self.fill = self.bar.create_rectangle(0, 0, 0, 12, fill="white", outline="")
        tk.Label(root, text="Press Esc or Close to exit safely.", bg="#0878c9", fg="white").pack(pady=25)
        self.tick()

    def tick(self):
        self.value = (self.value + random.randint(1, 4)) % 101
        self.bar.coords(self.fill, 0, 0, 430*self.value/100, 12)
        if random.random() < 0.35:
            self.status.config(text=random.choice(MESSAGES))
        self.root.after(350, self.tick)

if __name__ == "__main__":
    root = tk.Tk()
    FakeUpdate(root)
    root.mainloop()
