import numpy as np


class vier_oprij:
    def __init__(self, a, b, c, d):
        self.board = np.zeros((7, 7), dtype=int)
        self._update_boards()

    def _update_boards(self):
        self.diagonal_board = np.fliplr(self.board)
        self.boards = [
            self.board,  # Horizontaal
            self.board.T,  # Verticaal
            self.diagonal_board,  # Diagonaal \
            self.diagonal_board.T,  # Diagonaal /
        ]

    def make_move(self, player, column):
        # Implement the logic to make a move in the specified column for the given player
        # make move
        self._update_boards()

    def available_moves(self):
        # Implement the logic to return a list of available moves (columns) on the board
        pass

    def is_there_a_winner_with_boardss(self, player1, player2):

        for board in self.boards:
            for i in range(board.shape[0]):
                for j in range(board.shape[1] - 3):
                    total = np.sum(board[i, j : j + 4])

                    if total == 4:
                        return True, player1

                    elif total == 40:
                        return True, player2
        return None, None

    def is_there_a_winner(self, player1, player2):

        for board in self.boards:
            for i in range(board.shape[0]):
                for j in range(board.shape[1] - 3):
                    total = np.sum(board[i, j : j + 4])

                    if total == 4:
                        return True, player1

                    elif total == 40:
                        return True, player2
        return None, None


if __name__ == "__main__":
    pass
