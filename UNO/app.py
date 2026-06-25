import flet as ft
import asyncio
from config import BG_COLOR, GOLD, COLOR_PT
from src.game import UNOGame
from src.ui.widgets import (
    build_opponent_row, build_hand_row,
    build_draw_pile, build_discard_pile,
    build_current_color_indicator, build_uno_button,
    build_game_over_screen, build_menu, build_color_picker_dialog,
)


class UNOApp:
    def __init__(self, page: ft.Page):
        self.page = page
        self.game = UNOGame()
        self.container = ft.Column(expand=True)
        self._pending_wild_card = None
        self._players_count = 3
        self._color_dialog = None
        self._init_page()
        self._show_menu()

    def _init_page(self):
        self.page.title = "Jogo de Cartas UNO"
        self.page.bgcolor = BG_COLOR
        self.page.padding = 20
        self.page.window.width = 1100
        self.page.window.height = 750
        self.page.window.min_width = 900
        self.page.window.min_height = 650
        self.page.theme_mode = ft.ThemeMode.DARK
        self.page.add(self.container)

    def _clear(self):
        self.container.controls.clear()

    def _show_menu(self):
        self._color_dialog = None
        self._clear()

        def on_start(e):
            self._start_game()

        def on_count_change(delta):
            new_val = self._players_count + delta
            if 2 <= new_val <= 5:
                self._players_count = new_val
                self._show_menu()

        self.container.controls.append(
            build_menu(self._players_count, on_start, on_count_change)
        )
        self.page.update()

    def _start_game(self):
        self._pending_wild_card = None
        self._color_dialog = None
        self.game.setup("Tu", self._players_count)
        self._build_game_view()

        if not self.game.current_player.is_human:
            self.page.run_task(self._run_ai_turns)

    def _build_game_view(self):
        self._clear()

        if self.game.game_over:
            self.container.controls.append(
                build_game_over_screen(
                    winner_name=self.game.winner.name,
                    on_restart=lambda e: self._start_game(),
                    on_menu=lambda e: self._show_menu(),
                )
            )
            self.page.update()
            return

        status_text = ft.Text(
            self.game.last_event or "E a tua vez!",
            size=14,
            color="white70",
            italic=True,
        )

        opponents = ft.Column(spacing=3)
        for p in self.game.players:
            if p.is_human:
                continue
            is_current = p == self.game.current_player
            opponents.controls.append(build_opponent_row(p, is_current=is_current))

        top_card = self.game.top_card

        draw_pile = build_draw_pile(
            on_click=lambda e: self._on_draw_click(),
            deck_size=len(self.game.deck),
        )
        discard_pile = build_discard_pile(top_card)

        direction_icon = ft.Icon(
            ft.Icons.ARROW_FORWARD if self.game.direction == 1 else ft.Icons.ARROW_BACK,
            size=30,
            color=GOLD,
        )
        direction_label = "Sentido horario" if self.game.direction == 1 else "Sentido anti-horario"

        center_area = ft.Row(
            [
                draw_pile,
                ft.Column(
                    [direction_icon, ft.Text(direction_label, size=11, color="white54")],
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    spacing=2,
                ),
                discard_pile,
            ],
            alignment=ft.MainAxisAlignment.CENTER,
            spacing=40,
        )

        human = self.game.human_player
        is_my_turn = self.game.current_player.is_human

        hand_row = build_hand_row(
            human,
            top_card,
            self.game.current_color,
            self._on_card_click,
            is_my_turn,
        )

        color_indicator = build_current_color_indicator(self.game.current_color)

        should_show_uno = (
            is_my_turn
            and human.hand_size() <= 2
            and not human.uno_called
        )
        uno_button = build_uno_button(
            on_click=lambda e: self._on_uno_click(),
            visible=should_show_uno,
        )

        draw_button = ft.FilledButton(
            "Tirar Carta do Baralho",
            on_click=lambda e: self._on_draw_click(),
            visible=is_my_turn,
            style=ft.ButtonStyle(
                bgcolor=ft.Colors.GREY_700,
                color="white",
                padding=ft.Padding.symmetric(horizontal=25, vertical=12),
                shape=ft.RoundedRectangleBorder(radius=8),
            ),
        )

        bottom_bar = ft.Row(
            [draw_button, uno_button],
            alignment=ft.MainAxisAlignment.CENTER,
            spacing=20,
        )

        game_view = ft.Column(
            [
                status_text,
                ft.Divider(height=8, color="transparent"),
                opponents,
                ft.Divider(height=15, color="transparent"),
                center_area,
                ft.Divider(height=15, color="transparent"),
                color_indicator,
                ft.Divider(height=10, color="transparent"),
                ft.Text("As tuas cartas:", size=12, color="white54"),
                hand_row,
                ft.Divider(height=10, color="transparent"),
                bottom_bar,
            ],
            alignment=ft.MainAxisAlignment.START,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=0,
            expand=True,
            scroll=ft.ScrollMode.AUTO,
        )

        self.container.controls.append(game_view)
        self.page.update()

    def _refresh(self):
        self._build_game_view()

    async def _run_ai_turns(self):
        while not self.game.game_over and not self.game.current_player.is_human:
            await asyncio.sleep(0.8)
            if self.game.game_over:
                break

            player = self.game.current_player
            if player.is_human:
                break

            top = self.game.top_card
            col = self.game.current_color

            multiple = player.choose_multiple(top, col)
            if multiple:
                self.game.play_multiple(player, multiple)
            else:
                card = player.choose_card(top, col)
                if card:
                    chosen = player.choose_wild_color() if card.is_wild else None
                    self.game.play_card(player, card, chosen)
                else:
                    self.game.draw_card(player)

            self._refresh()

    def _on_card_click(self, card):
        if self.game.game_over:
            return
        player = self.game.current_player
        if not player.is_human:
            return

        top = self.game.top_card
        col = self.game.current_color

        if card.is_wild:
            self._pending_wild_card = card
            self._show_color_picker()
            return

        same = player.same_value_cards(card, top, col)
        if len(same) >= 2:
            remaining = player.hand_size() - len(same)
            should_check_uno = remaining <= 1 and not player.uno_called
            self.game.play_multiple(player, same)
            if should_check_uno:
                self.game.check_uno_violation(player)
        elif card.matches(top, col):
            should_check_uno = player.hand_size() == 2
            self.game.play_card(player, card)
            if should_check_uno:
                self.game.check_uno_violation(player)
        else:
            return

        self._refresh()
        self._after_human_move()

    def _show_color_picker(self):
        self._color_dialog = build_color_picker_dialog(self._on_color_selected)
        self.page.overlay.append(self._color_dialog)
        self._color_dialog.open = True
        self.page.update()

    def _on_color_selected(self, color):
        if self._color_dialog:
            self._color_dialog.open = False
            if self._color_dialog in self.page.overlay:
                self.page.overlay.remove(self._color_dialog)
            self._color_dialog = None
            self.page.update()

        card = self._pending_wild_card
        self._pending_wild_card = None
        player = self.game.current_player
        should_check_uno = player.hand_size() == 2

        self.game.play_card(player, card, color)
        if should_check_uno:
            self.game.check_uno_violation(player)

        self._refresh()
        self._after_human_move()

    def _on_draw_click(self):
        if self.game.game_over:
            return
        if not self.game.current_player.is_human:
            return

        self.game.draw_card(self.game.current_player)
        self._refresh()
        self._after_human_move()

    def _on_uno_click(self):
        player = self.game.current_player
        if player.is_human and player.hand_size() <= 2:
            self.game.call_uno(player)
            self._refresh()

    def _after_human_move(self):
        if self.game.game_over:
            return
        if not self.game.current_player.is_human:
            self.page.run_task(self._run_ai_turns)


def main(page: ft.Page):
    UNOApp(page)


if __name__ == "__main__":
    ft.run(main)
