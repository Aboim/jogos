import random
from .cards import Card


def create_deck():
    cards = []
    for color in ["Red", "Green", "Blue", "Yellow"]:
        cards.append(Card(color, "0"))
        for _ in range(2):
            for value in ["1", "2", "3", "4", "5", "6", "7", "8", "9",
                          "Skip", "Reverse", "Draw Two"]:
                cards.append(Card(color, value))
    for _ in range(4):
        cards.append(Card("Wild", "Wild"))
        cards.append(Card("Wild", "Wild Draw Four"))
    random.shuffle(cards)
    return cards


def reshuffle_discard(deck, discard_pile):
    top = discard_pile.pop()
    deck.extend(discard_pile)
    discard_pile.clear()
    discard_pile.append(top)
    random.shuffle(deck)
