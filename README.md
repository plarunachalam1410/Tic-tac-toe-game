# 🎮 Tic-Tac-Toe Game

[![Python Tests](https://github.com/plarunachalam1410/Tic-tac-toe-game/actions/workflows/python-tests.yml/badge.svg)](https://github.com/plarunachalam1410/Tic-tac-toe-game/actions/workflows/python-tests.yml)

A Python-based Tic-Tac-Toe project featuring two implementations of the classic XO game: a simple terminal-based version and a feature-rich desktop application built using Tkinter.

This project demonstrates Python programming, modular code organization, game logic implementation, basic AI techniques, file handling, and automated testing.

## 📌 Project Overview

The repository contains two versions of Tic-Tac-Toe, developed to demonstrate the progression from a basic command-line game to a more advanced graphical application.

| Feature | Basic Tic-Tac-Toe | Premium Tic-Tac-Toe |
|---|---|---|
| Interface | Terminal-based | Tkinter GUI |
| Gameplay | Basic XO gameplay | Single-player and two-player modes |
| Computer Opponent | Basic | Easy, Medium, and Hard |
| AI Logic | Basic computer moves | Random strategy, tactical moves, and Minimax |
| Player Names | Basic | Supported |
| Score Tracking | Basic | Persistent scoreboard |
| Undo Move | Not included | Supported |
| Automated Tests | Yes | Yes |

## 🕹️ 1. Basic Tic-Tac-Toe

A lightweight, terminal-based implementation of the classic Tic-Tac-Toe game.

**Features**
- Interactive terminal-based gameplay.
- Numbered board positions for selecting moves.
- Game logic for handling player moves.
- Win and draw detection.
- Modular implementation using separate Python files.
- Unit tests for validating game logic.

**Technologies:** Python

**Run the application:**

```bash
cd basic-tic-tac-toe
python main.py
```

**Run the tests:**

```bash
python -m unittest discover -s tests -v
```

## ✨ 2. Premium Tic-Tac-Toe — XO Arena

XO Arena is a graphical desktop version developed using Python Tkinter. It provides an enhanced gaming experience with additional gameplay modes, difficulty levels, and score tracking.

**Features**

- Graphical user interface using Tkinter.
- Single-player mode against the computer.
- Two-player mode.
- Three AI difficulty levels:
  - **Easy:** Random computer moves.
  - **Medium:** Tactical decision-making, including immediate winning moves and blocking opponent wins.
  - **Hard:** Minimax algorithm for optimal computer moves.
- Custom player names.
- Win and draw detection.
- Undo functionality.
- New match option.
- Persistent scoreboard using JSON file storage.
- Automated unit tests for game logic.

**Technologies:** Python, Tkinter, JSON, Minimax Algorithm

**Run the application:**

```bash
cd premium-tic-tac-toe
python main.py
```

**Run the tests:**

```bash
python -m unittest discover -s tests -v
```

> Note: Tkinter is included with many standard Python installations. Some Linux distributions may require installing it separately.

## 📸 Screenshots

### Basic Tic-Tac-Toe

![Basic Tic-Tac-Toe](basic-tic-tac-toe/screenshots/basic%20game.png)

### Premium Tic-Tac-Toe — XO Arena

![Premium Tic-Tac-Toe](premium-tic-tac-toe/screenshots/preimum%20game.png)

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Tkinter | Desktop graphical user interface |
| JSON | Persistent game statistics |
| Minimax Algorithm | Optimal AI decision-making |
| Unit Testing | Validation of game logic |
| Git & GitHub | Version control and project hosting |
| GitHub Actions | Automated testing and continuous integration |

## 📂 Project Structure

```text
Tic-tac-toe-game/
│
├── .github/
│   └── workflows/
│       └── python-tests.yml
│
├── basic-tic-tac-toe/
│   ├── main.py
│   ├── game_logic.py
│   ├── requirements.txt
│   ├── SAMPLE_OUTPUT.txt
│   ├── tests/
│   │   └── test_game_logic.py
│   └── screenshots/
│       └── basic game.png
│
├── premium-tic-tac-toe/
│   ├── main.py
│   ├── game_logic.py
│   ├── stats_store.py
│   ├── requirements.txt
│   ├── data/
│   ├── tests/
│   │   └── test_game_logic.py
│   └── screenshots/
│       └── preimum game.png
│
├── .gitignore
└── README.md
```

## 🧪 Testing and Continuous Integration

Both implementations include automated unit tests to verify their game logic.

GitHub Actions is configured to automatically execute the test suites for both projects when changes are pushed to the `main` branch or when a pull request targets it.

The workflow uses a matrix strategy to test each implementation independently.

**Latest test status:** Both Basic and Premium Tic-Tac-Toe test suites passed in the latest GitHub Actions run.

## 🎯 Learning Outcomes

Through this project, I explored and implemented:

- Python functions, modules, and code organization.
- Conditional logic and data structures.
- Game state management and validation.
- Object-oriented programming concepts.
- GUI development using Tkinter.
- AI decision-making using the Minimax algorithm.
- JSON-based data persistence.
- Unit testing and continuous integration using GitHub Actions.

## 👨‍💻 Author

**Arun**

GitHub: [@plarunachalam1410](https://github.com/plarunachalam1410)

**Repository:** [Tic-Tac-Toe Game](https://github.com/plarunachalam1410/Tic-tac-toe-game)
