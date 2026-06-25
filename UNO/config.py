import flet as ft

RED = ft.Colors.RED_600
GREEN = ft.Colors.GREEN_600
BLUE = ft.Colors.BLUE_600
YELLOW = ft.Colors.YELLOW_700

COLORS = ["Red", "Green", "Blue", "Yellow"]
COLOR_MAP = {
    "Red": RED,
    "Green": GREEN,
    "Blue": BLUE,
    "Yellow": YELLOW,
    "Wild": ft.Colors.BLACK87,
}

NUMBERS = ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9"]
ACTIONS = ["Skip", "Reverse", "Draw Two"]
WILDS = ["Wild", "Wild Draw Four"]

VALUE_DISPLAY = {
    "Skip": "SKIP",
    "Reverse": "REV",
    "Draw Two": "+2",
    "Wild": "WILD",
    "Wild Draw Four": "+4",
}

COLOR_PT = {
    "Red": "Vermelho",
    "Green": "Verde",
    "Blue": "Azul",
    "Yellow": "Amarelo",
    "Wild": "Coringa",
}

VALUE_PT = {
    "Skip": "Salta",
    "Reverse": "Inverte",
    "Draw Two": "+2",
    "Wild": "Coringa",
    "Wild Draw Four": "+4",
}

BG_COLOR = "#1a1a2e"
CARD_WIDTH = 90
CARD_HEIGHT = 130
SMALL_CARD_WIDTH = 70
SMALL_CARD_HEIGHT = 100
GOLD = ft.Colors.AMBER_500
HAND_CARD_WIDTH = 85
HAND_CARD_HEIGHT = 125
