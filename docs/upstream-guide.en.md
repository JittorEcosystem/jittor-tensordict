# Official guides and discovery

[中文](upstream-guide.md) · [README](../README.en.md)

Link to the fixed upstream commit `c34264a58b12471dc3e2913ea586b32431872d4c` instead of maintaining a duplicate full tutorial:

- [Getting started](https://github.com/pytorch/tensordict/tree/c34264a58b12471dc3e2913ea586b32431872d4c/GETTING_STARTED.md)
- [Official tutorials](https://github.com/pytorch/tensordict/tree/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials)
- [Gallery](https://github.com/pytorch/tensordict/tree/c34264a58b12471dc3e2913ea586b32431872d4c/gallery)
- [Benchmark examples](https://github.com/pytorch/tensordict/tree/c34264a58b12471dc3e2913ea586b32431872d4c/benchmarks)

This repository documents only Jittor installation, source guards and device evidence requirements. Upstream examples can require models, distributed services or other integrations; host fixtures do not establish their usability. A verl training stack may additionally require separately installed and validated TensorDict, Transformers and vLLM integrations.

`support/upstream-catalog.json` is reproducible discovery data: official test files, API modules, tutorials/examples. Discovery counts are not supported-feature counts or a coverage denominator. Actual parametrized pytest nodes are recorded only during collection.

```bash
python tools/upstream_inventory.py
python tools/upstream_inventory.py --write-catalog
```

`upstream/lock.json` pins version, commit and every snapshot file hash. The snapshot carries the complete official test directory and license, not the full project source. Default suites select only a subset. Validation rejects changed, missing and added files. On upgrade, reimport a reviewed commit; do not refresh hashes merely to suppress an integrity failure.

Minimal API example: [examples/minimal.py](../examples/minimal.py). Run `python examples/minimal.py` inside the dedicated deployed frontend environment. This attempts real execution and is not a host CI acceptance result.

[Support scope](support.en.md) presents public APIs, indexing/shapes/batches, nested data, tensorclass, neural networks, probabilistic modules, storage, distributed operations and graph execution before adapter contracts. Discovery reads pinned root/nn `__all__` and the source tree without importing TensorDict or starting JIT. Original entry-point files retain MIT notices and are covered by the per-file lock. New entries start pending and never inherit another row's acceptance.
