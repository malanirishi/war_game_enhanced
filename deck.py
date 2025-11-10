from card import Card
import random
from constants import RANK_TO_VALUE_DICT, SUITS


class Deck():
    def __init__(self):
        self.cards = []
        self.create_deck()
        random.shuffle(self.cards)

    def create_deck(self):
        for suit in SUITS:
            for rank in RANK_TO_VALUE_DICT.keys():
                self.cards.append(Card(suit, rank))
    
    def __str__(self) -> str:
        deck_string = ''
        for card in self.cards:
            deck_string += card + '\n'
        return deck_string


