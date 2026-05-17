class Card:
    RANK_NAMES = {11: 'J', 12: 'Q', 13: 'K', 14: 'A'}
    SUIT_SYMBOLS = {'Spades': '♠', 'Hearts': '♥', 'Diamonds': '♦', 'Clubs': '♣'}

    def __init__(self, rank, suit):
        self.rank = rank
        self.suit = suit

    def __str__(self):
        rank_str = self.RANK_NAMES.get(self.rank, str(self.rank))
        suit_str = self.SUIT_SYMBOLS.get(self.suit, self.suit)
        return f"{rank_str}{suit_str}"

    def __repr__(self):
        return f"Card({self.rank}, {self.suit!r})"

c = Card(14, 'Diamonds')
print(c)
c2 = Card(11, 'Spades')
print(c2)