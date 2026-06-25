import flet as ft
from config import (
    COLOR_MAP, VALUE_DISPLAY, COLOR_PT,
    CARD_WIDTH, CARD_HEIGHT, SMALL_CARD_WIDTH, SMALL_CARD_HEIGHT,
    HAND_CARD_WIDTH, HAND_CARD_HEIGHT,
    BG_COLOR, GOLD
)
from src.card_renderer import card_to_bytes, card_back_to_bytes


def _card_image(card, width, height, disabled=False):
    data = card_to_bytes(card)
    return ft.Image(
        src=data,
        width=width,
        height=height,
        fit=ft.BoxFit.CONTAIN,
        opacity=0.5 if disabled else 1.0,
    )


def _card_back_image(width, height):
    data = card_back_to_bytes()
    return ft.Image(
        src=data,
        width=width,
        height=height,
        fit=ft.BoxFit.CONTAIN,
    )


def card_widget(card, face_down=False, small=False, disabled=False,
                on_click=None):
    w = SMALL_CARD_WIDTH if small else CARD_WIDTH
    h = SMALL_CARD_HEIGHT if small else CARD_HEIGHT

    if face_down:
        return ft.Container(
            content=_card_back_image(w, h),
            width=w, height=h,
            border_radius=10,
        )

    img = _card_image(card, w, h, disabled=disabled)
    if on_click:
        return ft.Container(
            content=img,
            width=w, height=h,
            border_radius=10,
            on_click=on_click,
        )
    return ft.Container(
        content=img,
        width=w, height=h,
        border_radius=10,
    )


def small_card(card, face_down=False):
    return card_widget(card, face_down=face_down, small=True)


def hand_card(card, playable=False, on_click=None):
    img = _card_image(card, HAND_CARD_WIDTH, HAND_CARD_HEIGHT,
                      disabled=not playable)
    return ft.Container(
        content=img,
        width=HAND_CARD_WIDTH,
        height=HAND_CARD_HEIGHT,
        border_radius=10,
        border=ft.Border.all(
            3, GOLD if playable else ft.Colors.GREY_600
        ),
        on_click=on_click if playable else None,
        animate=ft.Animation(200, "ease"),
        animate_opacity=200,
        shadow=ft.BoxShadow(
            spread_radius=2, blur_radius=8,
            color=ft.Colors.with_opacity(0.3, "white")
        ) if playable else None,
    )


def opponent_card(face_down=True):
    w, h = 28, 40
    if face_down:
        img = _card_back_image(w, h)
    else:
        img = ft.Container(width=w, height=h, bgcolor=ft.Colors.GREY_500,
                           border_radius=5)
    return ft.Container(
        content=img,
        width=w, height=h,
        border_radius=5,
        border=ft.Border.all(1, ft.Colors.GREY_500),
    )


def build_opponent_row(player, is_current=False):
    cards_row = ft.Row(
        [opponent_card() for _ in range(min(player.hand_size(), 10))],
        spacing=-15,
    )
    if player.hand_size() > 10:
        cards_row.controls.append(
            ft.Text(f"+{player.hand_size() - 10}", size=12, color="white70")
        )

    name_color = GOLD if is_current else "white"
    indicator = " >" if is_current else ""

    return ft.Column(
        [
            ft.Row(
                [
                    ft.Icon(ft.Icons.PERSON, size=16, color=name_color),
                    ft.Text(
                        f"{player.name}{indicator}",
                        size=14,
                        color=name_color,
                        weight=ft.FontWeight.BOLD if is_current else ft.FontWeight.NORMAL,
                    ),
                    ft.Text(
                        f"({player.hand_size()} cartas)",
                        size=12,
                        color="white70",
                    ),
                ],
                spacing=5,
            ),
            ft.Container(
                content=cards_row,
                padding=ft.Padding.only(left=20, top=2),
            ),
        ],
        spacing=2,
    )


def build_uno_button(on_click, visible=False):
    return ft.Container(
        visible=visible,
        content=ft.FilledButton(
            "UNO!",
            on_click=on_click,
            style=ft.ButtonStyle(
                bgcolor=ft.Colors.RED_600,
                color="white",
                padding=ft.Padding.symmetric(horizontal=30, vertical=15),
                text_style=ft.TextStyle(
                    size=20, weight=ft.FontWeight.BOLD,
                ),
                shape=ft.RoundedRectangleBorder(radius=15),
            ),
        ),
    )


def build_draw_pile(on_click, deck_size):
    return ft.Column(
        [
            ft.Container(
                content=_card_back_image(CARD_WIDTH, CARD_HEIGHT),
                width=CARD_WIDTH,
                height=CARD_HEIGHT,
                border_radius=10,
                on_click=on_click,
            ),
            ft.Text(
                f"{deck_size} cartas",
                size=11,
                color="white54",
                text_align=ft.TextAlign.CENTER,
            ),
        ],
        spacing=5,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
    )


def build_discard_pile(top_card):
    return ft.Column(
        [
            card_widget(top_card, small=False),
            ft.Text(
                "Descarte",
                size=11,
                color="white54",
                text_align=ft.TextAlign.CENTER,
            ),
        ],
        spacing=5,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
    )


