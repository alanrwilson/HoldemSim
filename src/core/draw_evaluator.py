from collections import Counter
from src.utils.constants import RANK_VALUES

class DrawType:
    FLUSH_DRAW = "Flush Draw"
    OESD = "Open-Ended Straight Draw"
    GUTSHOT = "Gutshot Straight Draw"
    BACKDOOR_FLUSH = "Backdoor Flush Draw"
    BACKDOOR_STRAIGHT = "Backdoor Straight Draw"
    OVERCARDS = "Overcards"
    PAIR_DRAW = "Pair Draw"
    TWO_OVERCARDS = "Two Overcards"

class DrawEvaluator:
    @staticmethod
    def evaluate_draws(hole_cards, community_cards):
        """
        Evaluate what draws are available.
        Returns a list of draw types present.
        """
        if len(community_cards) < 3:
            return []

        draws = []
        all_cards = hole_cards + community_cards

        # Check flush draws
        flush_draw = DrawEvaluator._check_flush_draw(all_cards)
        if flush_draw == 4:
            draws.append(DrawType.FLUSH_DRAW)
        elif flush_draw == 3 and len(community_cards) < 5:
            draws.append(DrawType.BACKDOOR_FLUSH)

        # Check straight draws
        straight_draw_type = DrawEvaluator._check_straight_draw(all_cards, len(community_cards))
        if straight_draw_type:
            draws.append(straight_draw_type)

        # Check overcards (only makes sense on flop/turn)
        if len(community_cards) <= 4:
            overcards = DrawEvaluator._check_overcards(hole_cards, community_cards)
            if overcards == 2:
                draws.append(DrawType.TWO_OVERCARDS)
            elif overcards == 1:
                draws.append(DrawType.OVERCARDS)

        return draws

    @staticmethod
    def _check_flush_draw(cards):
        """
        Returns the max number of cards of the same suit.
        4 = flush draw, 3 = backdoor flush draw
        """
        suits = [card.suit for card in cards]
        suit_counts = Counter(suits)
        return max(suit_counts.values())

    @staticmethod
    def _check_straight_draw(cards, num_community_cards):
        """
        Check for straight draws.
        Returns OESD, GUTSHOT, BACKDOOR_STRAIGHT, or None
        """
        values = sorted(set([card.value() for card in cards]))

        # Add ace low possibility
        if 14 in values:
            values_with_low_ace = sorted(set(values + [1]))
        else:
            values_with_low_ace = values

        # Check for open-ended straight draw (4 consecutive cards)
        oesd_found = DrawEvaluator._check_oesd(values) or DrawEvaluator._check_oesd(values_with_low_ace)
        if oesd_found:
            return DrawType.OESD

        # Check for gutshot (4 cards with one gap that would make straight)
        gutshot_found = DrawEvaluator._check_gutshot(values) or DrawEvaluator._check_gutshot(values_with_low_ace)
        if gutshot_found:
            return DrawType.GUTSHOT

        # Check for backdoor straight draw (3 cards in a 4-card span)
        if num_community_cards < 5:
            backdoor_found = DrawEvaluator._check_backdoor_straight(values)
            if backdoor_found:
                return DrawType.BACKDOOR_STRAIGHT

        return None

    @staticmethod
    def _check_oesd(values):
        """Check for 4 consecutive cards (open-ended straight draw)"""
        if len(values) < 4:
            return False

        for i in range(len(values) - 3):
            if values[i+3] - values[i] == 3:
                return True
        return False

    @staticmethod
    def _check_gutshot(values):
        """Check for gutshot straight draw (4 cards with one gap)"""
        if len(values) < 4:
            return False

        # Check all combinations of 4 cards
        for i in range(len(values) - 3):
            span = values[i+3] - values[i]
            # For a gutshot, we need exactly 4 cards spanning 5 ranks (one gap)
            if span == 4:
                # Make sure we have exactly 4 cards in this range
                cards_in_range = [v for v in values if values[i] <= v <= values[i+3]]
                if len(cards_in_range) == 4:
                    return True
        return False

    @staticmethod
    def _check_backdoor_straight(values):
        """Check for backdoor straight draw (3 cards that could runner-runner into straight)"""
        if len(values) < 3:
            return False

        # Check if any 3 cards are within a 4-card span (can become OESD with one card)
        for i in range(len(values) - 2):
            if values[i+2] - values[i] <= 4:
                return True
        return False

    @staticmethod
    def _check_overcards(hole_cards, community_cards):
        """
        Count how many hole cards are higher than the highest community card.
        """
        if not community_cards:
            return 0

        board_high = max(card.value() for card in community_cards)
        overcards = sum(1 for card in hole_cards if card.value() > board_high)
        return overcards

    @staticmethod
    def get_draw_description(draw_type):
        """Get a description of what the draw means"""
        descriptions = {
            DrawType.FLUSH_DRAW: "4 cards to a flush (need 1 more)",
            DrawType.OESD: "4 consecutive cards (8 outs to straight)",
            DrawType.GUTSHOT: "Inside straight draw (4 outs)",
            DrawType.BACKDOOR_FLUSH: "3 suited cards (need 2 more for flush)",
            DrawType.BACKDOOR_STRAIGHT: "3-card straight possibility (need 2 more)",
            DrawType.OVERCARDS: "1 hole card higher than board",
            DrawType.TWO_OVERCARDS: "Both hole cards higher than board",
            DrawType.PAIR_DRAW: "Can make a pair with overcards"
        }
        return descriptions.get(draw_type, "")
