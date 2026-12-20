import numpy as np
import torch
from torch import nn

# device = (
#     torch.accelerator.current_accelerator().type
#     if torch.accelerator.is_available()
#     else "cpu"
# )
device = "cpu"
print(f"Using {device} device")

rng = np.random.default_rng()


class NNPlayer(nn.Module):
    def __init__(self, grid_height: int, grid_width: int, list_pos: int = 0) -> None:
        super().__init__()
        self.list_pos = list_pos
        self.flatten = nn.Flatten(0)
        self.linear_relu_stack = nn.Sequential(
            nn.Linear(grid_height * grid_width, 512),
            nn.ReLU(),
            nn.Linear(512, 512),
            nn.ReLU(),
            nn.Linear(512, grid_width),
        )

    def evolve(self, std_dev: float = 0.1, mutation_prob: float = 0.1):
        with torch.no_grad():
            for param in self.parameters():
                mask = torch.rand_like(param) < mutation_prob
                param.add_(torch.randn_like(param) * std_dev)

    def copy_weights(self, model: "NNPlayer"):
        self.load_state_dict(model.state_dict())

    def forward(self, x):
        x = self.flatten(x)
        print(x.shape)
        logits = self.linear_relu_stack(x)
        return logits


class Generation:
    def __init__(self, agents: list[nn.Module]) -> None:
        self.agents = agents

    def generate_next(self, ranking: list[int]):
        pass

    def play(self, pairings: int, duels: int):
        pairs = np.ndarray((pairings, len(self.agents) // 2, 2))
        for _ in range(pairings):
            rng.permutation(len(self.agents))


def seed_NN_models(N: int, grid_height: int, grid_width: int) -> list[NNPlayer]:
    return [NNPlayer(grid_width, grid_height, i) for i in range(N)]


lampie = NNPlayer(7, 7)
lampie.to(device)
board = torch.zeros((7, 7), device=device)
print(lampie(board))
