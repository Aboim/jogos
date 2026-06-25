import os

_CARDS_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)),
                          "assets", "cards")

_CARD_PATH = {
    ("Red", "0"):       os.path.join(_CARDS_DIR, "red_0.png"),
    ("Red", "1"):       os.path.join(_CARDS_DIR, "red_1.png"),
    ("Red", "2"):       os.path.join(_CARDS_DIR, "red_2.png"),
    ("Red", "3"):       os.path.join(_CARDS_DIR, "red_3.png"),
    ("Red", "4"):       os.path.join(_CARDS_DIR, "red_4.png"),
    ("Red", "5"):       os.path.join(_CARDS_DIR, "red_5.png"),
    ("Red", "6"):       os.path.join(_CARDS_DIR, "red_6.png"),
    ("Red", "7"):       os.path.join(_CARDS_DIR, "red_7.png"),
    ("Red", "8"):       os.path.join(_CARDS_DIR, "red_8.png"),
    ("Red", "9"):       os.path.join(_CARDS_DIR, "red_9.png"),
    ("Red", "Skip"):    os.path.join(_CARDS_DIR, "red_skip.png"),
    ("Red", "Reverse"): os.path.join(_CARDS_DIR, "red_reverse.png"),
    ("Red", "Draw Two"): os.path.join(_CARDS_DIR, "red_%2B2.png"),

    ("Green", "0"):       os.path.join(_CARDS_DIR, "green_0.png"),
    ("Green", "1"):       os.path.join(_CARDS_DIR, "green_1.png"),
    ("Green", "2"):       os.path.join(_CARDS_DIR, "green_2.png"),
    ("Green", "3"):       os.path.join(_CARDS_DIR, "green_3.png"),
    ("Green", "4"):       os.path.join(_CARDS_DIR, "green_4.png"),
    ("Green", "5"):       os.path.join(_CARDS_DIR, "green_5.png"),
    ("Green", "6"):       os.path.join(_CARDS_DIR, "green_6.png"),
    ("Green", "7"):       os.path.join(_CARDS_DIR, "green_7.png"),
    ("Green", "8"):       os.path.join(_CARDS_DIR, "green_8.png"),
    ("Green", "9"):       os.path.join(_CARDS_DIR, "green_9.png"),
    ("Green", "Skip"):    os.path.join(_CARDS_DIR, "green_skip.png"),
    ("Green", "Reverse"): os.path.join(_CARDS_DIR, "green_reverse.png"),
    ("Green", "Draw Two"): os.path.join(_CARDS_DIR, "green_%2B2.png"),

    ("Blue", "0"):       os.path.join(_CARDS_DIR, "blue_0.png"),
    ("Blue", "1"):       os.path.join(_CARDS_DIR, "blue_1.png"),
    ("Blue", "2"):       os.path.join(_CARDS_DIR, "blue_2.png"),
    ("Blue", "3"):       os.path.join(_CARDS_DIR, "blue_3.png"),
    ("Blue", "4"):       os.path.join(_CARDS_DIR, "blue_4.png"),
    ("Blue", "5"):       os.path.join(_CARDS_DIR, "blue_5.png"),
    ("Blue", "6"):       os.path.join(_CARDS_DIR, "blue_6.png"),
    ("Blue", "7"):       os.path.join(_CARDS_DIR, "blue_7.png"),
    ("Blue", "8"):       os.path.join(_CARDS_DIR, "blue_8.png"),
    ("Blue", "9"):       os.path.join(_CARDS_DIR, "blue_9.png"),
    ("Blue", "Skip"):    os.path.join(_CARDS_DIR, "blue_skip.png"),
    ("Blue", "Reverse"): os.path.join(_CARDS_DIR, "blue_reverse.png"),
    ("Blue", "Draw Two"): os.path.join(_CARDS_DIR, "blue_%2B2.png"),

    ("Yellow", "0"):       os.path.join(_CARDS_DIR, "yellow_0.png"),
    ("Yellow", "1"):       os.path.join(_CARDS_DIR, "yellow_1.png"),
    ("Yellow", "2"):       os.path.join(_CARDS_DIR, "yellow_2.png"),
    ("Yellow", "3"):       os.path.join(_CARDS_DIR, "yellow_3.png"),
    ("Yellow", "4"):       os.path.join(_CARDS_DIR, "yellow_4.png"),
    ("Yellow", "5"):       os.path.join(_CARDS_DIR, "yellow_5.png"),
    ("Yellow", "6"):       os.path.join(_CARDS_DIR, "yellow_6.png"),
    ("Yellow", "7"):       os.path.join(_CARDS_DIR, "yellow_7.png"),
    ("Yellow", "8"):       os.path.join(_CARDS_DIR, "yellow_8.png"),
    ("Yellow", "9"):       os.path.join(_CARDS_DIR, "yellow_9.png"),
    ("Yellow", "Skip"):    os.path.join(_CARDS_DIR, "yellow_skip.png"),
    ("Yellow", "Reverse"): os.path.join(_CARDS_DIR, "yellow_reverse.png"),
    ("Yellow", "Draw Two"): os.path.join(_CARDS_DIR, "yellow_%2B2.png"),

    ("Wild", "Wild"):           os.path.join(_CARDS_DIR, "black_wildcard.png"),
    ("Wild", "Wild Draw Four"): os.path.join(_CARDS_DIR, "black_%2B4.png"),
}

_CARD_BACK_PATH = os.path.join(_CARDS_DIR, "back.png")

_bytes_cache = {}


def card_to_bytes(card):
    cache_key = f"bytes_{card.color}_{card.value}"
    if cache_key in _bytes_cache:
        return _bytes_cache[cache_key]
    path = _CARD_PATH.get((card.color, card.value))
    if path and os.path.exists(path):
        with open(path, "rb") as f:
            data = f.read()
        _bytes_cache[cache_key] = data
        return data
    return b""


def card_back_to_bytes():
    if "back_bytes" in _bytes_cache:
        return _bytes_cache["back_bytes"]
    if os.path.exists(_CARD_BACK_PATH):
        with open(_CARD_BACK_PATH, "rb") as f:
            data = f.read()
        _bytes_cache["back_bytes"] = data
        return data
    return b""
