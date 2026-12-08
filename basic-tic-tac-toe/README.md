# Tic-Tac-Toe Game Using Python

A command-line Tic-Tac-Toe mini-project built with core Python. It supports a two-player mode and a player-versus-computer mode.

## Features

- 3 × 3 game board with numbered empty cells
- Two-player mode (Player 1: X, Player 2: O)
- Player-versus-computer mode
- Input validation for menu choices and board positions
- Detection of horizontal, vertical, and diagonal wins
- Draw detection
- Session scoreboard for wins and draws
- Replay by returning to the main menu
- Unit tests for the main game rules

The computer currently selects a random available cell. It is a simple opponent, not an unbeatable AI.

## Requirements

- Python 3.8 or later
- No third-party packages required

## Run the game

Open a terminal in this folder and run:

```bash
python main.py
```

On some systems, use `python3 main.py` instead.

## Run the tests

```bash
python -m unittest -v
```

## How to play

1. Select `1` for a two-player game or `2` to play against the computer.
2. Enter a cell number from `1` to `9` when prompted.
3. The first player to place three matching symbols in a row, column, or diagonal wins.
4. If all nine cells are filled without a winner, the round is a draw.
5. After a round, use the menu to start another game, view the scoreboard, or exit.

Board positions:

```text
 1 | 2 | 3
---+---+---
 4 | 5 | 6
---+---+---
 7 | 8 | 9
```

## Project structure

```text
Tic-Tac-Toe-Python/
├── main.py                 # Menu, user interaction, and game flow
├── game_logic.py           # Board operations and game rules
├── tests/
│   └──test_game_logic.py   # Unit tests
└── README.md               # Project documentation
```

## Python concepts demonstrated

- Variables, strings, lists, and dictionaries
- Functions and module imports
- `if` / `elif` / `else` conditions
- `while` and `for` loops
- Input validation and exception handling
- Random selection with the `random` module
- Unit testing with Python's built-in `unittest` module

## Learning notes

Study the functions in `game_logic.py` first, then follow `play_round()` in `main.py` to understand how a move is accepted, displayed, and checked for a win or draw. Try changing the game rules or replacing the random computer move with a strategy you implement yourself.

This is a learning mini-project. Understand the code, run it locally, and make your own improvements before presenting it as your work sample.
