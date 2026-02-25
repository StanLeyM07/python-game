# ai.py

import random
from collections import defaultdict

MOVES = ["rock", "paper", "scissors"]

class RandomAI:
    def choose(self):
        return random.choice(MOVES)


class FrequencyAI:
    def __init__(self):
        self.history = []

    def choose(self):
        if not self.history:
            return random.choice(MOVES)

        most_common = max(set(self.history), key=self.history.count)

        counter = {
            "rock": "paper",
            "paper": "scissors",
            "scissors": "rock"
        }

        return counter[most_common]

    def update(self, player_move):
        self.history.append(player_move)


class MarkovAI:
    def __init__(self):
        self.transitions = defaultdict(lambda: defaultdict(int))
        self.last_move = None

    def choose(self):
        if self.last_move is None:
            return random.choice(MOVES)

        next_moves = self.transitions[self.last_move]

        if not next_moves:
            return random.choice(MOVES)

        predicted = max(next_moves, key=next_moves.get)

        counter = {
            "rock": "paper",
            "paper": "scissors",
            "scissors": "rock"
        }

        return counter[predicted]

    def update(self, player_move):
        if self.last_move is not None:
            self.transitions[self.last_move][player_move] += 1

        self.last_move = player_move