import numpy as np

from connect_four.loop import Duncan, Game


def main():
    a = np.zeros((7, 7), dtype=np.uint8)
    b = Duncan()
    game = Game(a, b, b)
    game.run()
