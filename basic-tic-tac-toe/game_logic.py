"""Core rules and helper functions for the Tic-Tac-Toe game."""

import random
from typing import List, Optional

Board = List[str]
WINNING_COMBINATIONS = (
    (0, 1, 2), (3, 4, 5), (6, 7, 8),  # rows
    (0, 3, 6), (1, 4, 7), (2, 5, 8),  # columns
    (0, 4, 8), (2, 4, 6),             # diagonals
)


def create_board() -> Board:
    """Return an empty board containing nine cells."""
    return [" "] * 9


def available_moves(board: Board) -> List[int]:
    """Return the indexes of all unoccupied cells."""
    return [index for index, cell in enumerate(board) if cell == " "]


def make_move(board: Board, position: int, symbol: str) -> bool:
    """Place X or O at a zero-based position. Return False for invalid moves."""
    if symbol not in ("X", "O"):
        raise ValueError("symbol must be 'X' or 'O'")
    if not isinstance(position, int) or position < 0 or position >= 9:
        return False
    if board[position] != " ":
        return False

    board[position] = symbol
    return True


def check_winner(board: Board) -> Optional[str]:
    """Return the winning symbol, or None when there is no winner yet."""
    for first, second, third in WINNING_COMBINATIONS:
        symbol = board[first]
        if symbol != " " and symbol == board[second] == board[third]:
            return symbol
    return None


def is_draw(board: Board) -> bool:
    """Return True when the board is full and nobody has won."""
    return check_winner(board) is None and " " not in board


def get_computer_move(board: Board) -> int:
    """Choose a random free cell for the computer. The board is not modified."""
    moves = available_moves(board)
    if not moves:
        raise ValueError("No moves are available")
    return random.choice(moves)
