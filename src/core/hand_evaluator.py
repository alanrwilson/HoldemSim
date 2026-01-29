from collections import Counter
from src.utils.constants import HandRank, RANK_VALUES

class HandEvaluator:
    @staticmethod
    def evaluate_hand(hole_cards, community_cards):
        all_cards = hole_cards + community_cards

        if len(all_cards) < 5:
            if len(all_cards) >= 2:
                ranks = [card.rank for card in all_cards]
                rank_counts = Counter(ranks)
                if 2 in rank_counts.values():
                    return HandRank.PAIR
            return HandRank.HIGH_CARD

        ranks = [card.rank for card in all_cards]
        suits = [card.suit for card in all_cards]
        values = sorted([card.value() for card in all_cards], reverse=True)

        rank_counts = Counter(ranks)
        suit_counts = Counter(suits)

        is_flush = any(count >= 5 for count in suit_counts.values())
        is_straight, straight_high = HandEvaluator._check_straight(values)

        if is_flush and is_straight:
            flush_suit = [suit for suit, count in suit_counts.items() if count >= 5][0]
            flush_cards = [card for card in all_cards if card.suit == flush_suit]
            flush_values = sorted([card.value() for card in flush_cards], reverse=True)
            is_straight_flush, sf_high = HandEvaluator._check_straight(flush_values)

            if is_straight_flush:
                if sf_high == 14:
                    return HandRank.ROYAL_FLUSH
                return HandRank.STRAIGHT_FLUSH

        count_values = sorted(rank_counts.values(), reverse=True)

        if 4 in count_values:
            return HandRank.FOUR_OF_A_KIND

        if 3 in count_values and 2 in count_values:
            return HandRank.FULL_HOUSE

        if is_flush:
            return HandRank.FLUSH

        if is_straight:
            return HandRank.STRAIGHT

        if 3 in count_values:
            return HandRank.THREE_OF_A_KIND

        pair_count = sum(1 for count in count_values if count == 2)
        if pair_count >= 2:
            return HandRank.TWO_PAIR

        if 2 in count_values:
            return HandRank.PAIR

        return HandRank.HIGH_CARD

    @staticmethod
    def _check_straight(values):
        unique_values = sorted(set(values), reverse=True)

        for i in range(len(unique_values) - 4):
            if unique_values[i] - unique_values[i+4] == 4:
                return True, unique_values[i]

        if 14 in unique_values and 5 in unique_values and 4 in unique_values and 3 in unique_values and 2 in unique_values:
            return True, 5

        return False, 0