def build_current_color_indicator(color_name):
    c = COLOR_MAP.get(color_name, ft.Colors.GREY)
    pt_name = COLOR_PT.get(color_name, color_name)
    return ft.Row(
        [
            ft.Container(width=20, height=20, border_radius=10, bgcolor=c),
            ft.Text(
                f"Cor atual: {pt_name}",
                size=12,
                color="white70",
            ),
        ],
        spacing=8,
    )


def build_hand_row(player, top_card, current_color, on_card_click, is_my_turn):
    cards = []
    playable_cards = player.playable_cards(top_card, current_color)
    playable_set = {(c.color, c.value) for c in playable_cards}

    for card in player.hand:
        is_playable = is_my_turn and (card.color, card.value) in playable_set

        def make_handler(c):
            return lambda e: on_card_click(c)

        cards.append(hand_card(
            card,
            playable=is_playable,
            on_click=make_handler(card) if is_playable else None,
        ))

    return ft.Row(
        cards,
        spacing=-20,
        scroll=ft.ScrollMode.AUTO,
    )


def build_game_over_screen(winner_name, on_restart, on_menu):
    return ft.Container(
        expand=True,
        alignment=ft.Alignment.CENTER,
        content=ft.Column(
            [
                ft.Icon(ft.Icons.EMOJI_EVENTS, size=80, color=GOLD),
                ft.Text("FIM DE JOGO", size=40, weight=ft.FontWeight.BOLD, color=GOLD),
                ft.Text(f"{winner_name} ganhou!" if winner_name != "Tu" else "Ganhaste!", size=24, color="white"),
                ft.Divider(height=30, color="transparent"),
                ft.Row(
                    [
                        ft.FilledButton(
                            "Jogar Outra Vez",
                            on_click=on_restart,
                            style=ft.ButtonStyle(
                                bgcolor=GOLD, color=BG_COLOR,
                                padding=ft.Padding.symmetric(horizontal=30, vertical=15),
                            ),
                        ),
                        ft.OutlinedButton(
                            "Menu Principal",
                            on_click=on_menu,
                            style=ft.ButtonStyle(
                                side=ft.BorderSide(2, "white"),
                                color="white",
                                padding=ft.Padding.symmetric(horizontal=30, vertical=15),
                            ),
                        ),
                    ],
                    spacing=20,
                    alignment=ft.MainAxisAlignment.CENTER,
                ),
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=10,
        ),
    )


def build_color_picker_dialog(on_select):
    def make_select(color):
        return lambda e: on_select(color)

    return ft.AlertDialog(
        title=ft.Text("Escolhe uma cor", text_align=ft.TextAlign.CENTER),
        content=ft.Row(
            [
                ft.Container(
                    width=60, height=60,
                    border_radius=30,
                    bgcolor=COLOR_MAP["Red"],
                    on_click=make_select("Red"),
                ),
                ft.Container(
                    width=60, height=60,
                    border_radius=30,
                    bgcolor=COLOR_MAP["Green"],
                    on_click=make_select("Green"),
                ),
                ft.Container(
                    width=60, height=60,
                    border_radius=30,
                    bgcolor=COLOR_MAP["Blue"],
                    on_click=make_select("Blue"),
                ),
                ft.Container(
                    width=60, height=60,
                    border_radius=30,
                    bgcolor=COLOR_MAP["Yellow"],
                    on_click=make_select("Yellow"),
                ),
            ],
            spacing=15,
            alignment=ft.MainAxisAlignment.CENTER,
        ),
    )


def build_menu(players_count, on_start, on_count_change):
    return ft.Container(
        expand=True,
        alignment=ft.Alignment.CENTER,
        content=ft.Column(
            [
                ft.Text(
                    "UNO",
                    size=80,
                    weight=ft.FontWeight.BOLD,
                    color=ft.Colors.RED_600,
                ),
                ft.Text(
                    "Jogo de Cartas",
                    size=20,
                    color="white70",
                ),
                ft.Divider(height=40, color="transparent"),
                ft.Text("Jogadores (contigo):", size=14, color="white70"),
                ft.Row(
                    [
                        ft.IconButton(
                            ft.Icons.REMOVE,
                            on_click=lambda e: on_count_change(-1),
                            icon_color="white",
                        ),
                        ft.Text(
                            str(players_count),
                            size=32,
                            weight=ft.FontWeight.BOLD,
                            color="white",
                        ),
                        ft.IconButton(
                            ft.Icons.ADD,
                            on_click=lambda e: on_count_change(1),
                            icon_color="white",
                        ),
                    ],
                    alignment=ft.MainAxisAlignment.CENTER,
                ),
                ft.Divider(height=20, color="transparent"),
                ft.FilledButton(
                    "Iniciar Jogo",
                    on_click=on_start,
                    style=ft.ButtonStyle(
                        bgcolor=ft.Colors.RED_600,
                        color="white",
                        padding=ft.Padding.symmetric(horizontal=50, vertical=18),
                        text_style=ft.TextStyle(size=20, weight=ft.FontWeight.BOLD),
                        shape=ft.RoundedRectangleBorder(radius=12),
                    ),
                ),
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=5,
        ),
    )
