import random
from .cards import Card
from .deck import create_deck, reshuffle_discard
from .player import Player, AIPlayer
from config import COLOR_PT


def _conj(nome, verbo_tu, verbo_ele):
    return verbo_tu if nome == "Tu" else f"{nome} {verbo_ele}"


class UNOGame:
    def __init__(self):
        self.players = []
        self.deck = []
        self.discard_pile = []
        self.current_player_index = 0
        self.direction = 1
        self.current_color = None
        self.game_over = False
        self.winner = None
        self.pending_draw = 0
        self.num_players = 0
        self.last_event = ""
        self.must_draw_penalty = False

    def setup(self, human_name, num_players=4):
        self.players = [Player(human_name, is_human=True)]
        ai_names = ["Bot Ana", "Bot Ze", "Bot Mia", "Bot Rui"]
        for i in range(num_players - 1):
            self.players.append(AIPlayer(ai_names[i]))

        self.deck = create_deck()
        self.discard_pile = []
        self.current_player_index = 0
        self.direction = 1
        self.game_over = False
        self.winner = None
        self.pending_draw = 0
        self.num_players = num_players
        self.last_event = ""

        for _ in range(7):
            for player in self.players:
                player.draw(self.deck)

        self._start_discard()

    def _start_discard(self):
        while True:
            card = self.deck.pop()
            self.discard_pile.append(card)
            if card.color != "Wild" and card.value in ("0", "1", "2", "3", "4",
                                                       "5", "6", "7", "8", "9"):
                self.current_color = card.color
                break
            self.deck.insert(0, card)
            random.shuffle(self.deck)

    @property
    def current_player(self):
        return self.players[self.current_player_index]

    @property
    def top_card(self):
        return self.discard_pile[-1]

    @property
    def human_player(self):
        return self.players[0]

    def advance_player(self):
        self.current_player_index = (
            self.current_player_index + self.direction
        ) % len(self.players)

    def draw_card(self, player):
        if len(self.deck) == 0:
            reshuffle_discard(self.deck, self.discard_pile)
        if self.deck:
            player.draw(self.deck)
            self.last_event = _conj(player.name, "compras uma carta", "compra uma carta")
            self.advance_player()
            return True
        return False

    def play_card(self, player, card, chosen_color=None):
        if not any(c.color == card.color and c.value == card.value
                   for c in player.hand):
            return False

        top = self.top_card
        if not card.matches(top, self.current_color):
            return False

        player.remove_card(card)
        self.discard_pile.append(card)

        if card.value == "Skip":
            self.last_event = _conj(player.name, f"jogas {card} - SALTA!", f"joga {card} - SALTA!")
            self.advance_player()
        elif card.value == "Reverse":
            self.last_event = _conj(player.name, f"jogas {card} - INVERTE!", f"joga {card} - INVERTE!")
            self.direction *= -1
            if len(self.players) == 2:
                self.advance_player()
            self.advance_player()
        elif card.value == "Draw Two":
            self.last_event = _conj(player.name, f"jogas {card}!", f"joga {card}!")
            self.advance_player()
            victim = self.current_player
            for _ in range(2):
                if len(self.deck) == 0:
                    reshuffle_discard(self.deck, self.discard_pile)
                if self.deck:
                    victim.draw(self.deck)
            self.last_event += _conj(victim.name, "  compras 2", f"  {victim.name} compra 2")
            self.advance_player()
        elif card.value == "Wild":
            self.last_event = _conj(player.name,
                f"jogas CORINGA -> {COLOR_PT.get(chosen_color, chosen_color)}",
                f"joga CORINGA -> {COLOR_PT.get(chosen_color, chosen_color)}")
            self.current_color = chosen_color
            self.advance_player()
        elif card.value == "Wild Draw Four":
            self.last_event = _conj(player.name,
                f"jogas +4 CORINGA -> {COLOR_PT.get(chosen_color, chosen_color)}",
                f"joga +4 CORINGA -> {COLOR_PT.get(chosen_color, chosen_color)}")
            self.current_color = chosen_color
            self.advance_player()
            victim = self.current_player
            for _ in range(4):
                if len(self.deck) == 0:
                    reshuffle_discard(self.deck, self.discard_pile)
                if self.deck:
                    victim.draw(self.deck)
            self.last_event += _conj(victim.name, "  compras 4", f"  {victim.name} compra 4")
            self.advance_player()
        else:
            self.last_event = _conj(player.name, f"jogas {card}", f"joga {card}")
            self.current_color = card.color
            self.advance_player()

        if player.has_won():
            self.game_over = True
            self.winner = player
            self.last_event = _conj(player.name, "ganhaste!", f"{player.name} ganhou!")
            return True

        return True

    def play_multiple(self, player, cards, wild_color=None):
        if not cards:
            return False
        if len(cards) == 1:
            return self.play_card(player, cards[0], wild_color)

        def _sort_key(c):
            if c.color == self.current_color:
                return 0
            if c.is_wild:
                return 2
            return 1

        ordered = sorted(cards, key=_sort_key)

        for card in ordered[:-1]:
            player.remove_card(card)
            self.discard_pile.append(card)
            if not card.is_wild:
                self.current_color = card.color

        last = ordered[-1]
        result = self.play_card(player, last, wild_color)

        extras = ", ".join(str(c) for c in ordered[:-1])
        base = _conj(player.name,
                     f"jogas {extras} + {last}",
                     f"joga {extras} + {last}")
        self.last_event = base
        return result

    def call_uno(self, player):
        player.uno_called = True
        self.last_event = _conj(player.name, "dizes UNO!", f"{player.name} diz UNO!")

    def check_uno_violation(self, player):
        if player.hand_size() == 1 and not player.uno_called:
            for _ in range(2):
                self.draw_card(player)
            self.last_event = _conj(player.name,
                "esqueceste o UNO! Compras 2 cartas de penalidade",
                f"{player.name} esqueceu o UNO! Compra 2 cartas de penalidade")
            return True
        return False
