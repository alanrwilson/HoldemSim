import tkinter as tk
from tkinter import ttk, messagebox
import threading
from src.core.card import Card
from src.core.simulator import MonteCarloSimulator
from src.gui.card_selector import CardSelector
from src.gui.results_display import ResultsDisplay
from src.gui.draws_display import DrawsDisplay

class PokerSimulatorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Texas Hold'em Probability Simulator")
        self.root.geometry("1200x700")

        self.create_widgets()
        self.simulation_running = False

    def create_widgets(self):
        main_frame = tk.Frame(self.root, padx=10, pady=10)
        main_frame.pack(fill=tk.BOTH, expand=True)

        title_label = tk.Label(main_frame, text="Texas Hold'em Probability Simulator",
                                font=('Arial', 16, 'bold'))
        title_label.pack(pady=10)

        hole_frame = tk.LabelFrame(main_frame, text="Hole Cards (Required)", padx=10, pady=10)
        hole_frame.pack(fill=tk.X, pady=5)

        self.hole1_selector = CardSelector(hole_frame, "Hole Card 1:", self.validate_cards)
        self.hole1_selector.pack(fill=tk.X, pady=2)

        self.hole2_selector = CardSelector(hole_frame, "Hole Card 2:", self.validate_cards)
        self.hole2_selector.pack(fill=tk.X, pady=2)

        community_frame = tk.LabelFrame(main_frame, text="Community Cards (Optional)", padx=10, pady=10)
        community_frame.pack(fill=tk.X, pady=5)

        self.flop1_selector = CardSelector(community_frame, "Flop Card 1:", self.validate_cards)
        self.flop1_selector.pack(fill=tk.X, pady=2)

        self.flop2_selector = CardSelector(community_frame, "Flop Card 2:", self.validate_cards)
        self.flop2_selector.pack(fill=tk.X, pady=2)

        self.flop3_selector = CardSelector(community_frame, "Flop Card 3:", self.validate_cards)
        self.flop3_selector.pack(fill=tk.X, pady=2)

        self.turn_selector = CardSelector(community_frame, "Turn Card:", self.validate_cards)
        self.turn_selector.pack(fill=tk.X, pady=2)

        self.river_selector = CardSelector(community_frame, "River Card:", self.validate_cards)
        self.river_selector.pack(fill=tk.X, pady=2)

        sim_frame = tk.Frame(main_frame)
        sim_frame.pack(fill=tk.X, pady=10)

        tk.Label(sim_frame, text="Simulations:", width=12, anchor='w').pack(side=tk.LEFT, padx=5)
        self.simulations_var = tk.StringVar(value="10000")
        self.simulations_entry = tk.Entry(sim_frame, textvariable=self.simulations_var, width=10)
        self.simulations_entry.pack(side=tk.LEFT, padx=5)

        button_frame = tk.Frame(main_frame)
        button_frame.pack(fill=tk.X, pady=5)

        self.calculate_button = tk.Button(button_frame, text="Calculate Probabilities",
                                           command=self.calculate_probabilities,
                                           bg='#4CAF50', fg='white', font=('Arial', 12, 'bold'),
                                           padx=20, pady=10)
        self.calculate_button.pack(side=tk.LEFT, padx=5)

        self.clear_button = tk.Button(button_frame, text="Clear All",
                                       command=self.clear_all,
                                       bg='#f44336', fg='white', font=('Arial', 12, 'bold'),
                                       padx=20, pady=10)
        self.clear_button.pack(side=tk.LEFT, padx=5)

        self.status_label = tk.Label(main_frame, text="", fg='blue')
        self.status_label.pack(pady=5)

        self.progress = ttk.Progressbar(main_frame, mode='indeterminate')
        self.progress.pack(fill=tk.X, pady=5)

        # Create horizontal container for both tables side by side
        tables_container = tk.Frame(main_frame)
        tables_container.pack(fill=tk.BOTH, expand=True, pady=5)

        # Hand Probabilities on the LEFT
        results_frame = tk.LabelFrame(tables_container, text="Hand Probabilities", padx=10, pady=10)
        results_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 5))

        self.results_display = ResultsDisplay(results_frame)
        self.results_display.pack(fill=tk.BOTH, expand=True)

        # Draw Probabilities on the RIGHT
        draws_frame = tk.LabelFrame(tables_container, text="Draw Probabilities",
                                    padx=10, pady=10, bg='lightblue')
        draws_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(5, 0))

        self.draws_display = DrawsDisplay(draws_frame)
        self.draws_display.pack(fill=tk.BOTH, expand=True)

    def validate_cards(self):
        pass

    def get_selected_cards(self):
        cards = []
        selectors = [
            self.hole1_selector, self.hole2_selector,
            self.flop1_selector, self.flop2_selector, self.flop3_selector,
            self.turn_selector, self.river_selector
        ]

        for selector in selectors:
            card_str = selector.get_card_string()
            if card_str:
                cards.append(card_str)

        return cards

    def check_duplicates(self):
        cards = self.get_selected_cards()
        return len(cards) != len(set(cards))

    def calculate_probabilities(self):
        if self.simulation_running:
            return

        if not self.hole1_selector.is_complete() or not self.hole2_selector.is_complete():
            messagebox.showerror("Error", "Both hole cards are required!")
            return

        if self.check_duplicates():
            messagebox.showerror("Error", "Duplicate cards detected! Each card can only be used once.")
            return

        try:
            num_sims = int(self.simulations_var.get())
            if num_sims < 100 or num_sims > 1000000:
                raise ValueError()
        except ValueError:
            messagebox.showerror("Error", "Number of simulations must be between 100 and 1,000,000")
            return

        self.simulation_running = True
        self.calculate_button.config(state='disabled')
        self.clear_button.config(state='disabled')
        self.status_label.config(text=f"Running {num_sims:,} simulations...")
        self.progress.start()

        thread = threading.Thread(target=self.run_simulation, args=(num_sims,))
        thread.start()

    def run_simulation(self, num_sims):
        try:
            hole1 = Card.from_string(self.hole1_selector.get_card_string())
            hole2 = Card.from_string(self.hole2_selector.get_card_string())
            hole_cards = [hole1, hole2]

            known_flop = None
            if (self.flop1_selector.is_complete() and
                self.flop2_selector.is_complete() and
                self.flop3_selector.is_complete()):
                flop1 = Card.from_string(self.flop1_selector.get_card_string())
                flop2 = Card.from_string(self.flop2_selector.get_card_string())
                flop3 = Card.from_string(self.flop3_selector.get_card_string())
                known_flop = [flop1, flop2, flop3]

            known_turn = None
            if self.turn_selector.is_complete():
                known_turn = Card.from_string(self.turn_selector.get_card_string())

            known_river = None
            if self.river_selector.is_complete():
                known_river = Card.from_string(self.river_selector.get_card_string())

            hand_probs, draw_probs = MonteCarloSimulator.get_probabilities_dict(
                hole_cards, known_flop, known_turn, known_river, num_sims
            )

            flop_probs, turn_probs, river_probs = hand_probs
            flop_draw_probs, turn_draw_probs = draw_probs

            self.root.after(0, self.display_results,
                          flop_probs, turn_probs, river_probs,
                          flop_draw_probs, turn_draw_probs)

        except Exception as e:
            self.root.after(0, lambda: messagebox.showerror("Error", f"Simulation failed: {str(e)}"))
            self.root.after(0, self.reset_ui)

    def display_results(self, flop_probs, turn_probs, river_probs,
                       flop_draw_probs, turn_draw_probs):
        self.results_display.display_results(flop_probs, turn_probs, river_probs)
        self.draws_display.display_draws(flop_draw_probs, turn_draw_probs)
        self.reset_ui()
        self.status_label.config(text="Simulation complete!", fg='green')

    def reset_ui(self):
        self.progress.stop()
        self.calculate_button.config(state='normal')
        self.clear_button.config(state='normal')
        self.simulation_running = False

    def clear_all(self):
        self.hole1_selector.clear()
        self.hole2_selector.clear()
        self.flop1_selector.clear()
        self.flop2_selector.clear()
        self.flop3_selector.clear()
        self.turn_selector.clear()
        self.river_selector.clear()
        self.results_display.clear()
        self.draws_display.clear()
        self.status_label.config(text="")
        self.simulations_var.set("10000")

def run_app():
    root = tk.Tk()
    app = PokerSimulatorApp(root)
    root.mainloop()
