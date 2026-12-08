# XO Arena — Tic-Tac-Toe Desktop Game

A polished, locally playable Tic-Tac-Toe desktop application built with **Python and Tkinter**. The project evolves the original terminal-based prototype into a graphical board-game experience.

> The visual direction takes inspiration from modern board-game apps. XO Arena is an independent project and does not use Chess.com branding, logos, or assets.

## Features

- **Two game modes:** Player vs Computer and Two Players on one computer.
- **Three computer difficulty levels:** Easy (random legal move), Medium (takes immediate wins and blocks immediate losses), and Hard (minimax search; plays optimally).
- **Interactive 3 × 3 board:** Select any blank square to place your mark. Empty squares do not display position numbers.
- **Player names:** Customize names in two-player mode; the computer is named automatically in computer mode.
- **Match controls:** Start a new match and undo moves. In computer mode, Undo rolls back the last human/computer turn pair when the computer has already moved.
- **Win and draw detection:** Winning cells are highlighted.
- **Persistent statistics:** Games, X wins, O wins, and draws are saved in `data/stats.json`.
- **No third-party dependencies:** Uses Python's standard library only.

## Requirements

- Python 3.10 or later recommended.
- Tkinter, which is included with most standard Python installations. On some Linux distributions it may need to be installed separately (for example, the `python3-tk` package).

## Run the game

1. Extract the project ZIP.
2. Open the `Tic-Tac-Toe-Arena` folder in VS Code or a terminal.
3. Run:

   ```bash
   python main.py
   ```

4. Choose **Vs computer** or **Two players**, set names / difficulty, and play.

## Run the tests

From the project folder:

```bash
python -m unittest discover -s tests -v
```

## Project structure

```text
Tic-Tac-Toe-Arena/
├── main.py                  # Tkinter graphical interface and match flow
├── game_logic.py            # Rules, win detection, and computer AI
├── stats_store.py           # JSON statistics persistence
├── tests/
│   └── test_game_logic.py   # Automated tests for game rules and AI
├── data/
│   └──stats.json            # Created automatically for saved statistics
└── README.md
```

## Computer opponent

- **Easy:** chooses a random available square.
- **Medium:** takes a winning move when available, blocks an immediate player win, then prefers the centre or a corner.
- **Hard:** uses minimax to evaluate possible game outcomes and choose an optimal move. Tic-Tac-Toe is small enough for the full search to run immediately.

## Learning outcomes

This project demonstrates functions, modules, lists, conditional logic, event-driven GUI programming, input handling, recursive search, basic testing, and JSON file operations.

## Development note

The first version was a command-line prototype. XO Arena is the graphical final version, with the original terminal run suitable for a before/after project demonstration. The final app should be run and explored by the developer before being submitted as evidence of practical Python work.
