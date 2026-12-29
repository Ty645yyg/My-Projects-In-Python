"""A silly mini-game: click the button before it moves again."""
import random
import tkinter as tk

class RandomButton:
    def __init__(self, root):
        self.root = root
        root.title("Catch the Button")
        root.geometry("620x420")
        root.minsize(420, 300)
        self.score = 0
        self.label = tk.Label(root, text="Score: 0  •  Catch the button!", font=("Arial", 15))
        self.label.pack(pady=12)
        self.area = tk.Frame(root, bg="#202633")
        self.area.pack(fill="both", expand=True, padx=12, pady=12)
        self.button = tk.Button(self.area, text="CLICK ME", command=self.caught, bg="#55c7a5", font=("Arial", 12, "bold"))
        self.button.place(x=200, y=140)
        self.area.bind("<Configure>", self.reposition)

    def reposition(self, _event=None):
        self.root.after(20, self.move_button)

    def move_button(self):
        w, h = self.area.winfo_width(), self.area.winfo_height()
        bw, bh = self.button.winfo_reqwidth(), self.button.winfo_reqheight()
        if w > bw and h > bh:
            self.button.place(x=random.randint(0, w-bw), y=random.randint(0, h-bh))

    def caught(self):
        self.score += 1
        self.label.config(text=f"Score: {self.score}  •  Nice catch!")
        self.move_button()

if __name__ == "__main__":
    root = tk.Tk()
    RandomButton(root)
    root.mainloop()
