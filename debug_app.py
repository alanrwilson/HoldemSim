import sys
import os
sys.path.insert(0, os.path.abspath(os.path.dirname(__file__)))

import tkinter as tk
from tkinter import ttk

print("\n" + "="*70)
print("DEBUG APP - CHECKING GUI CREATION")
print("="*70)

try:
    print("\n1. Importing DrawsDisplay...")
    from src.gui.draws_display import DrawsDisplay
    print("   SUCCESS: DrawsDisplay imported")
except Exception as e:
    print(f"   ERROR: {e}")
    sys.exit(1)

try:
    print("\n2. Creating Tk root...")
    root = tk.Tk()
    root.title("DEBUG: Draw Probabilities Test")
    root.geometry("600x800")
    print("   SUCCESS: Root created")
except Exception as e:
    print(f"   ERROR: {e}")
    sys.exit(1)

try:
    print("\n3. Creating main frame...")
    main_frame = tk.Frame(root, padx=10, pady=10)
    main_frame.pack(fill=tk.BOTH, expand=True)
    print("   SUCCESS: Main frame created")
except Exception as e:
    print(f"   ERROR: {e}")
    sys.exit(1)

try:
    print("\n4. Creating draws_frame...")
    draws_frame = tk.LabelFrame(main_frame, text="Draw Probabilities",
                                padx=10, pady=10, bg='yellow')
    draws_frame.pack(fill=tk.BOTH, expand=True, pady=5)
    print("   SUCCESS: Draws frame created")
except Exception as e:
    print(f"   ERROR: {e}")
    sys.exit(1)

try:
    print("\n5. Creating DrawsDisplay widget...")
    draws_display = DrawsDisplay(draws_frame)
    draws_display.pack(fill=tk.BOTH, expand=True)
    print("   SUCCESS: DrawsDisplay widget created")
except Exception as e:
    print(f"   ERROR: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

try:
    print("\n6. Adding test data...")
    test_flop = {"Flush Draw": 1.0, "Two Overcards": 1.0}
    test_turn = {"Flush Draw": 0.8}
    draws_display.display_draws(test_flop, test_turn)
    print("   SUCCESS: Test data added")
except Exception as e:
    print(f"   ERROR: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

print("\n" + "="*70)
print("ALL WIDGETS CREATED SUCCESSFULLY!")
print("="*70)
print("\nYou should see a window with:")
print("- Title: 'DEBUG: Draw Probabilities Test'")
print("- Yellow frame labeled 'Draw Probabilities'")
print("- Table with draw data inside")
print("="*70 + "\n")

root.mainloop()
