"""Core rules and computer-player logic for XO Arena."""

from __future__ import annotations

import random
from typing import Optional

Board = list[str]
WIN_LINES = (
    (0, 1, 2), (3, 4, 5), (6, 7, 8),
    (0, 3, 6), (1, 4, 7), (2, 5, 8),
    (0, 4, 8), (2, 4, 6),
)


def get_winner(board: Board) -> Optional[str]:
    """Return X or O when a player has won; otherwise return None."""
    for a, b, c in WIN_LINES:
        if board[a] and board[a] == board[b] == board[c]:
            return board[a]
    return None


def get_winning_line(board: Board) -> Optional[tuple[int, int, int]]:
    """Return the three winning cell indexes, if a winning line exists."""
    for line in WIN_LINES:
        a, b, c = line
        if board[a] and board[a] == board[b] == board[c]:
            return line
    return None


def available_moves(board: Board) -> list[int]:
    """Return indexes of unoccupied cells."""
    return [index for index, value in enumerate(board) if not value]


def _minimax(board: Board, maximizing: bool, depth: int = 0) -> int:
    """Score a position for O using minimax. Faster wins are preferred."""
    winner = get_winner(board)
    if winner == "O":
        return 10 - depth
    if winner == "X":
        return depth - 10

    moves = available_moves(board)
    if not moves:
        return 0

    if maximizing:
        best_score = -100
        for move in moves:
            board[move] = "O"
            best_score = max(best_score, _minimax(board, False, depth + 1))
            board[move] = ""
        return best_score

    best_score = 100
    for move in moves:
        board[move] = "X"
        best_score = min(best_score, _minimax(board, True, depth + 1))
        board[move] = ""
    return best_score


def choose_computer_move(board: Board, difficulty: str = "Hard") -> Optional[int]:
    """Choose a legal O move at Easy, Medium, or Hard difficulty."""
    moves = available_moves(board)
    if not moves:
        return None

    level = difficulty.strip().lower()
    if level == "easy":
        return random.choice(moves)

    if level == "medium":
        # Win immediately if possible.
        for move in moves:
            board[move] = "O"
            wins = get_winner(board) == "O"
            board[move] = ""
            if wins:
                return move
        # Otherwise block an immediate X win.
        for move in moves:
            board[move] = "X"
            blocks = get_winner(board) == "X"
            board[move] = ""
            if blocks:
                return move
        # Prefer the centre, then a corner, then any remaining side.
        if 4 in moves:
            return 4
        corners = [move for move in (0, 2, 6, 8) if move in moves]
        if corners:
            return random.choice(corners)
        return random.choice(moves)

    # Hard: minimax evaluates every legal move. O is the computer.
    best_move = None
    best_score = -100
    for move in moves:
        board[move] = "O"
        score = _minimax(board, False, 1)
        board[move] = ""
        if score > best_score:
            best_score = score
            best_move = move
    return best_move
