class Round():
    def __init__(self, players) -> None:
        self.players = players
        self.pile = []
        self.active_cards = {}

    def __str__(self):
        pile_string = ''
        for card in self.pile:
            pile_string += str(card) + '| '
        return pile_string

    def settle_win(self, player):
        player.hand.extend(self.pile)
        print(f'{player.name} has won the round and has {len(player.hand)} cards in hand')

    def determine_round_winner(self):
        max_value = -1
        round_winner_player = None
        print(f'Current Pile: {self}')
        for player_name, details in self.active_cards.items():
            print(player_name)
            print(details["card"])
            if details["card"].value == max_value:
                print("It's a WAR")
                self.active_cards = {}
                return False
            elif details["card"].value > max_value:
                round_winner_player = details["player_profile"]
                max_value = details["card"].value
        self.settle_win(round_winner_player)
        return True

    def play_round(self):
        is_round_over = False
        while not is_round_over:
            for player in self.players:
                card = player.play_card()
                if card == None:
                    return True
                self.pile.append(card)
                self.active_cards[player.name] = {
                    "card": card,
                    "player_profile": player
                }
            is_round_over = self.determine_round_winner()

