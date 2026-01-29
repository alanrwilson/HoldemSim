from src.utils.constants import RANK_VALUES, RANKS, SUITS

class Card:
    def __init__(self, rank, suit):
        if rank not in RANKS:
            raise ValueError(f"Invalid rank: {rank}. Must be one of {RANKS}")
        if suit not in SUITS:
            raise ValueError(f"Invalid suit: {suit}. Must be one of {SUITS}")
        self.rank = rank
        self.suit = suit

    @classmethod
    def from_string(cls, card_str):
        if len(card_str) != 2:
            raise ValueError(f"Card string must be 2 characters, got: {card_str}")
        rank = card_str[0].upper()
        suit = card_str[1].lower()
        return cls(rank, suit)

    def value(self):
        return RANK_VALUES[self.rank]

    def __eq__(self, other):
        if not isinstance(other, Card):
            return False
        return self.rank == other.rank and self.suit == other.suit

    def __hash__(self):
        return hash((self.rank, self.suit))

    def __repr__(self):
        return f"{self.rank}{self.suit}"

    def __str__(self):
        return f"{self.rank}{self.suit}"
