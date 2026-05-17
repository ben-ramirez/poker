from card import Card


class Deck:
    def __init__(self):
        self.cards = []
        self.initialize_deck()

    def initialize_deck(self):
        suits = ['Spades', 'Hearts', 'Diamonds', 'Clubs']
        ranks = [range(2, 15)]  # 2-10, J=11, Q=12, K=13, A=14
        for suits in suits:
            for rank in ranks:
                self.cards.append(Card(rank, suits))

    def shuffle(self):
        import random
        random.shuffle(self.cards)



