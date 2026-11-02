# Feature and hardware support

[中文](support.md) · [English](support.en.md)

## Unit tests and current acceptance

Host contracts: 148 passed, 5 skipped; no tensor/device execution. Missing external oracle bootstrap remains an explicit skip.

Recorded Jittor official-test runs: 0; fully passed node/hardware combinations: 0. These are recorded executions, not automatic numerical acceptance. Native PyTorch-only smoke and historical runs do not count as current Jittor runs.

[Test scope and reproducible commands](testing.en.md) · `python tools/run_host_tests.py`

### Adapter and tooling contracts

These are the existing local checks, not the full upstream feature list. Fixture success does not accept an end-to-end workflow.

| Capability | Host evidence | CPU | NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|---|---|---|
| Private accepted-leaf registry and validators | fixture_subset_passed | unverified | unverified | unverified | unverified |
| Detached packed reconstruction via public nested API | fixture_subset_passed | unverified | unverified | unverified | unverified |
| Source-pinned pickle transport preserving storage metadata | fixture_subset_passed | unverified | unverified | unverified | unverified |
| Opt-in verl position_ids reconstruction at axis2 | fixture_subset_passed | unverified | unverified | unverified | unverified |
| Batch indexing and clone microbenchmark | tool_negative_controls_only; numerical execution unverified | unverified | unverified | unverified | unverified |
| Field selection and clone microbenchmark | tool_negative_controls_only; numerical execution unverified | unverified | unverified | unverified | unverified |
| Stack two batches microbenchmark | tool_negative_controls_only; numerical execution unverified | unverified | unverified | unverified | unverified |
| Selected official container/utility tests | tool_negative_controls_only; numerical execution unverified | unverified | unverified | unverified | unverified |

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

## Official capability inventory

Pinned upstream: [TensorDict 0.10.0 @ c34264a58b12](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/README.md).

142 source-backed entries in 12 groups. Public APIs, container operations and optional tutorials are separate dimensions and can overlap; the count is not a support percentage or a promise that every cross-product works.

Each source link points to the pinned official implementation, configuration, example or guide. Optional guides and prototype modules remain optional/prototype candidates. A pending row means no Jittor acceptance evidence, not that upstream lacks the capability.

This is a review inventory derived from declared entry points, not an exhaustive behavioral specification. Shapes, nested layouts, dtypes, storage backends, worker processes and hardware combinations need separate execution cases. Configuration/source-module/test-file inventories remain available in the [upstream guide](upstream-guide.en.md).

### Containers and structure conversion

| Capability / official source | CPU | NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|---|---|
| [LazyStackedTensorDict: lazy stacked container](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/_lazy.py) | unverified | unverified | unverified | unverified |
| [TensorDict: named tensor batch container](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/_td.py) | unverified | unverified | unverified | unverified |
| [TensorDictBase: public container interface](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/base.py) | unverified | unverified | unverified | unverified |
| [UnbatchedTensor: unbatched tensor wrapper](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/_unbatched.py) | unverified | unverified | unverified | unverified |
| [from_any: containers and structure conversion public API](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/base.py) | unverified | unverified | unverified | unverified |
| [from_dict: containers and structure conversion public API](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/base.py) | unverified | unverified | unverified | unverified |
| [from_namedtuple: containers and structure conversion public API](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/base.py) | unverified | unverified | unverified | unverified |
| [from_pytree: containers and structure conversion public API](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/_td.py) | unverified | unverified | unverified | unverified |
| [from_struct_array: containers and structure conversion public API](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/base.py) | unverified | unverified | unverified | unverified |
| [from_tuple: containers and structure conversion public API](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/base.py) | unverified | unverified | unverified | unverified |
| [fromkeys: containers and structure conversion public API](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/_td.py) | unverified | unverified | unverified | unverified |
| [is_batchedtensor: containers and structure conversion public API](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/utils.py) | unverified | unverified | unverified | unverified |
| [is_tensor_collection: containers and structure conversion public API](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/_td.py) | unverified | unverified | unverified | unverified |
| [make_tensordict: containers and structure conversion public API](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/functional.py) | unverified | unverified | unverified | unverified |
| [make_tensordict: containers and structure conversion public API](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/common.py) | unverified | unverified | unverified | unverified |

### Keys, indexing and field operations

