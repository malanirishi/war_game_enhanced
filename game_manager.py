from deck import Deck
from player import Player
from round import Round

class GameManager():
    def __init__(self) -> None:
        self.deck = Deck()
        self.players = self.init_players()
    
    def init_players(self):
        player_1_name = input("Player 1, input your name: ")
        player_2_name = input("Player 2, input your name: ")
        players = (Player(player_1_name), Player(player_2_name))
        for player in players:
            player.deal_cards(self.deck.cards[:26])
            del self.deck.cards[:26]
        return players
    
    def play_game(self):
        is_game_over = False
        while not is_game_over:
            print("STARTING NEW ROUND. GET READY!!!")
            input("press a key to continue")
            round = Round(self.players)
            is_game_over = round.play_round()
        