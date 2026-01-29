import tkinter as tk
from tkinter import ttk
from src.utils.constants import RANKS, SUITS

class CardSelector(tk.Frame):
    def __init__(self, parent, label_text, on_change=None):
        super().__init__(parent)
        self.on_change = on_change

        self.label = tk.Label(self, text=label_text, width=12, anchor='w')
        self.label.pack(side=tk.LEFT, padx=5)

        self.rank_var = tk.StringVar()
        self.suit_var = tk.StringVar()

        self.rank_combo = ttk.Combobox(self, textvariable=self.rank_var,
                                       values=[''] + RANKS, width=5, state='readonly')
        self.rank_combo.pack(side=tk.LEFT, padx=2)
        self.rank_combo.set('')

        self.suit_combo = ttk.Combobox(self, textvariable=self.suit_var,
                                       values=[''] + SUITS, width=5, state='readonly')
        self.suit_combo.pack(side=tk.LEFT, padx=2)
        self.suit_combo.set('')

        if on_change:
            self.rank_combo.bind('<<ComboboxSelected>>', lambda e: on_change())
            self.suit_combo.bind('<<ComboboxSelected>>', lambda e: on_change())

    def get_card_string(self):
        rank = self.rank_var.get()
        suit = self.suit_var.get()
        if rank and suit:
            return f"{rank}{suit}"
        return None

    def is_complete(self):
        return bool(self.rank_var.get() and self.suit_var.get())

    def clear(self):
        self.rank_var.set('')
        self.suit_var.set('')

    def set_card(self, rank, suit):
        self.rank_var.set(rank)
        self.suit_var.set(suit)
