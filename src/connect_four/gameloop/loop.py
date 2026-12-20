from typing import Protocol

import numpy as np
import numpy.typing as npt


class AgentProtocol(Protocol):
    def move(self, board: npt.NDArray) -> int: ...


class Duncan:
    def move(self, board: npt.NDArray) -> int:
        return 1


class Game:
    def __init__(self, grid: npt.NDArray, agent1: AgentProtocol, agent2: AgentProtocol):
        self.grid = grid
        self.turns = np.prod(self.grid.shape).astype("int")
        self.players: list[AgentProtocol] = [agent1, agent2]

    def run(self):
        i = 0
        for turn in range(self.turns):
            print(self.players[turn % 2].move(self.grid))
            i += 1
        print(i)
