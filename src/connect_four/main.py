import numpy as np

from connect_four.gameloop.loop import Duncan, Game


def main():
    a = np.zeros((7, 7))
    b = Duncan()
    game = Game(a, b, b)
    game.run()
