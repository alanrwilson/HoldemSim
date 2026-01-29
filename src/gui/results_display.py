import tkinter as tk
from tkinter import ttk
from src.utils.constants import HandRank, HAND_NAMES

class ResultsDisplay(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent)

        style = ttk.Style()
        style.configure("Treeview.Heading", font=('Arial', 10, 'bold'))

        self.tree = ttk.Treeview(self, columns=('Hand', 'Flop', 'Turn', 'River'),
                                  show='headings', height=10)

        self.tree.heading('Hand', text='Hand')
        self.tree.heading('Flop', text='Flop %')
        self.tree.heading('Turn', text='Turn %')
        self.tree.heading('River', text='River %')

        self.tree.column('Hand', width=150, anchor='w')
        self.tree.column('Flop', width=100, anchor='e')
        self.tree.column('Turn', width=100, anchor='e')
        self.tree.column('River', width=100, anchor='e')

        scrollbar = ttk.Scrollbar(self, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)

        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

    def display_results(self, flop_probs, turn_probs, river_probs):
        for item in self.tree.get_children():
            self.tree.delete(item)

        hand_order = [
            HandRank.ROYAL_FLUSH,
            HandRank.STRAIGHT_FLUSH,
            HandRank.FOUR_OF_A_KIND,
            HandRank.FULL_HOUSE,
            HandRank.FLUSH,
            HandRank.STRAIGHT,
            HandRank.THREE_OF_A_KIND,
            HandRank.TWO_PAIR,
            HandRank.PAIR,
            HandRank.HIGH_CARD
        ]

        for rank in hand_order:
            hand_name = HAND_NAMES[rank]
            flop_pct = f"{flop_probs.get(rank, 0) * 100:.2f}"
            turn_pct = f"{turn_probs.get(rank, 0) * 100:.2f}"
            river_pct = f"{river_probs.get(rank, 0) * 100:.2f}"

            self.tree.insert('', tk.END, values=(hand_name, flop_pct, turn_pct, river_pct))

    def clear(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
