class Card:
    def __init__(self, color, value):
        self.color = color
        self.value = value

    def __str__(self):
        from config import COLOR_PT, VALUE_PT
        cor = COLOR_PT.get(self.color, self.color)
        val = VALUE_PT.get(self.value, self.value)
        if self.color == "Wild":
            return val
        return f"{cor} {val}"

    def __repr__(self):
        return self.__str__()

    def __eq__(self, other):
        if not isinstance(other, Card):
            return False
        return self.color == other.color and self.value == other.value

    def matches(self, top_card, current_color=None):
        if self.color == "Wild":
            return True
        if current_color and self.color == current_color:
            return True
        if self.color == top_card.color:
            return True
        if self.value == top_card.value:
            return True
        return False

    @property
    def is_wild(self):
        return self.color == "Wild"

    @property
    def is_action(self):
        return self.value in ("Skip", "Reverse", "Draw Two", "Wild Draw Four")

    @property
    def score(self):
        if self.value in ("Skip", "Reverse", "Draw Two"):
            return 20
        if self.value in ("Wild", "Wild Draw Four"):
            return 50
        return int(self.value)
