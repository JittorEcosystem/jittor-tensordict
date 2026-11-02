"""The fixed component scenario migrated from Jittor core."""
def _tensordict_index_and_stack(torch):
    """TensorDict integer/bool/lazy indexing around a trainable Linear block."""
    from tensordict import TensorDict, lazy_stack

    class Nested(torch.nn.Module):
        def __init__(self):
            super().__init__()
            self.projection = torch.nn.Linear(4, 3)

        def forward(self, sample):
            data = TensorDict({"value": sample}, batch_size=[2, 3])
            data["projected"] = self.projection(data["value"])
            order = torch.tensor([1, 0], dtype=torch.int64, device=sample.device)
            mask = torch.tensor([True, False], dtype=torch.bool, device=sample.device)
            stacked = lazy_stack([data, data], dim=0)
            indexed = data[order]["projected"]
            masked = data[mask]["projected"]
            return indexed + stacked[1]["projected"][order] + masked.expand(2, 3, 3)

    return Nested(), {"sample": ("float32", (2, 3, 4), None)}

CASES = {'tensordict_index_and_stack': (_tensordict_index_and_stack, ('tensordict',))}
