import unittest
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.core.card import Card

class TestCard(unittest.TestCase):
    def test_card_creation(self):
        card = Card('A', 'h')
        self.assertEqual(card.rank, 'A')
        self.assertEqual(card.suit, 'h')

    def test_card_from_string(self):
        card = Card.from_string('Kd')
        self.assertEqual(card.rank, 'K')
        self.assertEqual(card.suit, 'd')

    def test_card_value(self):
        self.assertEqual(Card('2', 'c').value(), 2)
        self.assertEqual(Card('T', 'h').value(), 10)
        self.assertEqual(Card('A', 's').value(), 14)

    def test_card_equality(self):
        card1 = Card('A', 'h')
        card2 = Card('A', 'h')
        card3 = Card('K', 'h')
        self.assertEqual(card1, card2)
        self.assertNotEqual(card1, card3)

    def test_card_hash(self):
        card1 = Card('A', 'h')
        card2 = Card('A', 'h')
        card_set = {card1, card2}
        self.assertEqual(len(card_set), 1)

    def test_invalid_rank(self):
        with self.assertRaises(ValueError):
            Card('X', 'h')

    def test_invalid_suit(self):
        with self.assertRaises(ValueError):
            Card('A', 'x')

    def test_card_string_representation(self):
        card = Card('Q', 's')
        self.assertEqual(str(card), 'Qs')

if __name__ == '__main__':
    unittest.main()
