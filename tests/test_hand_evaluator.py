import unittest
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.core.card import Card
from src.core.hand_evaluator import HandEvaluator
from src.utils.constants import HandRank

class TestHandEvaluator(unittest.TestCase):
    def test_royal_flush(self):
        hole = [Card('A', 'h'), Card('K', 'h')]
        community = [Card('Q', 'h'), Card('J', 'h'), Card('T', 'h')]
        result = HandEvaluator.evaluate_hand(hole, community)
        self.assertEqual(result, HandRank.ROYAL_FLUSH)

    def test_straight_flush(self):
        hole = [Card('9', 'h'), Card('8', 'h')]
        community = [Card('7', 'h'), Card('6', 'h'), Card('5', 'h')]
        result = HandEvaluator.evaluate_hand(hole, community)
        self.assertEqual(result, HandRank.STRAIGHT_FLUSH)

    def test_four_of_a_kind(self):
        hole = [Card('A', 'h'), Card('A', 's')]
        community = [Card('A', 'd'), Card('A', 'c'), Card('K', 'h')]
        result = HandEvaluator.evaluate_hand(hole, community)
        self.assertEqual(result, HandRank.FOUR_OF_A_KIND)

    def test_full_house(self):
        hole = [Card('K', 'h'), Card('K', 's')]
        community = [Card('K', 'd'), Card('Q', 'h'), Card('Q', 'c')]
        result = HandEvaluator.evaluate_hand(hole, community)
        self.assertEqual(result, HandRank.FULL_HOUSE)

    def test_flush(self):
        hole = [Card('A', 'h'), Card('K', 'h')]
        community = [Card('9', 'h'), Card('5', 'h'), Card('2', 'h')]
        result = HandEvaluator.evaluate_hand(hole, community)
        self.assertEqual(result, HandRank.FLUSH)

    def test_straight(self):
        hole = [Card('9', 'h'), Card('8', 's')]
        community = [Card('7', 'd'), Card('6', 'c'), Card('5', 'h')]
        result = HandEvaluator.evaluate_hand(hole, community)
        self.assertEqual(result, HandRank.STRAIGHT)

    def test_wheel_straight(self):
        hole = [Card('A', 'h'), Card('2', 's')]
        community = [Card('3', 'd'), Card('4', 'c'), Card('5', 'h')]
        result = HandEvaluator.evaluate_hand(hole, community)
        self.assertEqual(result, HandRank.STRAIGHT)

    def test_three_of_a_kind(self):
        hole = [Card('K', 'h'), Card('K', 's')]
        community = [Card('K', 'd'), Card('Q', 'h'), Card('J', 'c')]
        result = HandEvaluator.evaluate_hand(hole, community)
        self.assertEqual(result, HandRank.THREE_OF_A_KIND)

    def test_two_pair(self):
        hole = [Card('K', 'h'), Card('K', 's')]
        community = [Card('Q', 'd'), Card('Q', 'h'), Card('J', 'c')]
        result = HandEvaluator.evaluate_hand(hole, community)
        self.assertEqual(result, HandRank.TWO_PAIR)

    def test_pair(self):
        hole = [Card('K', 'h'), Card('K', 's')]
        community = [Card('Q', 'd'), Card('J', 'h'), Card('9', 'c')]
        result = HandEvaluator.evaluate_hand(hole, community)
        self.assertEqual(result, HandRank.PAIR)

    def test_high_card(self):
        hole = [Card('K', 'h'), Card('Q', 's')]
        community = [Card('J', 'd'), Card('9', 'h'), Card('7', 'c')]
        result = HandEvaluator.evaluate_hand(hole, community)
        self.assertEqual(result, HandRank.HIGH_CARD)

    def test_seven_card_evaluation(self):
        hole = [Card('A', 'h'), Card('A', 's')]
        community = [Card('A', 'd'), Card('K', 'h'), Card('K', 's'), Card('Q', 'c'), Card('J', 'd')]
        result = HandEvaluator.evaluate_hand(hole, community)
        self.assertEqual(result, HandRank.FULL_HOUSE)

    def test_flush_over_straight(self):
        hole = [Card('9', 'h'), Card('8', 'h')]
        community = [Card('7', 'h'), Card('6', 'c'), Card('5', 'h'), Card('3', 'h'), Card('2', 'd')]
        result = HandEvaluator.evaluate_hand(hole, community)
        self.assertEqual(result, HandRank.FLUSH)

    def test_preflop_pair(self):
        hole = [Card('A', 'h'), Card('A', 's')]
        community = []
        result = HandEvaluator.evaluate_hand(hole, community)
        self.assertEqual(result, HandRank.PAIR)

    def test_preflop_high_card(self):
        hole = [Card('A', 'h'), Card('K', 's')]
        community = []
        result = HandEvaluator.evaluate_hand(hole, community)
        self.assertEqual(result, HandRank.HIGH_CARD)

    def test_flop_only(self):
        hole = [Card('A', 'h'), Card('K', 's')]
        community = [Card('A', 'd'), Card('K', 'h'), Card('Q', 'c')]
        result = HandEvaluator.evaluate_hand(hole, community)
        self.assertEqual(result, HandRank.TWO_PAIR)

if __name__ == '__main__':
    unittest.main()
