"""A click-to-toggle redstone-style logic circuit demo using Tkinter."""
import tkinter as tk

class RedstoneDemo:
    def __init__(self, root):
        root.title("Redstone Logic Lab")
        root.geometry("620x390")
        self.canvas = tk.Canvas(root, bg="#242424", highlightthickness=0)
        self.canvas.pack(fill="both", expand=True)
        self.on = False
        self.gate = "AND"
        self.a = self.b = False
        self.draw()
        self.canvas.bind("<Button-1>", self.click)

    def draw(self):
        self.canvas.delete("all")
        self.canvas.create_text(310, 28, text="REDSTONE LOGIC LAB", fill="white", font=("Arial", 18, "bold"))
        self.canvas.create_text(155, 90, text=f"Input A: {'ON' if self.a else 'OFF'}", fill="#ffb347", font=("Arial", 14))
        self.canvas.create_text(155, 170, text=f"Input B: {'ON' if self.b else 'OFF'}", fill="#ffb347", font=("Arial", 14))
        self.canvas.create_rectangle(70, 115, 240, 145, fill="#a33b32" if self.a else "#555", outline="")
        self.canvas.create_rectangle(70, 195, 240, 225, fill="#a33b32" if self.b else "#555", outline="")
        self.canvas.create_line(240, 130, 330, 130, fill="#e34d3d" if self.a else "#666", width=5)
        self.canvas.create_line(240, 210, 330, 210, fill="#e34d3d" if self.b else "#666", width=5)
        self.canvas.create_rectangle(330, 105, 455, 235, fill="#555b66", outline="white", width=2)
        self.canvas.create_text(392, 170, text=self.gate, fill="white", font=("Arial", 18, "bold"))
        result = self.a and self.b if self.gate == "AND" else self.a or self.b
        self.canvas.create_line(455, 170, 535, 170, fill="#e34d3d" if result else "#666", width=5)
        self.canvas.create_oval(535, 145, 585, 195, fill="#ff3b30" if result else "#333", outline="white")
        self.canvas.create_text(310, 300, text="Click A / B to toggle • Click gate to switch AND / OR", fill="white", font=("Arial", 11))
        self.canvas.create_text(310, 335, text=f"Output: {'POWERED' if result else 'OFF'}", fill="#7dff9b" if result else "#aaa", font=("Arial", 14, "bold"))

    def click(self, event):
        if 70 <= event.x <= 240 and 105 <= event.y <= 155:
            self.a = not self.a
        elif 70 <= event.x <= 240 and 185 <= event.y <= 235:
            self.b = not self.b
        elif 320 <= event.x <= 465 and 100 <= event.y <= 240:
            self.gate = "OR" if self.gate == "AND" else "AND"
        self.draw()

if __name__ == "__main__":
    root = tk.Tk()
    RedstoneDemo(root)
    root.mainloop()
