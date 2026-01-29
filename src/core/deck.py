import random
from src.core.card import Card
from src.utils.constants import RANKS, SUITS

class Deck:
    def __init__(self, exclude_cards=None):
        self.cards = []
        exclude_set = set(exclude_cards) if exclude_cards else set()

        for rank in RANKS:
            for suit in SUITS:
                card = Card(rank, suit)
                if card not in exclude_set:
                    self.cards.append(card)

    def shuffle(self):
        random.shuffle(self.cards)

    def deal(self, num_cards=1):
        if num_cards > len(self.cards):
            raise ValueError(f"Cannot deal {num_cards} cards, only {len(self.cards)} remaining")
        dealt = self.cards[:num_cards]
        self.cards = self.cards[num_cards:]
        return dealt if num_cards > 1 else dealt[0]

    def remaining(self):
        return len(self.cards)

    def reset(self, exclude_cards=None):
        self.__init__(exclude_cards)
