class Player:
    def __init__(self, name, is_human=False):
        self.name = name
        self.hand = []
        self.is_human = is_human
        self.uno_called = False

    def draw(self, deck):
        if deck:
            self.hand.append(deck.pop())
            if len(self.hand) > 1:
                self.uno_called = False

    def remove_card(self, card):
        for i, c in enumerate(self.hand):
            if c.color == card.color and c.value == card.value:
                self.hand.pop(i)
                return True
        return False

    def has_won(self):
        return len(self.hand) == 0

    def hand_size(self):
        return len(self.hand)

    def playable_cards(self, top_card, current_color):
        return [c for c in self.hand if c.matches(top_card, current_color)]

    def has_playable(self, top_card, current_color):
        return any(c.matches(top_card, current_color) for c in self.hand)

    def same_value_cards(self, card, top_card, current_color):
        same = [c for c in self.hand if c.value == card.value and c.color != "Wild"]
        if any(c.matches(top_card, current_color) for c in same):
            return same
        return []


class AIPlayer(Player):
    def __init__(self, name):
        super().__init__(name, is_human=False)

    def choose_card(self, top_card, current_color):
        playable = self.playable_cards(top_card, current_color)
        if not playable:
            return None

        action_cards = [c for c in playable if c.is_action]
        if action_cards:
            return action_cards[0]

        color_matches = [c for c in playable if c.color == current_color]
        if color_matches:
            return color_matches[0]

        value_matches = [c for c in playable if c.value == top_card.value]
        if value_matches:
            return value_matches[0]

        return playable[0]

    def choose_multiple(self, top_card, current_color):
        from collections import defaultdict
        groups = defaultdict(list)
        for c in self.hand:
            if c.color != "Wild" and c.matches(top_card, current_color):
                groups[c.value].append(c)

        if not groups:
            return None

        best_value = max(groups, key=lambda v: len(groups[v]))
        candidates = groups[best_value]
        if len(candidates) >= 2:
            return candidates
        return None

    def choose_wild_color(self):
        color_counts = {"Red": 0, "Green": 0, "Blue": 0, "Yellow": 0}
        for card in self.hand:
            if card.color != "Wild":
                color_counts[card.color] += 1
        return max(color_counts, key=color_counts.get)
