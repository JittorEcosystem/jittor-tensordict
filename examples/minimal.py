"""Minimal official TensorDict API call after installing and activating the frontend."""
import torch
from tensordict import TensorDict

batch = TensorDict({"observation": torch.ones(4, 8), "reward": torch.zeros(4, 1)}, batch_size=[4])
print(batch[:2].clone())
print(torch.stack([batch, batch], dim=0).batch_size)
