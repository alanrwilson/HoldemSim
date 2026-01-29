import unittest
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.core.card import Card
from src.core.draw_evaluator import DrawEvaluator, DrawType

class TestDrawEvaluator(unittest.TestCase):
    def test_flush_draw(self):
        hole = [Card('A', 'h'), Card('K', 'h')]
        community = [Card('9', 'h'), Card('5', 'h'), Card('2', 'c')]
        draws = DrawEvaluator.evaluate_draws(hole, community)
        self.assertIn(DrawType.FLUSH_DRAW, draws)

    def test_no_flush_draw_with_flush(self):
        hole = [Card('A', 'h'), Card('K', 'h')]
        community = [Card('9', 'h'), Card('5', 'h'), Card('2', 'h')]
        draws = DrawEvaluator.evaluate_draws(hole, community)
        self.assertNotIn(DrawType.FLUSH_DRAW, draws)

    def test_backdoor_flush_draw(self):
        hole = [Card('A', 'h'), Card('K', 'h')]
        community = [Card('9', 'h'), Card('5', 'c'), Card('2', 'd')]
        draws = DrawEvaluator.evaluate_draws(hole, community)
        self.assertIn(DrawType.BACKDOOR_FLUSH, draws)

    def test_open_ended_straight_draw(self):
        hole = [Card('9', 'h'), Card('8', 's')]
        community = [Card('7', 'd'), Card('6', 'c'), Card('2', 'h')]
        draws = DrawEvaluator.evaluate_draws(hole, community)
        self.assertIn(DrawType.OESD, draws)

    def test_gutshot_straight_draw(self):
        hole = [Card('9', 'h'), Card('8', 's')]
        community = [Card('6', 'd'), Card('5', 'c'), Card('2', 'h')]
        draws = DrawEvaluator.evaluate_draws(hole, community)
        self.assertIn(DrawType.GUTSHOT, draws)

    def test_two_overcards(self):
        hole = [Card('A', 'h'), Card('K', 's')]
        community = [Card('9', 'd'), Card('7', 'c'), Card('2', 'h')]
        draws = DrawEvaluator.evaluate_draws(hole, community)
        self.assertIn(DrawType.TWO_OVERCARDS, draws)

    def test_one_overcard(self):
        hole = [Card('A', 'h'), Card('9', 's')]
        community = [Card('K', 'd'), Card('7', 'c'), Card('2', 'h')]
        draws = DrawEvaluator.evaluate_draws(hole, community)
        self.assertIn(DrawType.OVERCARDS, draws)

    def test_no_overcards(self):
        hole = [Card('9', 'h'), Card('8', 's')]
        community = [Card('A', 'd'), Card('K', 'c'), Card('Q', 'h')]
        draws = DrawEvaluator.evaluate_draws(hole, community)
        self.assertNotIn(DrawType.TWO_OVERCARDS, draws)
        self.assertNotIn(DrawType.OVERCARDS, draws)

    def test_backdoor_straight_draw(self):
        hole = [Card('9', 'h'), Card('7', 's')]
        community = [Card('5', 'd'), Card('2', 'c'), Card('A', 'h')]
        draws = DrawEvaluator.evaluate_draws(hole, community)
        self.assertIn(DrawType.BACKDOOR_STRAIGHT, draws)

    def test_multiple_draws(self):
        hole = [Card('A', 'h'), Card('K', 'h')]
        community = [Card('Q', 'h'), Card('J', 'h'), Card('2', 'c')]
        draws = DrawEvaluator.evaluate_draws(hole, community)
        # Should have flush draw and OESD
        self.assertIn(DrawType.FLUSH_DRAW, draws)
        self.assertIn(DrawType.OESD, draws)

    def test_no_draws_with_less_than_3_community_cards(self):
        hole = [Card('A', 'h'), Card('K', 'h')]
        community = [Card('Q', 'h')]
        draws = DrawEvaluator.evaluate_draws(hole, community)
        self.assertEqual(len(draws), 0)

if __name__ == '__main__':
    unittest.main()
