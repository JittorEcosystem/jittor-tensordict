# Feature and hardware support

[中文](support.md) · [English](support.en.md)

## Unit tests and current acceptance

Recorded Jittor official-test runs: 0; fully passed node/hardware combinations: 0. These are recorded executions, not automatic numerical acceptance. Native PyTorch-only smoke and historical runs do not count as current Jittor runs.

[Test scope and reproducible commands](testing.en.md) · `python tools/run_host_tests.py`

Local host contracts: 151 passed, 5 skipped; no tensor/device execution.

## Acceptance criteria

**Unverified** means no matching evidence, or evidence lacks the required depth; it does not mean unsupported. Host tests validate fixtures, adapters and tooling only. A bounded accepted cell covers only its recorded nodes and assertions: it is not automatically L2 or L3.

| Level | Required evidence |
|---|---|
| L1: runs | Real official API completes without errors; import success alone is insufficient. No numerical-equivalence claim. |
| L2: numerical parity | Independent native PyTorch environment; same upstream version, checkpoint, all parameters and buffers, inputs, seed, dtype and device. Compare outputs/logits/loss and every relevant input and parameter gradient, including None/zero/NaN/Inf masks. Declare dtype-specific atol/rtol before execution; equality is not necessarily bitwise. |
| L3: training/state parity | Multiple steps: loss, parameters and optimizer-state trajectories; checkpoint save/restore where claimed. |
| L4: performance acceptance | Synchronize execution, use realistic declared sizes, compare speed and peak memory against an independent baseline with a declared acceptance threshold; timing alone does not qualify. |

Every applicable level requires actual per-node tensor placement on the declared physical device and zero fallback. A parent-process probe is not worker/node proof. CPU, CUDA, ROCm and Ascend results are independent; one board/dtype/model does not accept an entire family. Inference or non-differentiable features may mark backward not applicable only with a specific reason.

Status meanings: **supported** is bounded by linked evidence; **partial** has explicit limits; **unsupported** requires a known incompatibility; **blocked** describes a recorded prerequisite or unresolved failure, not a pass (retain unverified/limitations until resolved); **not applicable** requires a reason. L1–L4 are acceptance definitions, not newly awarded badges.

For TensorDict, compare keys, shapes, dtypes, values, aliases/mutations and relevant container state. Storage/memmap/serialization claims require persistence and reload checks; no logits are required for container-only operations. Gradients apply only to differentiable operations.

## Official tests

10 original test modules. Each row is a test target, not evidence that every parameterized node or device has passed.

| Test / example and original path | CPU | NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|---|---|
| [test/test_compile.py](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/test/test_compile.py) | unverified | unverified | unverified | unverified |
| [test/test_distributed.py](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/test/test_distributed.py) | unverified | unverified | unverified | unverified |
| [test/test_functorch.py](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/test/test_functorch.py) | unverified | unverified | unverified | unverified |
| [test/test_fx.py](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/test/test_fx.py) | unverified | unverified | unverified | unverified |
| [test/test_h5.py](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/test/test_h5.py) | unverified | unverified | unverified | unverified |
| [test/test_memmap.py](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/test/test_memmap.py) | unverified | unverified | unverified | unverified |
| [test/test_nn.py](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/test/test_nn.py) | unverified | unverified | unverified | unverified |
| [test/test_tensorclass.py](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/test/test_tensorclass.py) | unverified | unverified | unverified | unverified |
| [test/test_tensordict.py](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/test/test_tensordict.py) | unverified | unverified | unverified | unverified |
| [test/test_utils.py](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/test/test_utils.py) | unverified | unverified | unverified | unverified |

## Official examples

11 original example/tutorial scripts with execution entries. Follow each pinned source for dependencies, assets and launch arguments; source discovery does not prove a successful run. Configuration files, helpers and documentation are not standalone acceptance rows.

| Test / example and original path | CPU | NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|---|---|
| [tutorials/sphinx_tuto/data_fashion.py](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/data_fashion.py) | unverified | unverified | unverified | unverified |
| [tutorials/sphinx_tuto/export.py](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/export.py) | unverified | unverified | unverified | unverified |
| [tutorials/sphinx_tuto/streamed_tensordict.py](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/streamed_tensordict.py) | unverified | unverified | unverified | unverified |
| [tutorials/sphinx_tuto/tensorclass_fashion.py](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/tensorclass_fashion.py) | unverified | unverified | unverified | unverified |
| [tutorials/sphinx_tuto/tensorclass_imagenet.py](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/tensorclass_imagenet.py) | unverified | unverified | unverified | unverified |
| [tutorials/sphinx_tuto/tensordict_keys.py](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/tensordict_keys.py) | unverified | unverified | unverified | unverified |
| [tutorials/sphinx_tuto/tensordict_memory.py](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/tensordict_memory.py) | unverified | unverified | unverified | unverified |
| [tutorials/sphinx_tuto/tensordict_module.py](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/tensordict_module.py) | unverified | unverified | unverified | unverified |
| [tutorials/sphinx_tuto/tensordict_preallocation.py](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/tensordict_preallocation.py) | unverified | unverified | unverified | unverified |
| [tutorials/sphinx_tuto/tensordict_shapes.py](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/tensordict_shapes.py) | unverified | unverified | unverified | unverified |
| [tutorials/sphinx_tuto/tensordict_slicing.py](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/tensordict_slicing.py) | unverified | unverified | unverified | unverified |

Local adapter/tool contracts and evidence schemas belong in the [maintenance record](../support/README.en.md). They do not grant support to official tests or examples.

[Testing / 测试](testing.en.md) · [Official guides / 官方教程](upstream-guide.en.md) · [Benchmarks / 测速](benchmarks.en.md)
