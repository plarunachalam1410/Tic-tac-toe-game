"""XO Arena: a desktop Tic-Tac-Toe game built with Python and Tkinter."""

from __future__ import annotations

import tkinter as tk
from tkinter import messagebox

from game_logic import available_moves, choose_computer_move, get_winner, get_winning_line
from stats_store import clear_stats, load_stats, save_stats

# A modern board-game palette. The design is inspired by polished game apps,
# without using Chess.com names, logos, or proprietary assets.
BG = "#101820"
PANEL = "#1A2732"
PANEL_ALT = "#223340"
BOARD_CELL = "#263946"
BOARD_HOVER = "#304957"
TEXT = "#F2F5F2"
MUTED = "#9AABB5"
ACCENT = "#79B84A"
ACCENT_DARK = "#5E9635"
X_COLOR = "#62B7F2"
O_COLOR = "#F2B85B"
WIN_COLOR = "#355E43"
BORDER = "#30424D"


class XOArena:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("XO Arena | Tic-Tac-Toe")
        self.root.geometry("1160x790")
        self.root.minsize(980, 700)
        self.root.configure(bg=BG)

        self.mode = "computer"  # computer or two
        self.difficulty = tk.StringVar(value="Hard")
        self.x_name = tk.StringVar(value="You")
        self.o_name = tk.StringVar(value="Computer")
        self.board = [""] * 9
        self.current_player = "X"
        self.history: list[tuple[int, str]] = []
        self.game_over = False
        self.computer_job: str | None = None
        self.stats = load_stats()
        self.cell_buttons: list[tk.Button] = []
        self.win_line: tuple[int, int, int] | None = None

        self._build_ui()
        self._update_mode_controls()
        self._refresh_all()
        self.root.bind("<Key>", self._handle_keypress)

    # ------------------------------ UI construction ------------------------------
    def _build_ui(self) -> None:
        header = tk.Frame(self.root, bg=BG)
        header.pack(fill="x", padx=30, pady=(22, 16))

        brand_icon = tk.Label(
            header, text="XO", bg=ACCENT, fg="#132017",
            font=("Segoe UI", 17, "bold"), width=3, height=1,
        )
        brand_icon.pack(side="left", padx=(0, 12))

        brand_text = tk.Frame(header, bg=BG)
        brand_text.pack(side="left")
        tk.Label(brand_text, text="XO ARENA", bg=BG, fg=TEXT,
                 font=("Segoe UI", 19, "bold")).pack(anchor="w")
        tk.Label(brand_text, text="THINK AHEAD. MAKE YOUR MOVE.", bg=BG, fg=MUTED,
                 font=("Segoe UI", 8, "bold")).pack(anchor="w", pady=(1, 0))

        tk.Label(header, text="●  LOCAL MATCH", bg=PANEL, fg=ACCENT,
                 font=("Segoe UI", 9, "bold"), padx=14, pady=9).pack(side="right")

        separator = tk.Frame(self.root, bg=BORDER, height=1)
        separator.pack(fill="x", padx=30, pady=(0, 20))

        content = tk.Frame(self.root, bg=BG)
        content.pack(fill="both", expand=True, padx=24, pady=(0, 24))
        content.grid_columnconfigure(0, minsize=238, weight=0)
        content.grid_columnconfigure(1, minsize=470, weight=1)
        content.grid_columnconfigure(2, minsize=238, weight=0)
        content.grid_rowconfigure(0, weight=1)

        self._build_setup_panel(content)
        self._build_game_panel(content)
        self._build_stats_panel(content)

    def _card(self, parent: tk.Widget, title: str) -> tk.Frame:
        card = tk.Frame(parent, bg=PANEL, highlightthickness=1, highlightbackground=BORDER)
        tk.Label(card, text=title.upper(), bg=PANEL, fg=MUTED,
                 font=("Segoe UI", 9, "bold")).pack(anchor="w", padx=17, pady=(17, 12))
        return card

    def _build_setup_panel(self, parent: tk.Widget) -> None:
        self.setup_card = self._card(parent, "New match")
        self.setup_card.grid(row=0, column=0, sticky="nsew", padx=(0, 12))

        tk.Label(self.setup_card, text="Choose your game mode", bg=PANEL, fg=TEXT,
                 font=("Segoe UI", 10, "bold")).pack(anchor="w", padx=17)
        modes = tk.Frame(self.setup_card, bg=PANEL)
        modes.pack(fill="x", padx=14, pady=(9, 17))
        self.mode_computer_btn = self._mode_button(modes, "Vs computer", "computer")
        self.mode_computer_btn.pack(fill="x", pady=(0, 7))
        self.mode_two_btn = self._mode_button(modes, "Two players", "two")
        self.mode_two_btn.pack(fill="x")

        self._field_label(self.setup_card, "PLAYER X")
        self.x_entry = self._entry(self.setup_card, self.x_name)
        self.x_entry.pack(fill="x", padx=17, pady=(5, 13))

        self.o_field_label = tk.Label(self.setup_card, text="PLAYER O", bg=PANEL, fg=MUTED,
                                      font=("Segoe UI", 8, "bold"))
        self.o_field_label.pack(anchor="w", padx=17)
        self.o_entry = self._entry(self.setup_card, self.o_name)
        self.o_entry.pack(fill="x", padx=17, pady=(5, 13))

        self.difficulty_label = tk.Label(self.setup_card, text="COMPUTER LEVEL", bg=PANEL, fg=MUTED,
                                         font=("Segoe UI", 8, "bold"))
        self.difficulty_label.pack(anchor="w", padx=17)
        self.difficulty_frame = tk.Frame(self.setup_card, bg=PANEL)
        self.difficulty_frame.pack(fill="x", padx=13, pady=(7, 16))
        self.difficulty_buttons: dict[str, tk.Button] = {}
        for level in ("Easy", "Medium", "Hard"):
            button = tk.Button(
                self.difficulty_frame, text=level, command=lambda value=level: self._set_difficulty(value),
                bg=PANEL_ALT, fg=TEXT, activebackground=ACCENT_DARK, activeforeground=TEXT,
                relief="flat", bd=0, cursor="hand2", font=("Segoe UI", 8, "bold"), pady=8,
            )
            button.pack(side="left", expand=True, fill="x", padx=3)
            self.difficulty_buttons[level] = button

        tk.Frame(self.setup_card, bg=BORDER, height=1).pack(fill="x", padx=17, pady=(0, 14))
        tk.Label(self.setup_card, text="QUICK CONTROLS", bg=PANEL, fg=MUTED,
                 font=("Segoe UI", 8, "bold")).pack(anchor="w", padx=17)
        self._action_button(self.setup_card, "↻  New match", self.new_match, primary=True).pack(
            fill="x", padx=17, pady=(9, 7)
        )
        self._action_button(self.setup_card, "↶  Undo move", self.undo_move).pack(
            fill="x", padx=17, pady=(0, 7)
        )
        self._action_button(self.setup_card, "Reset all scores", self.reset_scores).pack(
            fill="x", padx=17, pady=(0, 16)
        )

    def _build_game_panel(self, parent: tk.Widget) -> None:
        game = tk.Frame(parent, bg=BG)
        game.grid(row=0, column=1, sticky="nsew", padx=12)

        title_row = tk.Frame(game, bg=BG)
        title_row.pack(fill="x", pady=(2, 13))
        tk.Label(title_row, text="The board", bg=BG, fg=TEXT,
                 font=("Segoe UI", 19, "bold")).pack(side="left")
        tk.Label(title_row, text="3 × 3  •  CLASSIC", bg=PANEL, fg=MUTED,
                 font=("Segoe UI", 8, "bold"), padx=10, pady=7).pack(side="right")

        self.status_card = tk.Frame(game, bg=PANEL, highlightthickness=1, highlightbackground=BORDER)
        self.status_card.pack(fill="x", pady=(0, 14))
        self.status_title = tk.Label(self.status_card, text="YOUR TURN", bg=PANEL, fg=ACCENT,
                                     font=("Segoe UI", 9, "bold"))
        self.status_title.pack(anchor="w", padx=17, pady=(12, 3))
        self.status_message = tk.Label(self.status_card, text="Choose a square to place X.", bg=PANEL,
                                       fg=TEXT, font=("Segoe UI", 12, "bold"))
        self.status_message.pack(anchor="w", padx=17, pady=(0, 12))

        board_wrap = tk.Frame(game, bg=PANEL, padx=13, pady=13,
                              highlightthickness=1, highlightbackground=BORDER)
        board_wrap.pack(anchor="center")
        board_frame = tk.Frame(board_wrap, bg=PANEL)
        board_frame.pack()
        for row in range(3):
            board_frame.grid_rowconfigure(row, weight=1, minsize=116)
            board_frame.grid_columnconfigure(row, weight=1, minsize=116)
            for col in range(3):
                index = row * 3 + col
                button = tk.Button(
                    board_frame,
                    text="",
                    command=lambda i=index: self.play_move(i),
                    bg=BOARD_CELL, fg="#8397A2", activebackground=BOARD_HOVER,
                    activeforeground=TEXT, relief="flat", bd=0, cursor="hand2",
                    font=("Segoe UI", 34, "bold"), width=4, height=2,
                    highlightthickness=0,
                )
                button.grid(row=row, column=col, padx=5, pady=5, sticky="nsew")
                button.bind("<Enter>", lambda event, b=button: self._cell_hover(b, True))
                button.bind("<Leave>", lambda event, b=button: self._cell_hover(b, False))
                self.cell_buttons.append(button)

        bottom = tk.Frame(game, bg=BG)
        bottom.pack(fill="x", pady=(14, 0))
        tk.Label(bottom, text="HOW TO PLAY", bg=BG, fg=MUTED,
                 font=("Segoe UI", 8, "bold")).pack(anchor="w")
        tk.Label(bottom, text="Get three marks in a row — horizontally, vertically, or diagonally.",
                 bg=BG, fg=TEXT, font=("Segoe UI", 9), wraplength=520,
                 justify="left").pack(anchor="w", pady=(5, 0))
        tk.Label(bottom, text="TIP  •  Click any empty square to place your mark.",
                 bg=BG, fg=MUTED, font=("Segoe UI", 8)).pack(anchor="w", pady=(7, 0))

    def _build_stats_panel(self, parent: tk.Widget) -> None:
        self.stats_card = self._card(parent, "Match statistics")
        self.stats_card.grid(row=0, column=2, sticky="nsew", padx=(12, 0))

        self.games_value = self._stat_block(self.stats_card, "GAMES PLAYED", "0", TEXT)
        self.x_wins_value = self._stat_block(self.stats_card, "X WINS", "0", X_COLOR)
        self.o_wins_value = self._stat_block(self.stats_card, "O WINS", "0", O_COLOR)
        self.draws_value = self._stat_block(self.stats_card, "DRAWS", "0", MUTED)

        tk.Frame(self.stats_card, bg=BORDER, height=1).pack(fill="x", padx=17, pady=(8, 14))
        tk.Label(self.stats_card, text="THE PLAYERS", bg=PANEL, fg=MUTED,
                 font=("Segoe UI", 8, "bold")).pack(anchor="w", padx=17)
        self.player_x_card = self._player_badge(self.stats_card, "X", "You", X_COLOR)
        self.player_o_card = self._player_badge(self.stats_card, "O", "Computer", O_COLOR)

        tk.Frame(self.stats_card, bg=BORDER, height=1).pack(fill="x", padx=17, pady=(14, 13))
        tk.Label(self.stats_card, text="MATCH RULES", bg=PANEL, fg=MUTED,
                 font=("Segoe UI", 8, "bold")).pack(anchor="w", padx=17)
        rules = "•  Take turns placing your mark\n•  First to connect three wins\n•  Full board with no winner = draw"
        tk.Label(self.stats_card, text=rules, bg=PANEL, fg=TEXT,
                 font=("Segoe UI", 9), justify="left").pack(anchor="w", padx=17, pady=(8, 17))

        footer = tk.Frame(self.root, bg=BG)
        footer.pack(fill="x", padx=30, pady=(0, 13))
        tk.Label(footer, text="XO ARENA  •  BUILT WITH PYTHON + TKINTER",
                 bg=BG, fg="#71838D", font=("Segoe UI", 8, "bold")).pack(side="left")
        tk.Label(footer, text="LOCAL PLAY  |  NO ACCOUNT REQUIRED",
                 bg=BG, fg="#71838D", font=("Segoe UI", 8)).pack(side="right")

    def _field_label(self, parent: tk.Widget, text: str) -> None:
        tk.Label(parent, text=text, bg=PANEL, fg=MUTED,
                 font=("Segoe UI", 8, "bold")).pack(anchor="w", padx=17)

    def _entry(self, parent: tk.Widget, variable: tk.StringVar) -> tk.Entry:
        return tk.Entry(parent, textvariable=variable, bg=PANEL_ALT, fg=TEXT,
                        insertbackground=TEXT, relief="flat", bd=0,
                        font=("Segoe UI", 10), highlightthickness=1,
                        highlightbackground=BORDER, highlightcolor=ACCENT)

    def _mode_button(self, parent: tk.Widget, text: str, mode: str) -> tk.Button:
        return tk.Button(parent, text=text, command=lambda: self.set_mode(mode),
                         bg=PANEL_ALT, fg=TEXT, activebackground=ACCENT_DARK,
                         activeforeground=TEXT, relief="flat", bd=0,
                         cursor="hand2", font=("Segoe UI", 9, "bold"), pady=10)

    def _action_button(self, parent: tk.Widget, text: str, command, primary: bool = False) -> tk.Button:
        bg = ACCENT if primary else PANEL_ALT
        fg = "#142012" if primary else TEXT
        return tk.Button(parent, text=text, command=command, bg=bg, fg=fg,
                         activebackground=ACCENT_DARK, activeforeground=TEXT,
                         relief="flat", bd=0, cursor="hand2",
                         font=("Segoe UI", 9, "bold"), pady=10)

    def _stat_block(self, parent: tk.Widget, label: str, value: str, color: str) -> tk.Label:
        block = tk.Frame(parent, bg=PANEL)
        block.pack(fill="x", padx=17, pady=(0, 12))
        tk.Label(block, text=label, bg=PANEL, fg=MUTED,
                 font=("Segoe UI", 8, "bold")).pack(anchor="w")
        value_label = tk.Label(block, text=value, bg=PANEL, fg=color,
                               font=("Segoe UI", 21, "bold"))
        value_label.pack(anchor="w", pady=(1, 0))
        return value_label

    def _player_badge(self, parent: tk.Widget, symbol: str, name: str, color: str) -> tk.Label:
        row = tk.Frame(parent, bg=PANEL_ALT)
        row.pack(fill="x", padx=17, pady=(8, 0))
        tk.Label(row, text=symbol, bg=PANEL_ALT, fg=color,
                 font=("Segoe UI", 13, "bold"), width=3, pady=7).pack(side="left")
        name_label = tk.Label(row, text=name, bg=PANEL_ALT, fg=TEXT,
                              font=("Segoe UI", 9, "bold"), anchor="w")
        name_label.pack(side="left", fill="x", expand=True)
        return name_label

    # -------------------------------- Game actions --------------------------------
    def _cell_hover(self, button: tk.Button, entering: bool) -> None:
        if not button.cget("text") in ("X", "O"):
            button.configure(bg=BOARD_HOVER if entering else BOARD_CELL)

    def set_mode(self, mode: str) -> None:
        if mode not in ("computer", "two"):
            return
        self._cancel_computer_turn()
        self.mode = mode
        self._update_mode_controls()
        self.new_match()

    def _update_mode_controls(self) -> None:
        selected_bg = ACCENT
        selected_fg = "#142012"
        idle_bg = PANEL_ALT
        self.mode_computer_btn.configure(
            bg=selected_bg if self.mode == "computer" else idle_bg,
            fg=selected_fg if self.mode == "computer" else TEXT,
        )
        self.mode_two_btn.configure(
            bg=selected_bg if self.mode == "two" else idle_bg,
            fg=selected_fg if self.mode == "two" else TEXT,
        )
        if self.mode == "computer":
            self.o_name.set("Computer")
            self.o_entry.configure(state="disabled", disabledbackground=PANEL_ALT, disabledforeground=MUTED)
            self.difficulty_label.configure(fg=MUTED)
            for button in self.difficulty_buttons.values():
                button.configure(state="normal")
        else:
            if self.o_name.get().strip().lower() == "computer":
                self.o_name.set("Player 2")
            self.o_entry.configure(state="normal")
            self.difficulty_label.configure(fg="#53636D")
            for button in self.difficulty_buttons.values():
                button.configure(state="disabled")
        self._refresh_player_badges()
        self._refresh_difficulty_buttons()

    def _set_difficulty(self, level: str) -> None:
        if level not in ("Easy", "Medium", "Hard"):
            return
        self.difficulty.set(level)
        self._refresh_difficulty_buttons()
        if self.mode == "computer":
            self.new_match()

    def _refresh_difficulty_buttons(self) -> None:
        for level, button in self.difficulty_buttons.items():
            selected = self.difficulty.get() == level
            button.configure(
                bg=ACCENT if selected else PANEL_ALT,
                fg="#142012" if selected else TEXT,
            )

    def _read_player_names(self) -> None:
        x_name = self.x_name.get().strip()
        self.x_name.set(x_name or "Player 1")
        if self.mode == "computer":
            self.o_name.set("Computer")
        else:
            o_name = self.o_name.get().strip()
            self.o_name.set(o_name or "Player 2")
        self._refresh_player_badges()

    def _refresh_player_badges(self) -> None:
        if hasattr(self, "player_x_card"):
            self.player_x_card.configure(text=self.x_name.get() or "Player X")
            self.player_o_card.configure(text=self.o_name.get() or "Player O")

    def new_match(self) -> None:
        self._cancel_computer_turn()
        self._read_player_names()
        self.board = [""] * 9
        self.current_player = "X"
        self.history.clear()
        self.game_over = False
        self.win_line = None
        self.status_title.configure(text="YOUR TURN", fg=ACCENT)
        self.status_message.configure(text=f"{self.x_name.get()} — choose a square to place X.")
        self._refresh_board()
        self._refresh_undo_button()

    def play_move(self, index: int) -> None:
        if not 0 <= index < 9 or self.game_over or self.board[index]:
            return
        if self.mode == "computer" and self.current_player == "O":
            return

        symbol = self.current_player
        self.board[index] = symbol
        self.history.append((index, symbol))
        self._refresh_board()

        if self._check_game_end():
            return

        self.current_player = "O" if symbol == "X" else "X"
        if self.mode == "computer" and self.current_player == "O":
            self.status_title.configure(text="COMPUTER TURN", fg=O_COLOR)
            self.status_message.configure(text=f"{self.difficulty.get()} computer is thinking…")
            self._refresh_undo_button()
            self.computer_job = self.root.after(420, self._computer_move)
        else:
            self._show_turn_status()
        self._refresh_undo_button()

    def _computer_move(self) -> None:
        self.computer_job = None
        if self.game_over or self.mode != "computer" or self.current_player != "O":
            return
        index = choose_computer_move(self.board, self.difficulty.get())
        if index is None:
            self._check_game_end()
            return
        self.board[index] = "O"
        self.history.append((index, "O"))
        self._refresh_board()
        if not self._check_game_end():
            self.current_player = "X"
            self._show_turn_status()
        self._refresh_undo_button()

    def _check_game_end(self) -> bool:
        winner = get_winner(self.board)
        self.win_line = get_winning_line(self.board)
        if winner:
            self.game_over = True
            self.stats["games_played"] += 1
            key = "x_wins" if winner == "X" else "o_wins"
            self.stats[key] += 1
            save_stats(self.stats)
            winner_name = self.x_name.get() if winner == "X" else self.o_name.get()
            self.status_title.configure(text="MATCH COMPLETE", fg=ACCENT)
            self.status_message.configure(text=f"{winner_name} wins the round!  ✨")
            self._refresh_all()
            return True
        if not available_moves(self.board):
            self.game_over = True
            self.stats["games_played"] += 1
            self.stats["draws"] += 1
            save_stats(self.stats)
            self.status_title.configure(text="MATCH DRAW", fg=MUTED)
            self.status_message.configure(text="It's a draw. Nicely matched!")
            self._refresh_all()
            return True
        return False

    def _show_turn_status(self) -> None:
        if self.current_player == "X":
            name, color = self.x_name.get(), X_COLOR
        else:
            name, color = self.o_name.get(), O_COLOR
        title = "YOUR TURN" if self.current_player == "X" or self.mode == "two" else "PLAYER O TURN"
        self.status_title.configure(text=title, fg=color)
        self.status_message.configure(text=f"{name} — choose a square for {self.current_player}.")

    def undo_move(self) -> None:
        if not self.history or self.game_over:
            return
        computer_pending = self.computer_job is not None
        self._cancel_computer_turn()
        removed: list[tuple[int, str]] = []
        if self.mode == "computer" and not computer_pending and self.history[-1][1] == "O":
            removed.append(self.history.pop())
            if self.history and self.history[-1][1] == "X":
                removed.append(self.history.pop())
        else:
            removed.append(self.history.pop())
        for index, _symbol in removed:
            self.board[index] = ""
        self.current_player = removed[-1][1]
        self.win_line = None
        self.game_over = False
        self._show_turn_status()
        self._refresh_board()
        self._refresh_undo_button()

    def reset_scores(self) -> None:
        if messagebox.askyesno("Reset scores", "Reset all saved match statistics?", parent=self.root):
            self.stats = clear_stats()
            self._refresh_stats()

    def _cancel_computer_turn(self) -> None:
        if self.computer_job is not None:
            try:
                self.root.after_cancel(self.computer_job)
            except tk.TclError:
                pass
            self.computer_job = None

    # -------------------------------- UI refresh ----------------------------------
    def _refresh_board(self) -> None:
        for index, button in enumerate(self.cell_buttons):
            symbol = self.board[index]
            if symbol == "X":
                button.configure(text="X", fg=X_COLOR, bg=WIN_COLOR if self.win_line and index in self.win_line else BOARD_CELL)
            elif symbol == "O":
                button.configure(text="O", fg=O_COLOR, bg=WIN_COLOR if self.win_line and index in self.win_line else BOARD_CELL)
            else:
                button.configure(text="", fg="#8397A2", bg=BOARD_CELL)
            if self.game_over or (self.mode == "computer" and self.current_player == "O"):
                button.configure(cursor="arrow")
            else:
                button.configure(cursor="hand2")

    def _refresh_stats(self) -> None:
        self.games_value.configure(text=str(self.stats["games_played"]))
        self.x_wins_value.configure(text=str(self.stats["x_wins"]))
        self.o_wins_value.configure(text=str(self.stats["o_wins"]))
        self.draws_value.configure(text=str(self.stats["draws"]))

    def _refresh_undo_button(self) -> None:
        # The undo control remains available; the method guards empty history.
        pass

    def _refresh_all(self) -> None:
        self._refresh_board()
        self._refresh_stats()
        self._refresh_player_badges()

    def _handle_keypress(self, event: tk.Event) -> None:
        # Do not steal number keys while the user is typing a player name.
        if isinstance(event.widget, (tk.Entry,)):
            return
        if event.char in "123456789":
            self.play_move(int(event.char) - 1)


def main() -> None:
    root = tk.Tk()
    XOArena(root)
    root.mainloop()


if __name__ == "__main__":
    main()
