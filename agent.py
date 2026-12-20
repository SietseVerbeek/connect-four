class ConnectAgent():
    def __init__(self, colour):
        self.colour = colour
        pass

    # uses the grid as input to return in which column it places its move
    def input_move(Board):
        for row, col in Board:
            print row, col
        
        # returns the colomn and agent colour ov move
        return int(col)
