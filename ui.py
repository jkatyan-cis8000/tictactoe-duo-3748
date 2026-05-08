def display_board(board):
    print("\n    1   2   3")
    print("  +---+---+---+")
    for i, row in enumerate(board):
        print(f"{i + 1} |", end="")
        for cell in row:
            print(f" {cell if cell is not None else ' '} |", end="")
        print("\n  +---+---+---+")
    print()


def get_player_input(player):
    while True:
        try:
            row = int(input(f"Player {player}, enter row (1-3): "))
            col = int(input(f"Player {player}, enter column (1-3): "))
            
            if row < 1 or row > 3 or col < 1 or col > 3:
                print("Invalid input! Row and column must be between 1 and 3.")
                continue
            
            return row - 1, col - 1
        except ValueError:
            print("Invalid input! Please enter numbers only.")


def display_winner(winner):
    print(f"\nPlayer {winner} wins! Congratulations!")


def display_draw():
    print("\nIt's a draw! No winner this time.")


def play_again():
    while True:
        response = input("\nDo you want to play again? (yes/no): ").strip().lower()
        if response in ('yes', 'y'):
            return True
        elif response in ('no', 'n'):
            return False
        print("Invalid input! Please enter 'yes' or 'no'.")
