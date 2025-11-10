import random

class Player():
    def __init__(self, name):
        self.name = name
        self.hand = []
    
    def deal_cards(self, cards):
        self.hand = cards
    
    def play_card(self):
        if len(self.hand) == 0:
            print(f"{self.name} has 0 cards left")
            return None
        card = self.hand.pop(random.randrange(len(self.hand)))
        print(f"{self.name} has played {card}")
        return card

    def show_hand(self):
        print(f"{self.name}'s cards:")
        for card in self.hand:
            print(card)