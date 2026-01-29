import sys
import os
sys.path.insert(0, os.path.abspath(os.path.dirname(__file__)))

from src.core.card import Card
from src.core.simulator import MonteCarloSimulator
from src.utils.constants import HAND_NAMES, HandRank

def demo_flush_draw():
    print("=" * 70)
    print("DEMO 1: Flush Draw (7h 8h on Ah 5h 2c)")
    print("=" * 70)

    hole = [Card('7', 'h'), Card('8', 'h')]
    flop = [Card('A', 'h'), Card('5', 'h'), Card('2', 'c')]

    hand_probs, draw_probs = MonteCarloSimulator.get_probabilities_dict(
        hole, known_flop=flop, num_simulations=10000
    )

    flop_probs, turn_probs, river_probs = hand_probs
    flop_draw_probs, turn_draw_probs = draw_probs

    print("\nHole Cards: 7h 8h")
    print("Flop: Ah 5h 2c")
    print("\n--- FLOP DRAWS ---")
    for draw, prob in sorted(flop_draw_probs.items(), key=lambda x: x[1], reverse=True):
        print(f"  {draw:30s}: {prob*100:6.2f}%")

    print("\n--- RIVER MADE HANDS ---")
    print(f"  {HAND_NAMES[HandRank.FLUSH]:20s}: {river_probs[HandRank.FLUSH]*100:6.2f}%")
    print(f"  {HAND_NAMES[HandRank.PAIR]:20s}: {river_probs[HandRank.PAIR]*100:6.2f}%")

    print("\nExpected: ~100% flush draw at flop, ~35% chance to complete by river")

def demo_straight_draw():
    print("\n" + "=" * 70)
    print("DEMO 2: Open-Ended Straight Draw (9h 8s on 7d 6c 2h)")
    print("=" * 70)

    hole = [Card('9', 'h'), Card('8', 's')]
    flop = [Card('7', 'd'), Card('6', 'c'), Card('2', 'h')]

    hand_probs, draw_probs = MonteCarloSimulator.get_probabilities_dict(
        hole, known_flop=flop, num_simulations=10000
    )

    flop_probs, turn_probs, river_probs = hand_probs
    flop_draw_probs, turn_draw_probs = draw_probs

    print("\nHole Cards: 9h 8s")
    print("Flop: 7d 6c 2h")
    print("\n--- FLOP DRAWS ---")
    for draw, prob in sorted(flop_draw_probs.items(), key=lambda x: x[1], reverse=True):
        print(f"  {draw:30s}: {prob*100:6.2f}%")

    print("\n--- RIVER MADE HANDS ---")
    print(f"  {HAND_NAMES[HandRank.STRAIGHT]:20s}: {river_probs[HandRank.STRAIGHT]*100:6.2f}%")
    print(f"  {HAND_NAMES[HandRank.PAIR]:20s}: {river_probs[HandRank.PAIR]*100:6.2f}%")

    print("\nExpected: ~100% OESD at flop, ~32% chance to complete by river")

def demo_combo_draw():
    print("\n" + "=" * 70)
    print("DEMO 3: Flush Draw + Straight Draw (Ah Kh on Qh Jh 2c)")
    print("=" * 70)

    hole = [Card('A', 'h'), Card('K', 'h')]
    flop = [Card('Q', 'h'), Card('J', 'h'), Card('2', 'c')]

    hand_probs, draw_probs = MonteCarloSimulator.get_probabilities_dict(
        hole, known_flop=flop, num_simulations=10000
    )

    flop_probs, turn_probs, river_probs = hand_probs
    flop_draw_probs, turn_draw_probs = draw_probs

    print("\nHole Cards: Ah Kh")
    print("Flop: Qh Jh 2c")
    print("\n--- FLOP DRAWS ---")
    for draw, prob in sorted(flop_draw_probs.items(), key=lambda x: x[1], reverse=True):
        print(f"  {draw:30s}: {prob*100:6.2f}%")

    print("\n--- RIVER MADE HANDS ---")
    print(f"  {HAND_NAMES[HandRank.ROYAL_FLUSH]:20s}: {river_probs[HandRank.ROYAL_FLUSH]*100:6.2f}%")
    print(f"  {HAND_NAMES[HandRank.STRAIGHT_FLUSH]:20s}: {river_probs[HandRank.STRAIGHT_FLUSH]*100:6.2f}%")
    print(f"  {HAND_NAMES[HandRank.FLUSH]:20s}: {river_probs[HandRank.FLUSH]*100:6.2f}%")
    print(f"  {HAND_NAMES[HandRank.STRAIGHT]:20s}: {river_probs[HandRank.STRAIGHT]*100:6.2f}%")

    print("\nExpected: Multiple draws (flush + straight), very high equity")