| Capability / official source | CPU | NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|---|---|
| [NestedKey: nested-key type](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/_nestedkey.py) | unverified | unverified | unverified | unverified |
| [get_defaults_to_none: keys, indexing and field operations public API](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/base.py) | unverified | unverified | unverified | unverified |
| [parse_tensor_dict_string: keys, indexing and field operations public API](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/utils.py) | unverified | unverified | unverified | unverified |
| [set_get_defaults_to_none: keys, indexing and field operations public API](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/base.py) | unverified | unverified | unverified | unverified |
| [unravel_key: keys, indexing and field operations public API](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/utils.py) | unverified | unverified | unverified | unverified |
| [unravel_key_list: keys, indexing and field operations public API](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/utils.py) | unverified | unverified | unverified | unverified |
| [Slicing, boolean/advanced indexing and batch assignment](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/_td.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/tensordict_slicing.py) | unverified | unverified | unverified | unverified |
| [Field selection, exclusion, renaming and updates](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/base.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/tensordict_keys.py) | unverified | unverified | unverified | unverified |
| [Nested-key access and key flattening/unflattening](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/_nestedkey.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/base.py) | unverified | unverified | unverified | unverified |

### Shape and batch operations

| Capability / official source | CPU | NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|---|---|
| [cat: shape and batch operations public API](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/_td.py) | unverified | unverified | unverified | unverified |
| [dense_stack_tds: shape and batch operations public API](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/functional.py) | unverified | unverified | unverified | unverified |
| [lazy_legacy: shape and batch operations public API](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/utils.py) | unverified | unverified | unverified | unverified |
| [lazy_stack: shape and batch operations public API](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/_td.py) | unverified | unverified | unverified | unverified |
| [list_to_stack: shape and batch operations public API](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/utils.py) | unverified | unverified | unverified | unverified |
| [maybe_dense_stack: shape and batch operations public API](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/_td.py) | unverified | unverified | unverified | unverified |
| [merge_tensordicts: shape and batch operations public API](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/functional.py) | unverified | unverified | unverified | unverified |
| [pad: shape and batch operations public API](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/functional.py) | unverified | unverified | unverified | unverified |
| [pad_sequence: shape and batch operations public API](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/functional.py) | unverified | unverified | unverified | unverified |
| [set_lazy_legacy: shape and batch operations public API](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/utils.py) | unverified | unverified | unverified | unverified |
| [set_list_to_stack: shape and batch operations public API](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/utils.py) | unverified | unverified | unverified | unverified |
| [stack: shape and batch operations public API](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/_td.py) | unverified | unverified | unverified | unverified |
| [Permute, transpose, squeeze, unsqueeze and expand](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/base.py) | unverified | unverified | unverified | unverified |
| [Split, chunk, unbind and gather](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/base.py) | unverified | unverified | unverified | unverified |
| [Batch-size and leaf-shape constraints](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/base.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/tensordict_shapes.py) | unverified | unverified | unverified | unverified |
| [Reshape, view, flatten and unflatten](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/base.py) | unverified | unverified | unverified | unverified |

### Nested data and tensorclass

| Capability / official source | CPU | NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|---|---|
| [MetaData: nested data and tensorclass public API](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/tensorclass.py) | unverified | unverified | unverified | unverified |
| [NonTensorData: nested data and tensorclass public API](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/tensorclass.py) | unverified | unverified | unverified | unverified |
| [NonTensorDataBase: nested data and tensorclass public API](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/tensorclass.py) | unverified | unverified | unverified | unverified |
| [NonTensorStack: nested data and tensorclass public API](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/tensorclass.py) | unverified | unverified | unverified | unverified |
| [TensorClass: typed tensor data class](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/tensorclass.py) | unverified | unverified | unverified | unverified |
| [capture_non_tensor_stack: nested data and tensorclass public API](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/utils.py) | unverified | unverified | unverified | unverified |
| [default_is_leaf: nested data and tensorclass public API](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/base.py) | unverified | unverified | unverified | unverified |
| [from_dataclass: nested data and tensorclass public API](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/tensorclass.py) | unverified | unverified | unverified | unverified |
| [is_leaf_nontensor: nested data and tensorclass public API](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/base.py) | unverified | unverified | unverified | unverified |
| [is_non_tensor: nested data and tensorclass public API](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/utils.py) | unverified | unverified | unverified | unverified |
| [is_tensorclass: nested data and tensorclass public API](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/utils.py) | unverified | unverified | unverified | unverified |
| [set_capture_non_tensor_stack: nested data and tensorclass public API](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/utils.py) | unverified | unverified | unverified | unverified |
| [tensorclass: tensor data-class decorator](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/tensorclass.py) | unverified | unverified | unverified | unverified |
| [Nested/ragged leaves and padded conversion](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/_lazy.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/base.py) / [3](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/test/test_tensordict.py) | unverified | unverified | unverified | unverified |
| [Tensorclass fields, indexing and tensor operations](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/tensorclass.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/test/test_tensorclass.py) | unverified | unverified | unverified | unverified |

