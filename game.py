class Game:
    def __init__(self):
        self.board = [[None, None, None], [None, None, None], [None, None, None]]
        self.current_player = 'X'

    def get_board(self):
        return self.board

    def get_current_player(self):
        return self.current_player

    def make_move(self, row, col):
        if not (0 <= row < 3 and 0 <= col < 3):
            raise ValueError("Position out of bounds")
        if self.board[row][col] is not None:
            raise ValueError("Position already taken")
        self.board[row][col] = self.current_player
        self.current_player = 'O' if self.current_player == 'X' else 'X'

    def check_winner(self):
        for i in range(3):
            if self.board[i][0] is not None and self.board[i][0] == self.board[i][1] == self.board[i][2]:
                return self.board[i][0]
            if self.board[0][i] is not None and self.board[0][i] == self.board[1][i] == self.board[2][i]:
                return self.board[0][i]
        if self.board[0][0] is not None and self.board[0][0] == self.board[1][1] == self.board[2][2]:
            return self.board[0][0]
        if self.board[0][2] is not None and self.board[0][2] == self.board[1][1] == self.board[2][0]:
            return self.board[0][2]
        return None

    def is_draw(self):
        if self.check_winner() is not None:
            return False
        for row in self.board:
            for cell in row:
                if cell is None:
                    return False
        return True

    def is_game_over(self):
        return self.check_winner() is not None or self.is_draw()
