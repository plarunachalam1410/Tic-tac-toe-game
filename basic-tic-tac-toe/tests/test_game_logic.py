"""Unit tests for the Tic-Tac-Toe game rules."""

import unittest

from game_logic import (
    available_moves,
    check_winner,
    create_board,
    get_computer_move,
    is_draw,
    make_move,
)


class TestGameLogic(unittest.TestCase):
    def test_new_board_has_nine_empty_cells(self):
        board = create_board()
        self.assertEqual(len(board), 9)
        self.assertEqual(available_moves(board), list(range(9)))

    def test_make_move_places_symbol(self):
        board = create_board()
        self.assertTrue(make_move(board, 0, "X"))
        self.assertEqual(board[0], "X")

    def test_make_move_rejects_occupied_cell(self):
        board = create_board()
        make_move(board, 0, "X")
        self.assertFalse(make_move(board, 0, "O"))
        self.assertEqual(board[0], "X")

    def test_make_move_rejects_out_of_range_position(self):
        board = create_board()
        self.assertFalse(make_move(board, -1, "X"))
        self.assertFalse(make_move(board, 9, "X"))

    def test_invalid_symbol_raises_error(self):
        with self.assertRaises(ValueError):
            make_move(create_board(), 0, "A")

    def test_row_winner_is_detected(self):
        board = ["X", "X", "X", "O", " ", "O", " ", " ", " "]
        self.assertEqual(check_winner(board), "X")

    def test_column_winner_is_detected(self):
        board = ["O", "X", " ", "O", "X", " ", "O", " ", " "]
        self.assertEqual(check_winner(board), "O")

    def test_diagonal_winner_is_detected(self):
        board = ["X", "O", " ", "O", "X", " ", " ", " ", "X"]
        self.assertEqual(check_winner(board), "X")

    def test_draw_is_detected(self):
        board = ["X", "O", "X", "X", "O", "O", "O", "X", "X"]
        self.assertIsNone(check_winner(board))
        self.assertTrue(is_draw(board))

    def test_non_full_board_is_not_a_draw(self):
        self.assertFalse(is_draw(create_board()))

    def test_computer_selects_an_empty_cell(self):
        board = ["X", "O", "X", " ", "O", " ", " ", "X", " "]
        move = get_computer_move(board)
        self.assertIn(move, available_moves(board))
        self.assertEqual(board[move], " ")  # Selecting a move does not alter the board.

    def test_computer_raises_error_when_board_is_full(self):
        board = ["X", "O", "X", "X", "O", "O", "O", "X", "X"]
        with self.assertRaises(ValueError):
            get_computer_move(board)


if __name__ == "__main__":
    unittest.main(verbosity=2)