### Leaf tensor operations and numerical utilities

| Capability / official source | CPU | NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|---|---|
| [assert_allclose_td: leaf tensor operations and numerical utilities public API](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/utils.py) | unverified | unverified | unverified | unverified |
| [assert_close: leaf tensor operations and numerical utilities public API](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/utils.py) | unverified | unverified | unverified | unverified |
| [Leaf-wise apply/map and cloning](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/base.py) | unverified | unverified | unverified | unverified |
| [Leaf arithmetic, reductions and gradient interfaces](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/_reductions.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/_torch_func.py) / [3](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/test/test_tensordict.py) | unverified | unverified | unverified | unverified |

### Neural-network modules and parameter management

| Capability / official source | CPU | NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|---|---|
| [TensorDictParams: parameter and buffer container](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/__init__.py) | unverified | unverified | unverified | unverified |
| [as_tensordict_module: neural-network modules and parameter management public API](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/__init__.py) | unverified | unverified | unverified | unverified |
| [from_module: neural-network modules and parameter management public API](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/_td.py) | unverified | unverified | unverified | unverified |
| [from_modules: neural-network modules and parameter management public API](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/_td.py) | unverified | unverified | unverified | unverified |
| [EnsembleModule: neural-network modules and parameter management public API](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/ensemble.py) | unverified | unverified | unverified | unverified |
| [TensorDictModule: key-based module wrapper](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/common.py) | unverified | unverified | unverified | unverified |
| [TensorDictModuleBase: neural-network modules and parameter management public API](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/common.py) | unverified | unverified | unverified | unverified |
| [TensorDictModuleWrapper: neural-network modules and parameter management public API](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/common.py) | unverified | unverified | unverified | unverified |
| [TensorDictParams: parameter and buffer container](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/params.py) | unverified | unverified | unverified | unverified |
| [TensorDictSequential: key-based module sequence](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/sequence.py) | unverified | unverified | unverified | unverified |
| [WrapModule: neural-network modules and parameter management public API](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/common.py) | unverified | unverified | unverified | unverified |
| [as_tensordict_module: neural-network modules and parameter management public API](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/__init__.py) | unverified | unverified | unverified | unverified |
| [dispatch: neural-network modules and parameter management public API](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/common.py) | unverified | unverified | unverified | unverified |
| [get_functional: neural-network modules and parameter management public API](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/functional_modules.py) | unverified | unverified | unverified | unverified |
| [is_functional: neural-network modules and parameter management public API](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/functional_modules.py) | unverified | unverified | unverified | unverified |
| [make_functional: neural-network modules and parameter management public API](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/functional_modules.py) | unverified | unverified | unverified | unverified |
| [repopulate_module: neural-network modules and parameter management public API](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/functional_modules.py) | unverified | unverified | unverified | unverified |
| [set_skip_existing: neural-network modules and parameter management public API](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/utils.py) | unverified | unverified | unverified | unverified |
| [skip_existing: neural-network modules and parameter management public API](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/utils.py) | unverified | unverified | unverified | unverified |
| [CUDA graph execution implementation](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/cudagraphs.py) | unverified | unverified | unverified | unverified |

### Probabilistic modules and distributions

