"""Command-line Tic-Tac-Toe with two-player and computer modes."""

from game_logic import (
    available_moves,
    check_winner,
    create_board,
    get_computer_move,
    is_draw,
    make_move,
)


def display_board(board):
    """Print the board with positions 1 through 9 shown in empty cells."""
    cells = [str(index + 1) if value == " " else value
             for index, value in enumerate(board)]
    print()
    print(f" {cells[0]} | {cells[1]} | {cells[2]} ")
    print("---+---+---")
    print(f" {cells[3]} | {cells[4]} | {cells[5]} ")
    print("---+---+---")
    print(f" {cells[6]} | {cells[7]} | {cells[8]} ")
    print()


def ask_for_position(board, player_name):
    """Read and validate a player's cell choice; return a zero-based index."""
    while True:
        raw_choice = input(f"{player_name}, choose a cell (1-9): ").strip()
        if not raw_choice.isdigit():
            print("Please enter a number from 1 to 9.")
            continue

        position = int(raw_choice) - 1
        if position not in available_moves(board):
            print("That cell is unavailable. Choose an empty cell.")
            continue
        return position


def play_round(mode, scores):
    """Play one round and update the session scoreboard."""
    board = create_board()
    current_symbol = "X"
    names = {"X": "Player 1", "O": "Player 2"}
    if mode == "computer":
        names["O"] = "Computer"

    print("\nGame started! Enter the number of an empty cell.")
    display_board(board)

    while True:
        current_name = names[current_symbol]

        if mode == "computer" and current_symbol == "O":
            position = get_computer_move(board)
            print(f"Computer chooses cell {position + 1}.")
        else:
            position = ask_for_position(board, current_name)

        # This check protects the board even if the game logic is changed later.
        if not make_move(board, position, current_symbol):
            print("That move could not be made. Please try again.")
            continue

        display_board(board)

        winner = check_winner(board)
        if winner:
            winner_name = names[winner]
            print(f"Congratulations! {winner_name} ({winner}) wins!")
            scores[winner_name] = scores.get(winner_name, 0) + 1
            return

        if is_draw(board):
            print("It's a draw!")
            scores["Draws"] = scores.get("Draws", 0) + 1
            return

        current_symbol = "O" if current_symbol == "X" else "X"


def display_scoreboard(scores):
    """Display wins and draws accumulated during this program session."""
    print("\n----- SCOREBOARD -----")
    if not scores:
        print("No completed rounds yet.")
    else:
        for name, score in scores.items():
            print(f"{name}: {score}")
    print("----------------------\n")


def main():
    """Display the menu and run rounds until the user exits."""
    scores = {}
    print("================================")
    print("       TIC-TAC-TOE GAME")
    print("================================")

    while True:
        print("1. Two-player game")
        print("2. Play against the computer")
        print("3. View scoreboard")
        print("4. Exit")
        choice = input("Select an option (1-4): ").strip()

        if choice == "1":
            play_round("two_player", scores)
            display_scoreboard(scores)
        elif choice == "2":
            play_round("computer", scores)
            display_scoreboard(scores)
        elif choice == "3":
            display_scoreboard(scores)
        elif choice == "4":
            print("Thanks for playing Tic-Tac-Toe. Goodbye!")
            break
        else:
            print("Invalid option. Please choose 1, 2, 3, or 4.\n")


if __name__ == "__main__":
    main()
