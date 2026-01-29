import unittest
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.core.card import Card
from src.core.deck import Deck

class TestDeck(unittest.TestCase):
    def test_deck_initialization(self):
        deck = Deck()
        self.assertEqual(deck.remaining(), 52)

    def test_deck_with_exclusions(self):
        exclude = [Card('A', 'h'), Card('K', 'd')]
        deck = Deck(exclude_cards=exclude)
        self.assertEqual(deck.remaining(), 50)

    def test_deal_single_card(self):
        deck = Deck()
        card = deck.deal()
        self.assertIsInstance(card, Card)
        self.assertEqual(deck.remaining(), 51)

    def test_deal_multiple_cards(self):
        deck = Deck()
        cards = deck.deal(5)
        self.assertEqual(len(cards), 5)
        self.assertEqual(deck.remaining(), 47)

    def test_deal_too_many_cards(self):
        deck = Deck()
        with self.assertRaises(ValueError):
            deck.deal(53)

    def test_shuffle(self):
        deck1 = Deck()
        deck2 = Deck()
        deck1.shuffle()
        deck2.shuffle()
        # Very unlikely to have the same order after shuffling
        cards1 = [deck1.deal() for _ in range(10)]
        cards2 = [deck2.deal() for _ in range(10)]
        self.assertNotEqual(cards1, cards2)

    def test_deck_has_unique_cards(self):
        deck = Deck()
        all_cards = []
        while deck.remaining() > 0:
            all_cards.append(deck.deal())
        self.assertEqual(len(all_cards), 52)
        self.assertEqual(len(set(all_cards)), 52)

    def test_reset(self):
        deck = Deck()
        deck.deal(10)
        self.assertEqual(deck.remaining(), 42)
        deck.reset()
        self.assertEqual(deck.remaining(), 52)

if __name__ == '__main__':
    unittest.main()