| Capability / official source | CPU | NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|---|---|
| [AddStateIndependentNormalScale: probabilistic modules and distributions public API](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/distributions/__init__.py) | unverified | unverified | unverified | unverified |
| [CompositeDistribution: composite probability distribution](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/distributions/__init__.py) | unverified | unverified | unverified | unverified |
| [InteractionType: probabilistic modules and distributions public API](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/probabilistic.py) | unverified | unverified | unverified | unverified |
| [NormalParamExtractor: probabilistic modules and distributions public API](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/distributions/__init__.py) | unverified | unverified | unverified | unverified |
| [OneHotCategorical: probabilistic modules and distributions public API](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/distributions/__init__.py) | unverified | unverified | unverified | unverified |
| [ProbabilisticTensorDictModule: probabilistic sampling module](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/probabilistic.py) | unverified | unverified | unverified | unverified |
| [ProbabilisticTensorDictSequential: probabilistic modules and distributions public API](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/probabilistic.py) | unverified | unverified | unverified | unverified |
| [TruncatedNormal: probabilistic modules and distributions public API](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/distributions/__init__.py) | unverified | unverified | unverified | unverified |
| [add_custom_mapping: probabilistic modules and distributions public API](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/utils.py) | unverified | unverified | unverified | unverified |
| [biased_softplus: probabilistic modules and distributions public API](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/utils.py) | unverified | unverified | unverified | unverified |
| [composite_lp_aggregate: probabilistic modules and distributions public API](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/__init__.py) | unverified | unverified | unverified | unverified |
| [inv_softplus: probabilistic modules and distributions public API](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/utils.py) | unverified | unverified | unverified | unverified |
| [mappings: probabilistic modules and distributions public API](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/utils.py) | unverified | unverified | unverified | unverified |
| [rand_one_hot: probabilistic modules and distributions public API](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/distributions/__init__.py) | unverified | unverified | unverified | unverified |
| [set_composite_lp_aggregate: probabilistic modules and distributions public API](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/__init__.py) | unverified | unverified | unverified | unverified |
| [set_interaction_type: probabilistic modules and distributions public API](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/probabilistic.py) | unverified | unverified | unverified | unverified |
| [Composite distribution implementation](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/distributions/composite.py) | unverified | unverified | unverified | unverified |
| [Continuous distribution module](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/distributions/continuous.py) | unverified | unverified | unverified | unverified |
| [Discrete distribution module](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/distributions/discrete.py) | unverified | unverified | unverified | unverified |
| [Truncated normal distribution implementation](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/distributions/truncated_normal.py) | unverified | unverified | unverified | unverified |
| [Distribution parameter transformation utilities](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/distributions/utils.py) | unverified | unverified | unverified | unverified |

### Storage, memory mapping and serialization

| Capability / official source | CPU | NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|---|---|
| [MemoryMappedTensor: memory-mapped tensor](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/memmap.py) | unverified | unverified | unverified | unverified |
| [PersistentTensorDict: persistent container](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/persistent.py) | unverified | unverified | unverified | unverified |
| [from_consolidated: storage, memory mapping and serialization public API](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/_td.py) | unverified | unverified | unverified | unverified |
| [from_h5: storage, memory mapping and serialization public API](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/base.py) | unverified | unverified | unverified | unverified |
| [load: storage, memory mapping and serialization public API](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/_td.py) | unverified | unverified | unverified | unverified |
| [load_memmap: storage, memory mapping and serialization public API](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/_td.py) | unverified | unverified | unverified | unverified |
| [memmap: storage, memory mapping and serialization public API](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/_td.py) | unverified | unverified | unverified | unverified |
| [save: storage, memory mapping and serialization public API](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/_td.py) | unverified | unverified | unverified | unverified |
| [Consolidated storage and reconstruction](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/_td.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/base.py) | unverified | unverified | unverified | unverified |
| [HDF5 persistence](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/persistent.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/test/test_h5.py) | unverified | unverified | unverified | unverified |
| [Structure locking, in-place updates and preallocation](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/base.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/tensordict_preallocation.py) | unverified | unverified | unverified | unverified |
| [Serialization and cross-process reconstruction](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/_reductions.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/test/test_tensordict.py) | unverified | unverified | unverified | unverified |

### Devices and distributed transport

| Capability / official source | CPU | NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|---|---|
| [Device/dtype conversion and pinned memory](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/benchmarks/common/h2d_test.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/base.py) | unverified | unverified | unverified | unverified |
| [Distributed send/recv/gather and asynchronous transport](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/docs/source/distributed.rst) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/base.py) / [3](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/test/test_distributed.py) | unverified | unverified | unverified | unverified |
| [Shared memory and multiprocessing exchange](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/base.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/test/test_distributed.py) | unverified | unverified | unverified | unverified |

