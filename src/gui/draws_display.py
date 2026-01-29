import tkinter as tk
from tkinter import ttk
from src.core.draw_evaluator import DrawEvaluator

class DrawsDisplay(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent)

        style = ttk.Style()
        style.configure("Treeview.Heading", font=('Arial', 10, 'bold'))

        self.tree = ttk.Treeview(self, columns=('Draw', 'Flop', 'Turn'),
                                  show='headings', height=8)

        self.tree.heading('Draw', text='Draw Type')
        self.tree.heading('Flop', text='Flop %')
        self.tree.heading('Turn', text='Turn %')

        self.tree.column('Draw', width=200, anchor='w')
        self.tree.column('Flop', width=100, anchor='e')
        self.tree.column('Turn', width=100, anchor='e')

        scrollbar = ttk.Scrollbar(self, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)

        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        # Add initial placeholder message
        self.tree.insert('', tk.END, values=("Click 'Calculate Probabilities' to see draws", "-", "-"))

    def display_draws(self, flop_draw_probs, turn_draw_probs):
        for item in self.tree.get_children():
            self.tree.delete(item)

        # Collect all unique draws
        all_draws = set(flop_draw_probs.keys()) | set(turn_draw_probs.keys())

        if not all_draws:
            self.tree.insert('', tk.END, values=("No draws detected", "-", "-"))
            return

        # Sort draws by flop probability
        sorted_draws = sorted(all_draws,
                             key=lambda d: flop_draw_probs.get(d, 0),
                             reverse=True)

        for draw in sorted_draws:
            flop_pct = f"{flop_draw_probs.get(draw, 0) * 100:.2f}" if flop_draw_probs.get(draw, 0) > 0 else "-"
            turn_pct = f"{turn_draw_probs.get(draw, 0) * 100:.2f}" if turn_draw_probs.get(draw, 0) > 0 else "-"

            self.tree.insert('', tk.END, values=(draw, flop_pct, turn_pct))

    def clear(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
