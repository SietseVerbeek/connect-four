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
    def __init__(self, width: int = 7, height: int = 7):
        self.width = width
        self.height = height
        self.board = np.zeros((height, width), dtype=int)

    def update(self, x, value):
        if not 0 <= x < self.width:
            raise ValueError(
                f"Wollah kolom {x} is niet binnen het spel van 0 - {self.width - 1}"
                )
        
        kolom = self.board[:, x]
        if kolom[self.height - 1] != 0:
            raise ValueError(f"Er past geen muntje meer in in kolom {x}")
        if kolom[0] == 0:
            bepaal_y = 0
        else:
            afstand_van_boven = int(np.argmax(kolom[::-1] != 0))
            bepaal_y = (self.height - 1) - afstand_van_boven + 1 


        self.board[bepaal_y, x] = value

        if self.is_there_a_winner(last_activity=(bepaal_y, x)):
            return value
        return None

    def available_moves(self) -> np.ndarray:
        return np.argwhere(self.board[self.height - 1, :] == 0).ravel()
    
    def is_there_a_winner(self, last_activity: tuple) -> bool:
        y, x = last_activity
        speler = self.board[y, x]
        if speler == 0:
            return False

        # check column winner (y loopt van onder naar boven)
        if y > 2 and np.all(self.board[y - 3 : y + 1, x] == speler):
            print(f"win at last step {x}, {y} player :{speler}")
            return True

        # check row winner
        x_min = max(0, x - 3)
        x_max = min(x, self.width - 4)
        for i in range(x_min, x_max + 1):
            if np.all(self.board[y, i : i + 4] == speler):
                print(f"win at last step {x}, {y} player :{speler}")
                return True

        # check diagonal \
        laagste = min(x, self.height - 1 - y, 3)
        hoogste = min(self.width - 1 - x, y, 3)
        te_checken_lijst = [
            self.board[y - i, x + i]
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
            self.board[y + i, x + i]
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

    # 1. Verticaal (kolom 0)
    spel = vier_oprij()
    for _ in range(3):
        assert spel.update(0, 1) is None
    assert spel.update(0, 1) == 1


    # 2. Horizontaal (kolommen 1 t/m 4 op hoogte 0)
    spel = vier_oprij()
    for kolom in (1, 2, 3):
        assert spel.update(kolom, 2) is None
    assert spel.update(4, 2) == 2

    # 3. Diagonaal / (x en y lopen samen op van (0, 0) naar (3, 3))
    spel = vier_oprij()
    zetten = [
        (0, 1),
        (1, 2),
        (1, 1),
        (2, 2),
        (2, 2),
        (2, 1),
        (3, 2),
        (3, 2),
        (3, 2),
        (3, 1),
    ]
    winnaar = None
    for kolom, speler in zetten:
        winnaar = spel.update(kolom, speler)
    assert winnaar == 1

    # 4. Diagonaal \ (x loopt op van 0 naar 3, y zakt van 3 naar 0)
    spel = vier_oprij()
    zetten = [
        (0, 2),
        (0, 2),
        (0, 2),
        (0, 1),
        (1, 2),
        (1, 2),
        (1, 1),
        (2, 2),
        (2, 1),
        (3, 1),
    ]
    winnaar = None
    for kolom, speler in zetten:
        winnaar = spel.update(kolom, speler)
    assert winnaar == 1

    # 5. Direct een vooringevuld bord testen zonder losse zetten
    spel = vier_oprij()
    spel.board[3, 2:6] = 2
    assert spel.is_there_a_winner((3, 4)) is True
    assert spel.is_there_a_winner((0, 0)) is False

    print("Alle checks geslaagd")
