import unittest
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.core.card import Card
from src.core.simulator import MonteCarloSimulator
from src.utils.constants import HandRank

class TestSimulator(unittest.TestCase):
    def test_probabilities_sum_to_one(self):
        hole = [Card('A', 'h'), Card('K', 's')]
        hand_probs, draw_probs = MonteCarloSimulator.get_probabilities_dict(
            hole, num_simulations=1000
        )
        flop_probs, turn_probs, river_probs = hand_probs

        flop_sum = sum(flop_probs.values())
        turn_sum = sum(turn_probs.values())
        river_sum = sum(river_probs.values())

        self.assertAlmostEqual(flop_sum, 1.0, places=5)
        self.assertAlmostEqual(turn_sum, 1.0, places=5)
        self.assertAlmostEqual(river_sum, 1.0, places=5)

    def test_pocket_pair_has_set_probability(self):
        hole = [Card('A', 'h'), Card('A', 's')]
        hand_probs, draw_probs = MonteCarloSimulator.get_probabilities_dict(
            hole, num_simulations=5000
        )
        flop_probs, _, _ = hand_probs

        trips_or_better = (
            flop_probs[HandRank.THREE_OF_A_KIND] +
            flop_probs[HandRank.FULL_HOUSE] +
            flop_probs[HandRank.FOUR_OF_A_KIND]
        )

        self.assertGreater(trips_or_better, 0.08)
        self.assertLess(trips_or_better, 0.16)

    def test_full_board_deterministic(self):
        hole = [Card('A', 'h'), Card('K', 'h')]
        flop = [Card('Q', 'h'), Card('J', 'h'), Card('T', 'h')]
        turn = Card('2', 'c')
        river = Card('3', 'd')

        hand_probs, draw_probs = MonteCarloSimulator.get_probabilities_dict(
            hole, known_flop=flop, known_turn=turn, known_river=river, num_simulations=100
        )
        flop_probs, turn_probs, river_probs = hand_probs

        self.assertEqual(flop_probs[HandRank.ROYAL_FLUSH], 1.0)
        self.assertEqual(turn_probs[HandRank.ROYAL_FLUSH], 1.0)
        self.assertEqual(river_probs[HandRank.ROYAL_FLUSH], 1.0)

    def test_known_flop_only(self):
        hole = [Card('A', 'h'), Card('K', 's')]
        flop = [Card('Q', 'd'), Card('J', 'c'), Card('T', 'h')]

        hand_probs, draw_probs = MonteCarloSimulator.get_probabilities_dict(
            hole, known_flop=flop, num_simulations=1000
        )
        flop_probs, turn_probs, river_probs = hand_probs

        self.assertEqual(flop_probs[HandRank.STRAIGHT], 1.0)
        self.assertGreater(turn_probs[HandRank.STRAIGHT], 0)
        self.assertGreater(river_probs[HandRank.STRAIGHT], 0)

    def test_simulation_runs_fast(self):
        import time
        hole = [Card('7', 'h'), Card('8', 'h')]

        start = time.time()
        MonteCarloSimulator.get_probabilities_dict(hole, num_simulations=10000)
        elapsed = time.time() - start

        self.assertLess(elapsed, 2.0)

    def test_suited_cards_have_flush_potential(self):
        hole = [Card('7', 'h'), Card('8', 'h')]
        hand_probs, draw_probs = MonteCarloSimulator.get_probabilities_dict(
            hole, num_simulations=5000
        )
        _, _, river_probs = hand_probs

        flush_or_better = (
            river_probs[HandRank.FLUSH] +
            river_probs[HandRank.FULL_HOUSE] +
            river_probs[HandRank.FOUR_OF_A_KIND] +
            river_probs[HandRank.STRAIGHT_FLUSH] +
            river_probs[HandRank.ROYAL_FLUSH]
        )

        self.assertGreater(flush_or_better, 0.04)
        self.assertLess(flush_or_better, 0.10)

if __name__ == '__main__':
    unittest.main()
