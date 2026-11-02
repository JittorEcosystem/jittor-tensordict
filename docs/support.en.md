# Feature and hardware support

[中文](support.md) · [English](support.en.md)

## Unit tests and current acceptance

Recorded Jittor official-test runs: 0; fully passed node/hardware combinations: 0. These are recorded executions, not automatic numerical acceptance. Native PyTorch-only smoke and historical runs do not count as current Jittor runs.

[Test scope and reproducible commands](testing.en.md) · `python tools/run_host_tests.py`

Local host contracts: 163 passed, 5 skipped; no tensor/device execution.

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

## Tests and examples

Unit tests are aggregated into one row; example tasks follow in the same table, grouped by their upstream task directory. Source discovery is not runtime acceptance.

| Test / example | CPU | NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|---|---|
| [Unit tests](testing.en.md) | unverified | unverified | unverified | unverified |
| [data_fashion](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/data_fashion.py) | unverified | unverified | unverified | unverified |
| [export](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/export.py) | unverified | unverified | unverified | unverified |
| [streamed_tensordict](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/streamed_tensordict.py) | unverified | unverified | unverified | unverified |
| [tensorclass_fashion](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/tensorclass_fashion.py) | unverified | unverified | unverified | unverified |
| [tensorclass_imagenet](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/tensorclass_imagenet.py) | unverified | unverified | unverified | unverified |
| [tensordict_keys](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/tensordict_keys.py) | unverified | unverified | unverified | unverified |
| [tensordict_memory](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/tensordict_memory.py) | unverified | unverified | unverified | unverified |
| [tensordict_module](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/tensordict_module.py) | unverified | unverified | unverified | unverified |
| [tensordict_preallocation](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/tensordict_preallocation.py) | unverified | unverified | unverified | unverified |
| [tensordict_shapes](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/tensordict_shapes.py) | unverified | unverified | unverified | unverified |
| [tensordict_slicing](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/tensordict_slicing.py) | unverified | unverified | unverified | unverified |

Example task rows link to pinned upstream directories. Flat tutorials without separate task directories remain individual topics. Script identities, evidence and limitations remain in the [testing records](testing.en.md). A passing variant does not accept every script, model or hardware combination in the task.

For each task, select a runnable representative configuration before testing and record its script, checkpoint/model size, dtype, device, tolerances and target acceptance level. Compare Jittor with an independent native reference under the same configuration. Acceptance does not require every script in the directory. Unselected variants or hardware-unavailable large models remain unverified, not failed; partial describes limited coverage, not failure of an accepted representative configuration.


Unit-test evidence remains bounded by its recorded nodes and hardware. Any accepted subset is partial here, even when every module has some evidence; a full-suite pass requires complete collection and execution evidence. Module/node mappings and limitations are linked from the testing guide. Host tests and native PyTorch runs never promote this row.

Local adapter/tool contracts and evidence schemas belong in the [maintenance record](../support/README.en.md). They do not grant support to official tests or examples.

[Testing / 测试](testing.en.md) · [Official guides / 官方教程](upstream-guide.en.md) · [Benchmarks / 测速](benchmarks.en.md)
