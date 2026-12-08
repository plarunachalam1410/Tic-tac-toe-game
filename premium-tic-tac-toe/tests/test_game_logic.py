import unittest
from unittest.mock import patch

from game_logic import available_moves, choose_computer_move, get_winner, get_winning_line


class GameLogicTests(unittest.TestCase):
    def test_no_winner_on_empty_board(self):
        self.assertIsNone(get_winner([""] * 9))

    def test_horizontal_x_win(self):
        board = ["X", "X", "X", "O", "", "O", "", "", ""]
        self.assertEqual(get_winner(board), "X")

    def test_vertical_o_win(self):
        board = ["O", "X", "", "O", "X", "", "O", "", ""]
        self.assertEqual(get_winner(board), "O")

    def test_diagonal_win_line(self):
        board = ["X", "O", "", "O", "X", "", "", "", "X"]
        self.assertEqual(get_winning_line(board), (0, 4, 8))

    def test_no_winning_line(self):
        self.assertIsNone(get_winning_line(["X", "O", "X", "O", "X", "O", "O", "X", "O"]))

    def test_available_moves(self):
        self.assertEqual(available_moves(["X", "", "O", "", "", "", "", "", ""]), [1, 3, 4, 5, 6, 7, 8])

    def test_easy_returns_legal_move(self):
        board = ["X", "", "O", "", "X", "", "", "", ""]
        self.assertIn(choose_computer_move(board, "Easy"), available_moves(board))

    def test_medium_takes_winning_move(self):
        board = ["O", "O", "", "X", "X", "", "", "", ""]
        self.assertEqual(choose_computer_move(board, "Medium"), 2)

    def test_medium_blocks_player_win(self):
        board = ["X", "X", "", "O", "", "", "", "", ""]
        self.assertEqual(choose_computer_move(board, "Medium"), 2)

    def test_hard_blocks_immediate_loss(self):
        board = ["X", "X", "", "O", "", "", "", "", ""]
        self.assertEqual(choose_computer_move(board, "Hard"), 2)

    def test_hard_never_loses_from_empty_board(self):
        # Exhaustively check all possible human replies against the hard AI.
        board = [""] * 9
        first = choose_computer_move(board, "Hard")
        self.assertIn(first, range(9))
        board[first] = "O"
        for human_move in available_moves(board):
            board[human_move] = "X"
            reply = choose_computer_move(board, "Hard")
            if reply is not None:
                board[reply] = "O"
                self.assertNotEqual(get_winner(board), "X")
                board[reply] = ""
            board[human_move] = ""
        board[first] = ""

    def test_full_board_has_no_computer_move(self):
        board = ["X", "O", "X", "X", "O", "O", "O", "X", "X"]
        self.assertIsNone(choose_computer_move(board, "Hard"))

    def test_ai_does_not_mutate_board(self):
        board = ["X", "", "", "", "O", "", "", "", ""]
        original = board.copy()
        choose_computer_move(board, "Hard")
        self.assertEqual(board, original)


if __name__ == "__main__":
    unittest.main()