def demo_gutshot():
    print("\n" + "=" * 70)
    print("DEMO 4: Gutshot Straight Draw (9h 8s on 6d 5c 2h)")
    print("=" * 70)

    hole = [Card('9', 'h'), Card('8', 's')]
    flop = [Card('6', 'd'), Card('5', 'c'), Card('2', 'h')]

    hand_probs, draw_probs = MonteCarloSimulator.get_probabilities_dict(
        hole, known_flop=flop, num_simulations=10000
    )

    flop_probs, turn_probs, river_probs = hand_probs
    flop_draw_probs, turn_draw_probs = draw_probs

    print("\nHole Cards: 9h 8s")
    print("Flop: 6d 5c 2h")
    print("\n--- FLOP DRAWS ---")
    for draw, prob in sorted(flop_draw_probs.items(), key=lambda x: x[1], reverse=True):
        print(f"  {draw:30s}: {prob*100:6.2f}%")

    print("\n--- RIVER MADE HANDS ---")
    print(f"  {HAND_NAMES[HandRank.STRAIGHT]:20s}: {river_probs[HandRank.STRAIGHT]*100:6.2f}%")
    print(f"  {HAND_NAMES[HandRank.PAIR]:20s}: {river_probs[HandRank.PAIR]*100:6.2f}%")

    print("\nExpected: ~100% gutshot at flop, ~17% chance to complete by river")

def demo_overcards():
    print("\n" + "=" * 70)
    print("DEMO 5: Two Overcards (Ah Ks on 9d 7c 2h)")
    print("=" * 70)

    hole = [Card('A', 'h'), Card('K', 's')]
    flop = [Card('9', 'd'), Card('7', 'c'), Card('2', 'h')]

    hand_probs, draw_probs = MonteCarloSimulator.get_probabilities_dict(
        hole, known_flop=flop, num_simulations=10000
    )

    flop_probs, turn_probs, river_probs = hand_probs
    flop_draw_probs, turn_draw_probs = draw_probs

    print("\nHole Cards: Ah Ks")
    print("Flop: 9d 7c 2h")
    print("\n--- FLOP DRAWS ---")
    for draw, prob in sorted(flop_draw_probs.items(), key=lambda x: x[1], reverse=True):
        print(f"  {draw:30s}: {prob*100:6.2f}%")

    print("\n--- RIVER MADE HANDS ---")
    print(f"  {HAND_NAMES[HandRank.PAIR]:20s}: {river_probs[HandRank.PAIR]*100:6.2f}%")
    print(f"  {HAND_NAMES[HandRank.HIGH_CARD]:20s}: {river_probs[HandRank.HIGH_CARD]*100:6.2f}%")

    print("\nExpected: Two overcards, ~40% chance to make pair by river")

if __name__ == '__main__':
    print("\n")
    print("=" * 70)
    print("  DRAW PROBABILITIES DEMONSTRATION")
    print("=" * 70)
    print()

    demo_flush_draw()
    demo_straight_draw()
    demo_combo_draw()
    demo_gutshot()
    demo_overcards()

    print("\n" + "=" * 70)
    print("  DEMONSTRATION COMPLETE")
    print("=" * 70)
    print("\nThe GUI now displays draw probabilities in a separate table!")
    print("Try it out with: python src/main.py")
    print()
