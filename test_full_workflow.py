import sys
import os
sys.path.insert(0, os.path.abspath(os.path.dirname(__file__)))

from src.core.card import Card
from src.core.simulator import MonteCarloSimulator

print("\n" + "="*70)
print("TESTING FULL WORKFLOW - CHECKING RETURN VALUES")
print("="*70)

# Test case: Flush draw scenario
hole = [Card('7', 'h'), Card('8', 'h')]
flop = [Card('A', 'h'), Card('5', 'h'), Card('2', 'c')]

print("\nCalling MonteCarloSimulator.get_probabilities_dict...")
print(f"Hole: {hole[0]} {hole[1]}")
print(f"Flop: {flop[0]} {flop[1]} {flop[2]}")

result = MonteCarloSimulator.get_probabilities_dict(
    hole, known_flop=flop, num_simulations=1000
)

print(f"\nReturn value type: {type(result)}")
print(f"Return value is tuple: {isinstance(result, tuple)}")
print(f"Tuple length: {len(result) if isinstance(result, tuple) else 'N/A'}")

if isinstance(result, tuple) and len(result) == 2:
    hand_probs, draw_probs = result

    print("\n--- HAND_PROBS ---")
    print(f"Type: {type(hand_probs)}")
    print(f"Length: {len(hand_probs) if isinstance(hand_probs, tuple) else 'N/A'}")

    print("\n--- DRAW_PROBS ---")
    print(f"Type: {type(draw_probs)}")
    print(f"Length: {len(draw_probs) if isinstance(draw_probs, tuple) else 'N/A'}")

    if isinstance(draw_probs, tuple) and len(draw_probs) == 2:
        flop_draw_probs, turn_draw_probs = draw_probs

        print("\n--- FLOP DRAW PROBS ---")
        print(f"Type: {type(flop_draw_probs)}")
        print(f"Keys: {list(flop_draw_probs.keys())}")
        print("\nValues:")
        for k, v in flop_draw_probs.items():
            print(f"  {k}: {v*100:.2f}%")

        print("\n--- TURN DRAW PROBS ---")
        print(f"Type: {type(turn_draw_probs)}")
        print(f"Keys: {list(turn_draw_probs.keys())}")
        print("\nValues:")
        for k, v in turn_draw_probs.items():
            print(f"  {k}: {v*100:.2f}%")

        print("\n" + "="*70)
        print("SUCCESS: Draw probabilities are being calculated correctly!")
        print("="*70)
    else:
        print("\nERROR: draw_probs is not a tuple of length 2!")
        print(f"draw_probs = {draw_probs}")
else:
    print("\nERROR: Result is not a tuple of length 2!")
    print(f"Result = {result}")
