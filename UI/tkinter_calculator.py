"""A basic calculator GUI with safe arithmetic operations."""

import tkinter as tk
import ast
import operator


_OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.USub: operator.neg,
    ast.UAdd: operator.pos,
}


def calculate(expression):
    """Evaluate arithmetic expressions without using eval()."""
    tree = ast.parse(expression, mode="eval")

    def visit(node):
        if isinstance(node, ast.Expression):
            return visit(node.body)
        if isinstance(node, ast.Constant) and type(node.value) in (int, float):
            return node.value
        if isinstance(node, ast.BinOp) and type(node.op) in _OPERATORS:
            left = visit(node.left)
            right = visit(node.right)
            return _OPERATORS[type(node.op)](left, right)
        if isinstance(node, ast.UnaryOp) and type(node.op) in _OPERATORS:
            return _OPERATORS[type(node.op)](visit(node.operand))
        raise ValueError("Only basic arithmetic is supported.")

    return visit(tree)


def main():
    root = tk.Tk()
    root.title("Calculator")
    root.geometry("340x180")
    root.resizable(False, False)

    expression = tk.StringVar()
    display = tk.Entry(
        root,
        textvariable=expression,
        font=("Arial", 18),
        justify="right",
    )
    display.pack(fill=tk.X, padx=12, pady=16)
    display.focus_set()

    result_label = tk.Label(root, text="", font=("Arial", 12))
    result_label.pack(pady=4)

    def run_calculation():
        try:
            result = calculate(expression.get())
            result_label.config(text=f"= {result}")
        except (SyntaxError, ValueError, ZeroDivisionError, OverflowError):
            result_label.config(text="Invalid expression")

    tk.Button(
        root,
        text="Calculate",
        command=run_calculation,
        font=("Arial", 12),
    ).pack(pady=8)

    display.bind("<Return>", lambda _event: run_calculation())
    root.mainloop()


if __name__ == "__main__":
    main()
