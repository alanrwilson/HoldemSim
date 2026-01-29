import sys
import os
sys.path.insert(0, os.path.abspath(os.path.dirname(__file__)))

from src.core.card import Card
from src.core.simulator import MonteCarloSimulator

# Test flush draw scenario
hole = [Card('7', 'h'), Card('8', 'h')]
flop = [Card('A', 'h'), Card('5', 'h'), Card('2', 'c')]

print("Testing: 7h 8h on Ah 5h 2c")
print("=" * 50)

result = MonteCarloSimulator.get_probabilities_dict(
    hole, known_flop=flop, num_simulations=1000
)

print(f"\nResult type: {type(result)}")
print(f"Result length: {len(result)}")

if len(result) == 2:
    hand_probs, draw_probs = result
    print("\nHand probabilities (tuple):", type(hand_probs))
    print("Draw probabilities (tuple):", type(draw_probs))

    flop_draw_probs, turn_draw_probs = draw_probs

    print("\nFlop Draw Probabilities:")
    for draw, prob in flop_draw_probs.items():
        print(f"  {draw}: {prob*100:.2f}%")

    print("\nTurn Draw Probabilities:")
    for draw, prob in turn_draw_probs.items():
        print(f"  {draw}: {prob*100:.2f}%")
else:
    print("ERROR: Unexpected result format!")
    print("Result:", result)
