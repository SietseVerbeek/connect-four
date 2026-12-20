from connect_four.evo import NNPlayer
from connect_four.game import vier_oprij
from connect_four.loop import Game, NNAdapter, ManualAgent
import time
from functools import wraps


def time_wrapper(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()

        result = func(*args, **kwargs)

        end = time.perf_counter()
        print(f"{func.__name__} took {end - start:.6f} seconds")

        return result
    return wrapper

@time_wrapper
def main():
    device = "cpu"
    model_1 = NNPlayer(grid_height=7, grid_width=7, list_pos=0).to(device)
    model_2 = NNPlayer(grid_height=7, grid_width=7, list_pos=1).to(device)

    agent1 = NNAdapter(model_1, speler_id=1)
    agent2 = NNAdapter(model_2, speler_id=2)

    game = Game(vier_oprij(width=7, height=7), agent1, agent2)
    winnaar = game.run()
    print(f"Winnaar: {winnaar}")

if __name__ == "__main__":
    main()