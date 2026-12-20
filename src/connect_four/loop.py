from typing import Protocol

import numpy as np


class AgentProtocol(Protocol):
    def move(self, board: vier_oprij, available_moves: np.ndarray) -> int: ...


class Duncan:
    def move(self, board: vier_oprij, available_moves: np.ndarray) -> int:
        return 1


class ManualAgent:
    def move(self, board: vier_oprij, available_moves: np.ndarray) -> int:
        while True:
            try:
                Zet = int(input("Enter column number: "))
                if Zet in available_moves:
                    return Zet
                else:
                    print(f"Invalid move. Available moves are: {available_moves}")
            except ValueError:
                print("Invalid input. Please enter a valid integer.")
                continue


class Game:
    def __init__(self, board: vier_oprij, agent1: AgentProtocol, agent2: AgentProtocol):
        self.board = board
        self.turns = np.prod(self.board.board.shape).astype("int")
        self.players: list[AgentProtocol] = [agent1, agent2]

    def run(self) -> AgentProtocol | None:
        for turn in range(self.turns):
            available_move = self.board.available_moves()
            player_index = turn % 2
            print(f"Turn {turn + 1}: Player {player_index + 1}'s move")
            kolom_zet = self.players[player_index].move(self.board, available_move)

            if self.board.update(kolom_zet, player_index + 1):
                print(f"Player {player_index} has won in turn {turn}!")
                return self.players[player_index]
            print(self.board.board)

        return None
        # pas het board aan en updat self.grid


if __name__ == "__main__":
    from connect_four.game import vier_oprij

    vier_oprij_game = vier_oprij()
    bord = vier_oprij_game.board

    game = Game(vier_oprij_game, ManualAgent(), ManualAgent())
    game.run()