### Function transforms, compilation and graphs

| Capability / official source | CPU | NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|---|---|
| [CudaGraphModule: CUDA graph module entry point](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/__init__.py) | unverified | unverified | unverified | unverified |
| [Prototype FX graph optimization](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/prototype/fx.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/test/test_fx.py) | unverified | unverified | unverified | unverified |
| [PyTree registration and structure conversion](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/benchmarks/common/pytree_benchmarks_test.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/_pytree.py) | unverified | unverified | unverified | unverified |
| [torch.compile integration entry points](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/benchmarks/compile/compile_td_test.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/test/test_compile.py) | unverified | unverified | unverified | unverified |
| [vmap/functorch and functional modules](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/functional_modules.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/test/test_functorch.py) | unverified | unverified | unverified | unverified |

### Additional public APIs and new module entry points

| Capability / official source | CPU | NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|---|---|
| [Container context management](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/_contextlib.py) | unverified | unverified | unverified | unverified |
| [Dataset interoperability entry point](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/_datasets.py) | unverified | unverified | unverified | unverified |
| [Tensor collection protocol](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/_tensorcollection.py) | unverified | unverified | unverified | unverified |
| [TensorDict compatibility import entry point](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/tensordict.py) | unverified | unverified | unverified | unverified |

### Official tutorials and optional-feature guidance

| Capability / official source | CPU | NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|---|---|
| [Distributed transport (official guide/example)](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/docs/source/distributed.rst) | unverified | unverified | unverified | unverified |
| [FX prototype (official guide/example)](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/docs/source/fx.rst) | unverified | unverified | unverified | unverified |
| [Container operation overview (official guide/example)](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/docs/source/overview.rst) | unverified | unverified | unverified | unverified |
| [Neural-network reference API (official guide/example)](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/docs/source/reference/nn.rst) | unverified | unverified | unverified | unverified |
| [Tensorclass reference API (official guide/example)](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/docs/source/reference/tc.rst) | unverified | unverified | unverified | unverified |
| [Container reference API (official guide/example)](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/docs/source/reference/td.rst) | unverified | unverified | unverified | unverified |
| [Saving and loading (official guide/example)](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/docs/source/saving.rst) | unverified | unverified | unverified | unverified |
| [Fashion data loading (official guide/example)](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/data_fashion.py) | unverified | unverified | unverified | unverified |
| [Model export example (official guide/example)](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/export.py) | unverified | unverified | unverified | unverified |
| [Streaming TensorDict example (official guide/example)](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/streamed_tensordict.py) | unverified | unverified | unverified | unverified |
| [Tensorclass Fashion example (official guide/example)](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/tensorclass_fashion.py) | unverified | unverified | unverified | unverified |
| [Tensorclass ImageNet example (official guide/example)](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/tensorclass_imagenet.py) | unverified | unverified | unverified | unverified |
| [Keys and nested structures (official guide/example)](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/tensordict_keys.py) | unverified | unverified | unverified | unverified |
| [Memory management (official guide/example)](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/tensordict_memory.py) | unverified | unverified | unverified | unverified |
| [Key-driven neural networks (official guide/example)](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/tensordict_module.py) | unverified | unverified | unverified | unverified |
| [Preallocation and in-place writes (official guide/example)](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/tensordict_preallocation.py) | unverified | unverified | unverified | unverified |
| [Shape and batch semantics (official guide/example)](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/tensordict_shapes.py) | unverified | unverified | unverified | unverified |
| [Slicing and indexing (official guide/example)](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/tensordict_slicing.py) | unverified | unverified | unverified | unverified |


Each accepted cell requires matching framework/integration/upstream identity, physical platform, zero fallback delta, full successful lifecycle of every required node and a separate PyTorch oracle with reviewed numerical assertions. Hardware-specific exceptions remain scoped.

[Testing / 测试](testing.en.md) · [Capability discovery / 能力目录](upstream-guide.en.md) · [Benchmarks / 测速](benchmarks.en.md)

Update scope and actual evidence, then run `python tools/support_matrix.py --update`. Host tests never automatically grant device support. See the support record schema.
