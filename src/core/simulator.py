from collections import defaultdict
from src.core.deck import Deck
from src.core.hand_evaluator import HandEvaluator
from src.core.draw_evaluator import DrawEvaluator
from src.utils.constants import HandRank

class SimulationResult:
    def __init__(self):
        self.flop_counts = defaultdict(int)
        self.turn_counts = defaultdict(int)
        self.river_counts = defaultdict(int)
        self.flop_draw_counts = defaultdict(int)
        self.turn_draw_counts = defaultdict(int)
        self.total_iterations = 0

    def add_result(self, flop_rank, turn_rank, river_rank, flop_draws=None, turn_draws=None):
        self.flop_counts[flop_rank] += 1
        self.turn_counts[turn_rank] += 1
        self.river_counts[river_rank] += 1

        if flop_draws:
            for draw in flop_draws:
                self.flop_draw_counts[draw] += 1

        if turn_draws:
            for draw in turn_draws:
                self.turn_draw_counts[draw] += 1

        self.total_iterations += 1

    def get_probabilities(self):
        if self.total_iterations == 0:
            return {}, {}, {}

        flop_probs = {rank: count / self.total_iterations
                      for rank, count in self.flop_counts.items()}
        turn_probs = {rank: count / self.total_iterations
                      for rank, count in self.turn_counts.items()}
        river_probs = {rank: count / self.total_iterations
                       for rank, count in self.river_counts.items()}

        for rank in HandRank:
            if rank not in flop_probs:
                flop_probs[rank] = 0.0
            if rank not in turn_probs:
                turn_probs[rank] = 0.0
            if rank not in river_probs:
                river_probs[rank] = 0.0

        return flop_probs, turn_probs, river_probs

    def get_draw_probabilities(self):
        if self.total_iterations == 0:
            return {}, {}

        flop_draw_probs = {draw: count / self.total_iterations
                           for draw, count in self.flop_draw_counts.items()}
        turn_draw_probs = {draw: count / self.total_iterations
                           for draw, count in self.turn_draw_counts.items()}

        return flop_draw_probs, turn_draw_probs

class MonteCarloSimulator:
    @staticmethod
    def simulate_probabilities(hole_cards, known_flop=None, known_turn=None,
                                known_river=None, num_simulations=10000):
        result = SimulationResult()

        known_community = []
        if known_flop:
            known_community.extend(known_flop)
        if known_turn:
            known_community.append(known_turn)
        if known_river:
            known_community.append(known_river)

        exclude_cards = hole_cards + known_community

        num_flop_cards = 0 if known_flop else 3
        num_turn_cards = 0 if known_turn else 1
        num_river_cards = 0 if known_river else 1

        for _ in range(num_simulations):
            deck = Deck(exclude_cards=exclude_cards)
            deck.shuffle()

            flop = list(known_flop) if known_flop else deck.deal(3)
            turn = known_turn if known_turn else deck.deal(1)
            river = known_river if known_river else deck.deal(1)

            flop_hand = HandEvaluator.evaluate_hand(hole_cards, flop)
            turn_hand = HandEvaluator.evaluate_hand(hole_cards, flop + [turn])
            river_hand = HandEvaluator.evaluate_hand(hole_cards, flop + [turn, river])

            flop_draws = DrawEvaluator.evaluate_draws(hole_cards, flop)
            turn_draws = DrawEvaluator.evaluate_draws(hole_cards, flop + [turn])

            result.add_result(flop_hand, turn_hand, river_hand, flop_draws, turn_draws)

        return result

    @staticmethod
    def get_probabilities_dict(hole_cards, known_flop=None, known_turn=None,
                               known_river=None, num_simulations=10000):
        result = MonteCarloSimulator.simulate_probabilities(
            hole_cards, known_flop, known_turn, known_river, num_simulations
        )
        hand_probs = result.get_probabilities()
        draw_probs = result.get_draw_probabilities()
        return hand_probs, draw_probs
