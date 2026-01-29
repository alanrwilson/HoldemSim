import sys
import os
sys.path.insert(0, os.path.abspath(os.path.dirname(__file__)))

from src.core.card import Card
from src.core.simulator import MonteCarloSimulator
from src.utils.constants import HAND_NAMES, HandRank

def test_pocket_aces():
    print("=" * 60)
    print("TEST 1: Pocket Aces Pre-Flop")
    print("=" * 60)

    hole = [Card('A', 'h'), Card('A', 's')]
    hand_probs, draw_probs = MonteCarloSimulator.get_probabilities_dict(
        hole, num_simulations=10000
    )
    flop_probs, turn_probs, river_probs = hand_probs

    print("\nHole Cards: Ah As")
    print("\nRiver Probabilities:")
    for rank in [HandRank.FOUR_OF_A_KIND, HandRank.FULL_HOUSE, HandRank.THREE_OF_A_KIND,
                 HandRank.TWO_PAIR, HandRank.PAIR]:
        prob = river_probs[rank] * 100
        print(f"  {HAND_NAMES[rank]:20s}: {prob:6.2f}%")

    print("\nExpected: High probability of pair/two pair, ~12% for trips/full house")

def test_suited_connectors():
    print("\n" + "=" * 60)
    print("TEST 2: Suited Connectors (7h 8h)")
    print("=" * 60)

    hole = [Card('7', 'h'), Card('8', 'h')]
    hand_probs, draw_probs = MonteCarloSimulator.get_probabilities_dict(
        hole, num_simulations=10000
    )
    flop_probs, turn_probs, river_probs = hand_probs

    print("\nHole Cards: 7h 8h")
    print("\nRiver Probabilities:")
    for rank in [HandRank.STRAIGHT_FLUSH, HandRank.FLUSH, HandRank.STRAIGHT,
                 HandRank.THREE_OF_A_KIND, HandRank.TWO_PAIR, HandRank.PAIR]:
        prob = river_probs[rank] * 100
        print(f"  {HAND_NAMES[rank]:20s}: {prob:6.2f}%")

    print("\nExpected: ~6% flush, some straight potential")

def test_royal_flush_board():
    print("\n" + "=" * 60)
    print("TEST 3: Royal Flush with Full Board")
    print("=" * 60)

    hole = [Card('A', 'h'), Card('K', 'h')]
    flop = [Card('Q', 'h'), Card('J', 'h'), Card('T', 'h')]
    turn = Card('2', 'c')
    river = Card('3', 'd')

    hand_probs, draw_probs = MonteCarloSimulator.get_probabilities_dict(
        hole, known_flop=flop, known_turn=turn, known_river=river, num_simulations=100
    )
    flop_probs, turn_probs, river_probs = hand_probs

    print("\nHole Cards: Ah Kh")
    print("Board: Qh Jh Th 2c 3d")
    print(f"\nRoyal Flush Probability at River: {river_probs[HandRank.ROYAL_FLUSH] * 100:.1f}%")
    print("Expected: 100% (deterministic)")

def test_known_flop():
    print("\n" + "=" * 60)
    print("TEST 4: Known Flop - Flopped Straight")
    print("=" * 60)

    hole = [Card('A', 'h'), Card('K', 's')]
    flop = [Card('Q', 'd'), Card('J', 'c'), Card('T', 'h')]

    hand_probs, draw_probs = MonteCarloSimulator.get_probabilities_dict(
        hole, known_flop=flop, num_simulations=5000
    )
    flop_probs, turn_probs, river_probs = hand_probs

    print("\nHole Cards: Ah Ks")
    print("Flop: Qd Jc Th")
    print(f"\nFlop - Straight: {flop_probs[HandRank.STRAIGHT] * 100:.1f}%")
    print(f"Turn - Straight: {turn_probs[HandRank.STRAIGHT] * 100:.2f}%")
    print(f"River - Straight: {river_probs[HandRank.STRAIGHT] * 100:.2f}%")
    print("\nExpected: 100% at flop, decreasing at turn/river as better hands become possible")

def test_performance():
    print("\n" + "=" * 60)
    print("TEST 5: Performance Test")
    print("=" * 60)

    import time

    hole = [Card('7', 'h'), Card('8', 'h')]

    start = time.time()
    MonteCarloSimulator.get_probabilities_dict(hole, num_simulations=10000)
    elapsed = time.time() - start

    print(f"\n10,000 simulations completed in {elapsed:.3f} seconds")
    print(f"Expected: < 1.0 second")

    if elapsed < 1.0:
        print("PASSED - Performance test passed")
    else:
        print("FAILED - Performance test failed (took too long)")

if __name__ == '__main__':
    print("\n")
    print("=" * 60)
    print("  Texas Hold'em Probability Simulator - Integration Test  ")
    print("=" * 60)
    print()

    test_pocket_aces()
    test_suited_connectors()
    test_royal_flush_board()
    test_known_flop()
    test_performance()

    print("\n" + "=" * 60)
    print("ALL INTEGRATION TESTS COMPLETED")
    print("=" * 60)
    print("\nThe application is ready to use!")
    print("Run: python src/main.py")
    print()
