import numpy as np
import matplotlib.pyplot as plt
class vier_oprij():
    def __init__(self, a, b, c, d):
        self.board = np.zeros((7, 7), dtype=int)
        self._row_board = self.board.T
        self._diagonal_board = np.fliplr(self.board)

        self.a = a
        self.b = b
        self.c = c
        self.d = d


    def make_move(self, player, column):
        # Implement the logic to make a move in the specified column for the given player
        pass

    def available_moves(self):
        # Implement the logic to return a list of available moves (columns) on the board
        pass

    def is_there_a_winner_with_boardss(self):
        # Implement the logic to check if there is a winner on the board
        winner = False
        player1 = "Guido"


        
        
        return (winner, player1)




if __name__ == "__main__":
    game = vier_oprij(10, 5, 2, 1)
    game2 = vier_oprij(20, 4, 2, 2)

    error = game + game2
