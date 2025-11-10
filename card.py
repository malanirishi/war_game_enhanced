from constants import RANK_TO_VALUE_DICT


class Card():
    def __init__(self,  suit, rank):
        self.suit = suit
        self.rank = rank
        self.value = RANK_TO_VALUE_DICT[rank]

    def __str__(self):
        return f'{self.rank} of {self.suit}'