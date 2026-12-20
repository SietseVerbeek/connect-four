import numpy as np
LINES = [(0, 1), (1, 0), (1, 1), (1, -1)]
ROWS = 6
COLS = 7

class vier_oprij:
    def __init__(self):
        self.board = np.zeros((ROWS, COLS), dtype=int)
        # self._update_boards()
        self.last_move = None

    # def _update_boards(self):
    #     self.diagonal_board = np.fliplr(self.board)
    #     self.boards = [
    #         self.board,  # Horizontaal
    #         self.board.T,  # Verticaal
    #         self.diagonal_board,  # Diagonaal \
    #         self.diagonal_board.T,  # Diagonaal /
    #     ]

    def make_move(self, player, column):
        # The board is indexed [row, col]; row 0 is the top, row ROWS - 1 the bottom.
        # Drop the coin into the lowest free row of the column.
        # Raises ValueError if the column is full.
        for row in range(ROWS - 1, -1, -1):
            if self.board[row, column] == 0:
                self.board[row, column] = player.colour

                # self._update_boards()
                self.last_move = (row, column)

                return
        raise ValueError(f"column {column} is full")

    def available_moves(self):
        # if the top row is not filled in the col, it is available
        return [col for col in range(COLS) if self.board[0, col] == 0]
        

    def winner_check(self):
        if self.last_move is None:
            return False

        row, column = self.last_move
        colour = self.board[row][column]


        for d_row, d_col in LINES:
            count = 1  # the coin just placed
            count += self._count_in_direction(row, column, d_row, d_col, colour)
            count += self._count_in_direction(row, column, -d_row, -d_col, colour)
            if count >= 4:
                return True

        return False

    # adds counts of the colour in a hori/vert/diag directional 
    # dictated by d_row and d_col
    # continues until the board the next location is no longer equal to 
    # the colour
    def _count_in_direction(self, row, column, d_row, d_col, colour):
        total = 0
        r, c = row + d_row, column + d_col
        while 0 <= r < ROWS and 0 <= c < COLS and self.board[r][c] == colour:
            total += 1
            r += d_row
            c += d_col
        return total
            

if __name__ == "__main__":
    pass
