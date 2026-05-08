from game import Game
from ui import display_board, get_player_input, display_winner, display_draw, play_again


def main():
    while True:
        game = Game()
        display_board(game.get_board())

        while not game.is_game_over():
            player = game.get_current_player()
            row, col = get_player_input(player)

            try:
                game.make_move(row, col)
            except ValueError as e:
                print(f"Invalid move: {e}")
                continue

            display_board(game.get_board())

        winner = game.check_winner()
        if winner:
            display_winner(winner)
        else:
            display_draw()

        if not play_again():
            break


if __name__ == "__main__":
    main()
