import sys
import os
sys.path.insert(0, os.path.abspath(os.path.dirname(__file__)))

import tkinter as tk
from src.gui.draws_display import DrawsDisplay

# Create a simple window with just the draws display
root = tk.Tk()
root.title("Test Draws Display")
root.geometry("500x400")

# Create frame
frame = tk.LabelFrame(root, text="Draw Probabilities TEST", padx=10, pady=10)
frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

# Create draws display
draws_display = DrawsDisplay(frame)
draws_display.pack(fill=tk.BOTH, expand=True)

# Add some test data
test_flop_draws = {
    "Flush Draw": 1.0,
    "Open-Ended Straight Draw": 1.0,
    "Two Overcards": 1.0
}

test_turn_draws = {
    "Flush Draw": 0.80,
    "Open-Ended Straight Draw": 0.65,
    "Gutshot Straight Draw": 0.25
}

# Display the test data
draws_display.display_draws(test_flop_draws, test_turn_draws)

# Add a label
label = tk.Label(root, text="If you see draw data above, the widget works!",
                 fg='green', font=('Arial', 12, 'bold'))
label.pack(pady=10)

print("\n" + "="*60)
print("TEST WINDOW LAUNCHED")
print("="*60)
print("\nYou should see:")
print("1. A table with 3 rows of draw data")
print("2. Flush Draw: 100.00% / 80.00%")
print("3. Open-Ended Straight Draw: 100.00% / 65.00%")
print("4. Two Overcards: 100.00% / -")
print("="*60)

root.mainloop()
