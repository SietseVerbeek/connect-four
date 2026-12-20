import numpy as np


class vier_oprij:
    def __init__(self, width: int = 7, height: int = 7):
        self.width = width
        self.height = height
        self.board = np.zeros((height, width), dtype=int)
        self._update_boards()

    def _update_boards(self):
        self.diagonal_board = np.fliplr(self.board)
        self.boards = [
            self.board,  # Horizontaal
            self.board.T,  # Verticaal
        ]

    def update(self, x, value):
        # Implement the logic to make a move in the specified column for the given player
        # make move
        bepaal_y = np.argmax(self.board[x, :] == 0)
        self.board[x, bepaal_y] = value
        if self.is_there_a_winner(last_activity=(x, bepaal_y)):
            return value
        return None

    def available_moves(self) -> np.ndarray:
        return np.argwhere(self.board[self.height - 1, :] == 0)

    def is_there_a_winner(self, last_activity: tuple) -> bool:
        x, y = last_activity
        speler = self.board[x, y]

        # check column winner (y loopt van onder naar boven)
        if y > 2 and np.all(self.board[x, y - 3 : y + 1] == speler):
            print(f"win at last step {x}, {y} player :{speler}")
            return True

        # check row winner
        x_min = max(0, x - 3)
        x_max = min(x, self.width - 4)
        for i in range(x_min, x_max + 1):
            if np.all(self.board[i : i + 4, y] == speler):
                print(f"win at last step {x}, {y} player :{speler}")
                return True

        # check diagonal \
        laagste = min(x, self.height - 1 - y, 3)
        hoogste = min(self.width - 1 - x, y, 3)
        te_checken_lijst = [
            self.board[x + i, y - i]
            for i in range(-laagste, hoogste + 1)
            if 0 <= x + i < self.width and 0 <= y - i < self.height
        ]
        if any(
            np.all(np.array(te_checken_lijst[i : i + 4]) == speler)
            for i in range(len(te_checken_lijst) - 3)
        ):
            print(f"win at last step {x}, {y} player :{speler}")
            return True

        # check diagonal /
        laagste = min(x, y, 3)
        hoogste = min(self.width - 1 - x, self.height - 1 - y, 3)
        te_checken_lijst = [
            self.board[x + i, y + i]
            for i in range(-laagste, hoogste + 1)
            if 0 <= x + i < self.width and 0 <= y + i < self.height
        ]
        if any(
            np.all(np.array(te_checken_lijst[i : i + 4]) == speler)
            for i in range(len(te_checken_lijst) - 3)
        ):
            print(f"win at last step {x}, {y} player :{speler}")
            return True

        return False


if __name__ == "__main__":
    pass
