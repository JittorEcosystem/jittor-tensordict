# Validation records

[中文](validation.md) · [English](validation.en.md)

Unit tests first; then common workflows, extensions, scaling and specialized tasks.

Selected configurations, execution results and remaining coverage, organized by task.

Rules: [testing](testing.en.md#acceptance-criteria). Maintenance: [record contract](../support/README.en.md#validation-template).

<a id="unit-tests"></a>

## Unit tests

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | snapshot/test/test_utils.py::test_make_cache_key, snapshot/test/test_utils.py::test_unravel_key, snapshot/test/test_utils.py::test_unravel_key_list[list], snapshot/test/test_utils.py::test_unravel_key_list[tuple], snapshot/test/test_utils.py::test_unravel_key_to_tuple, snapshot/test/test_utils.py::test_isin_2dim[0], snapshot/test/test_utils.py::test_isin_2dim[1], snapshot/test/test_utils.py::test_remove_duplicates_1dim[device0-0-tensor1], snapshot/test/test_utils.py::test_remove_duplicates_1dim[device0-0-tensor3], snapshot/test/test_utils.py::test_remove_duplicates_2dims[device0-0]; x86_64 / x86_64 | Partially verified | [Jittor — test utils cpu jittor](#execution-test-utils-cpu-jittor) | Selected 10 official utility nodes pass on CPU, NVIDIA RTX 4090 CUDA, and Ascend 910B3; remaining nodes are not scored (CUDA device1 remove_duplicates fails in Jittor 0a23c241 ops/sorting.py torch.unique CPU/CUDA scatter). |
| NVIDIA / CUDA | snapshot/test/test_functorch.py::TestPyTree::test_pytree_map, snapshot/test/test_functorch.py::TestPyTree::test_pytree_map_batch, snapshot/test/test_functorch.py::TestPyTree::test_pytree_vs_apply, snapshot/test/test_functorch.py::TestPyTree::test_device_map[dest0], snapshot/test/test_functorch.py::TestPyTree::test_device_map[dest1], snapshot/test/test_functorch.py::TestPyTree::test_shape_map; NVIDIA GeForce RTX 4090 | Partially verified | [Jittor — test functorch cuda jittor](#execution-test-functorch-cuda-jittor) | RTX 4090 CUDA selection covers 6 official TestPyTree nodes (including explicit cuda:0 test_device_map[dest1]); vmap/functorch transform nodes are not scored. |
| NVIDIA / CUDA | test/test_memmap.py | Blocked | — | Blocked on CUDA (RTX 4090) at collection: jittor.compat.torch lacks StorageBase (used by MemoryMappedTensor). |
| NVIDIA / CUDA | test/test_nn.py | Blocked | — | Blocked on CUDA (RTX 4090) at collection: jittor.compat.torch.distributions lacks Binomial. |
| NVIDIA / CUDA | snapshot/test/test_tensorclass.py::TestTensorClass::test_device[device0], snapshot/test/test_tensorclass.py::TestTensorClass::test_device[device1], snapshot/test/test_tensorclass.py::TestTensorClass::test_indexing[True], snapshot/test/test_tensorclass.py::TestTensorClass::test_indexing[False], snapshot/test/test_tensorclass.py::TestTensorClass::test_reshape, snapshot/test/test_tensorclass.py::TestTensorClass::test_permute, snapshot/test/test_tensorclass.py::TestTensorClass::test_squeeze, snapshot/test/test_tensorclass.py::TestTensorClass::test_unsqueeze, snapshot/test/test_tensorclass.py::TestTensorClass::test_view, snapshot/test/test_tensorclass.py::TestTensorClass::test_unbind, snapshot/test/test_tensorclass.py::TestTensorClass::test_select, snapshot/test/test_tensorclass.py::TestTensorClass::test_consolidate[False], snapshot/test/test_tensorclass.py::TestTensorClass::test_to_tensordict, snapshot/test/test_tensorclass.py::TestTensorClass::test_to_lazystack, snapshot/test/test_tensorclass.py::TestTensorClass::test_pre_allocate, snapshot/test/test_tensorclass.py::TestTensorClass::test_nested; NVIDIA GeForce RTX 4090 | Partially verified | [Jittor — test tensorclass cuda jittor](#execution-test-tensorclass-cuda-jittor) | RTX 4090 CUDA selection covers 16 official tensorclass nodes (including explicit cuda:0 test_device[device1]); the remaining test_tensorclass.py nodes are not scored. |
| NVIDIA / CUDA | test/test_tensordict.py | Blocked | — | Blocked on CUDA (RTX 4090) at collection: jittor.compat.torch lacks Tensor.bernoulli_. |
| NVIDIA / CUDA | snapshot/test/test_utils.py::test_make_cache_key, snapshot/test/test_utils.py::test_unravel_key, snapshot/test/test_utils.py::test_unravel_key_list[list], snapshot/test/test_utils.py::test_unravel_key_list[tuple], snapshot/test/test_utils.py::test_unravel_key_to_tuple, snapshot/test/test_utils.py::test_isin_2dim[0], snapshot/test/test_utils.py::test_isin_2dim[1], snapshot/test/test_utils.py::test_remove_duplicates_1dim[device0-0-tensor1], snapshot/test/test_utils.py::test_remove_duplicates_1dim[device0-0-tensor3], snapshot/test/test_utils.py::test_remove_duplicates_2dims[device0-0]; NVIDIA GeForce RTX 4090 | Partially verified | [Jittor — test utils cuda jittor](#execution-test-utils-cuda-jittor) | Selected 10 official utility nodes pass on CPU, NVIDIA RTX 4090 CUDA, and Ascend 910B3; remaining nodes are not scored (CUDA device1 remove_duplicates fails in Jittor 0a23c241 ops/sorting.py torch.unique CPU/CUDA scatter). |
| AMD / ROCm | No configuration recorded | Unverified | — | Unverified |
| Ascend | snapshot/test/test_utils.py::test_make_cache_key, snapshot/test/test_utils.py::test_unravel_key, snapshot/test/test_utils.py::test_unravel_key_list[list], snapshot/test/test_utils.py::test_unravel_key_list[tuple], snapshot/test/test_utils.py::test_unravel_key_to_tuple, snapshot/test/test_utils.py::test_isin_2dim[0], snapshot/test/test_utils.py::test_isin_2dim[1], snapshot/test/test_utils.py::test_remove_duplicates_1dim[device0-0-tensor1], snapshot/test/test_utils.py::test_remove_duplicates_1dim[device0-0-tensor3], snapshot/test/test_utils.py::test_remove_duplicates_2dims[device0-0]; Ascend 910B3 | Partially verified | [Jittor — test utils ascend jittor](#execution-test-utils-ascend-jittor) | Selected 10 official utility nodes pass on CPU, NVIDIA RTX 4090 CUDA, and Ascend 910B3; remaining nodes are not scored (CUDA device1 remove_duplicates fails in Jittor 0a23c241 ops/sorting.py torch.unique CPU/CUDA scatter). |

<a id="tutorials-sphinx-tuto-tensordict-keys-py"></a>

## Tensor fields and nested keys

[Official examples](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/tensordict_keys.py)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | No configuration recorded | Unverified | — | Unverified |
| NVIDIA / CUDA | tutorials/sphinx_tuto/tensordict_keys.py; NVIDIA GeForce RTX 4090 | Partially verified | [Jittor — tutorial:tutorials/sphinx tuto/tensordict keys.py:cuda](#execution-tutorial-tutorials-sphinx-tuto-tensordict-keys-py-cuda) | Other configurations and devices |
| AMD / ROCm | No configuration recorded | Unverified | — | Unverified |
| Ascend | tutorials/sphinx_tuto/tensordict_keys.py; Ascend 910B3 | Partially verified | [Jittor — tutorial:tutorials/sphinx tuto/tensordict keys.py:ascend](#execution-tutorial-tutorials-sphinx-tuto-tensordict-keys-py-ascend) | Other configurations and devices |

<a id="tutorials-sphinx-tuto-tensordict-shapes-py"></a>

## Tensor shapes and batch operations

[Official examples](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/tensordict_shapes.py)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | No configuration recorded | Unverified | — | Unverified |
| NVIDIA / CUDA | tutorials/sphinx_tuto/tensordict_shapes.py | Blocked | — | Blocked on CUDA (RTX 4090): jittor.compat.torch Tensor lacks is_shared() required by LazyStackedTensorDict repr. |
| AMD / ROCm | No configuration recorded | Unverified | — | Unverified |
| Ascend | No configuration recorded | Unverified | — | Unverified |

<a id="tutorials-sphinx-tuto-tensordict-slicing-py"></a>

## Tensor slicing and indexing

[Official examples](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/tensordict_slicing.py)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | No configuration recorded | Unverified | — | Unverified |
| NVIDIA / CUDA | tutorials/sphinx_tuto/tensordict_slicing.py; NVIDIA GeForce RTX 4090 | Partially verified | [Jittor — tutorial:tutorials/sphinx tuto/tensordict slicing.py:cuda](#execution-tutorial-tutorials-sphinx-tuto-tensordict-slicing-py-cuda) | Other configurations and devices |
| AMD / ROCm | No configuration recorded | Unverified | — | Unverified |
| Ascend | tutorials/sphinx_tuto/tensordict_slicing.py; Ascend 910B3 | Partially verified | [Jittor — tutorial:tutorials/sphinx tuto/tensordict slicing.py:ascend](#execution-tutorial-tutorials-sphinx-tuto-tensordict-slicing-py-ascend) | Other configurations and devices |

<a id="tutorials-sphinx-tuto-tensordict-memory-py"></a>

## Tensor devices, shared memory and memory mapping

[Official examples](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/tensordict_memory.py)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | No configuration recorded | Unverified | — | Unverified |
| NVIDIA / CUDA | tutorials/sphinx_tuto/tensordict_memory.py | Blocked | — | Blocked on CUDA (RTX 4090): jittor.compat.torch lacks StorageBase required by MemoryMappedTensor. |
| AMD / ROCm | No configuration recorded | Unverified | — | Unverified |
| Ascend | No configuration recorded | Unverified | — | Unverified |

<a id="tutorials-sphinx-tuto-tensordict-module-py"></a>

## Named-input network modules

[Official examples](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/tensordict_module.py)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | No configuration recorded | Unverified | — | Unverified |
| NVIDIA / CUDA | tutorials/sphinx_tuto/tensordict_module.py | Blocked | — | Blocked on CUDA (RTX 4090): TensorDictModule/TensorDictSequential sections execute, then blocked by missing torch.utils.benchmark (and torch.distributions.LKJCholesky). |
| AMD / ROCm | No configuration recorded | Unverified | — | Unverified |
| Ascend | No configuration recorded | Unverified | — | Unverified |

<a id="tutorials-sphinx-tuto-data-fashion-py"></a>

## TensorDict datasets and training pipelines

[Official examples](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/data_fashion.py)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | No configuration recorded | Unverified | — | Unverified |
| NVIDIA / CUDA | tutorials/sphinx_tuto/data_fashion.py | Blocked | — | Blocked on CUDA (RTX 4090): torchvision.datasets.FashionMNIST is a stub without len(), and MemoryMappedTensor requires missing torch.StorageBase. |
| AMD / ROCm | No configuration recorded | Unverified | — | Unverified |
| Ascend | No configuration recorded | Unverified | — | Unverified |

<a id="tutorials-sphinx-tuto-tensorclass-fashion-py"></a>

## Tensorclass datasets and training pipelines

[Official examples](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/tensorclass_fashion.py)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | No configuration recorded | Unverified | — | Unverified |
| NVIDIA / CUDA | tutorials/sphinx_tuto/tensorclass_fashion.py | Blocked | — | Blocked on CUDA (RTX 4090): torchvision.datasets.FashionMNIST is a stub without len(), and MemoryMappedTensor requires missing torch.StorageBase. |
| AMD / ROCm | No configuration recorded | Unverified | — | Unverified |
| Ascend | No configuration recorded | Unverified | — | Unverified |

<a id="tutorials-sphinx-tuto-streamed-tensordict-py"></a>

## Streaming tensor data

[Official examples](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/streamed_tensordict.py)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | No configuration recorded | Unverified | — | Unverified |
| NVIDIA / CUDA | tutorials/sphinx_tuto/streamed_tensordict.py | Blocked | — | Blocked on CUDA (RTX 4090): jittor.compat.torch Tensor lacks is_shared() required by LazyStackedTensorDict repr. |
| AMD / ROCm | No configuration recorded | Unverified | — | Unverified |
| Ascend | No configuration recorded | Unverified | — | Unverified |

<a id="tutorials-sphinx-tuto-export-py"></a>

## Model export

[Official examples](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/export.py)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | No configuration recorded | Unverified | — | Unverified |
| NVIDIA / CUDA | tutorials/sphinx_tuto/export.py | Blocked | — | Blocked on CUDA (RTX 4090): jittor.compat.torch.distributions lacks LKJCholesky (imported by tensordict.nn.distributions), and torch.export is unsupported. |
| AMD / ROCm | No configuration recorded | Unverified | — | Unverified |
| Ascend | No configuration recorded | Unverified | — | Unverified |

<a id="tutorials-sphinx-tuto-tensordict-preallocation-py"></a>

## Tensor memory preallocation

[Official examples](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/tensordict_preallocation.py)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | No configuration recorded | Unverified | — | Unverified |
| NVIDIA / CUDA | tutorials/sphinx_tuto/tensordict_preallocation.py; NVIDIA GeForce RTX 4090 | Partially verified | [Jittor — tutorial:tutorials/sphinx tuto/tensordict preallocation.py:cuda](#execution-tutorial-tutorials-sphinx-tuto-tensordict-preallocation-py-cuda) | Other configurations and devices |
| AMD / ROCm | No configuration recorded | Unverified | — | Unverified |
| Ascend | tutorials/sphinx_tuto/tensordict_preallocation.py; Ascend 910B3 | Partially verified | [Jittor — tutorial:tutorials/sphinx tuto/tensordict preallocation.py:ascend](#execution-tutorial-tutorials-sphinx-tuto-tensordict-preallocation-py-ascend) | Other configurations and devices |

<a id="tutorials-sphinx-tuto-tensorclass-imagenet-py"></a>

## Tensorclass batched loading and preprocessing

[Official examples](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/tensorclass_imagenet.py)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | No configuration recorded | Unverified | — | Unverified |
| NVIDIA / CUDA | tutorials/sphinx_tuto/tensorclass_imagenet.py | Blocked | — | Blocked on CUDA (RTX 4090): torchvision.datasets.ImageFolder is a stub without len() (plus missing hymenoptera_data dataset and torch.StorageBase for MemoryMappedTensor). |
| AMD / ROCm | No configuration recorded | Unverified | — | Unverified |
| Ascend | No configuration recorded | Unverified | — | Unverified |

<a id="execution-results"></a>

## Execution summaries

Recorded Jittor official-test runs: 5; fully passed node/hardware combinations: 52.

[Test scope and reproducible commands](testing.en.md) · `python tools/run_host_tests.py`

Local host contracts: 254 passed, 5 skipped.

<a id="execution-test-utils-ascend-jittor"></a>

### Jittor — test utils ascend jittor

| Passed | Failed | Skipped or xfailed | Exit code |
|---|---|---|---|
| 10 | 0 | 0 | 0 |

Device: Ascend 910B3; ascend

Versions: library_version: 0.10.0; jittor_version: 2.0.2; compat_version: 2.0.2; torch_version: 2.0.2

Upstream: `c34264a58b12471dc3e2913ea586b32431872d4c`

Jittor/compat: `0a23c2410cf3571e15200466b4caf4019f90d8cf`

Comparison: The same official utility nodes run under the Jittor candidate and an independent native PyTorch oracle on the same Ascend chip; the upstream assertions are the comparison.; atol=0; rtol=0

Reference: [PyTorch — test utils ascend torch](#execution-test-utils-ascend-torch)

| Original test file | Selected nodes |
|---|---|
| [snapshot/test/test_utils.py](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/snapshot/test/test_utils.py) | 10 |

<a id="execution-test-utils-ascend-torch"></a>

### PyTorch — test utils ascend torch

| Passed | Failed | Skipped or xfailed | Exit code |
|---|---|---|---|
| 10 | 0 | 0 | 0 |

Device: Ascend 910B3; ascend

Versions: library_version: 0.10.0; jittor_version: Not recorded; compat_version: Not recorded; torch_version: 2.10.0+cpu

Upstream: `c34264a58b12471dc3e2913ea586b32431872d4c`

| Original test file | Selected nodes |
|---|---|
| [snapshot/test/test_utils.py](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/snapshot/test/test_utils.py) | 10 |

<a id="execution-tutorial-tutorials-sphinx-tuto-tensordict-keys-py-ascend"></a>

### Jittor — tutorial:tutorials/sphinx tuto/tensordict keys.py:ascend

| Passed | Failed | Skipped or xfailed | Exit code |
|---|---|---|---|
| 0 | 0 | 0 | 0 |

Device: Ascend 910B3; ascend

Versions: library_version: 0.10.0; jittor_version: 2.0.2; compat_version: 2.0.2; torch_version: 2.0.2

Upstream: `c34264a58b12471dc3e2913ea586b32431872d4c`

Jittor/compat: `0a23c2410cf3571e15200466b4caf4019f90d8cf`

<a id="execution-tutorial-tutorials-sphinx-tuto-tensordict-slicing-py-ascend"></a>

### Jittor — tutorial:tutorials/sphinx tuto/tensordict slicing.py:ascend

| Passed | Failed | Skipped or xfailed | Exit code |
|---|---|---|---|
| 0 | 0 | 0 | 0 |

Device: Ascend 910B3; ascend

Versions: library_version: 0.10.0; jittor_version: 2.0.2; compat_version: 2.0.2; torch_version: 2.0.2

Upstream: `c34264a58b12471dc3e2913ea586b32431872d4c`

Jittor/compat: `0a23c2410cf3571e15200466b4caf4019f90d8cf`

<a id="execution-tutorial-tutorials-sphinx-tuto-tensordict-preallocation-py-ascend"></a>

### Jittor — tutorial:tutorials/sphinx tuto/tensordict preallocation.py:ascend

| Passed | Failed | Skipped or xfailed | Exit code |
|---|---|---|---|
| 0 | 0 | 0 | 0 |

Device: Ascend 910B3; ascend

Versions: library_version: 0.10.0; jittor_version: 2.0.2; compat_version: 2.0.2; torch_version: 2.0.2

Upstream: `c34264a58b12471dc3e2913ea586b32431872d4c`

Jittor/compat: `0a23c2410cf3571e15200466b4caf4019f90d8cf`

<a id="execution-test-utils-cpu-jittor"></a>

### Jittor — test utils cpu jittor

| Passed | Failed | Skipped or xfailed | Exit code |
|---|---|---|---|
| 10 | 0 | 0 | 0 |

Device: x86_64 / x86_64; cpu

Versions: library_version: 0.10.0; jittor_version: 2.0.2; compat_version: 2.0.2; torch_version: 2.0.2

Upstream: `c34264a58b12471dc3e2913ea586b32431872d4c`

Jittor/compat: `0a23c2410cf3571e15200466b4caf4019f90d8cf`

Comparison: The same 10 official utility nodes run under the Jittor candidate and an independent native PyTorch oracle on the same CPU host; the upstream assertions are the comparison.; atol=0; rtol=0

Reference: [PyTorch — test utils cpu torch](#execution-test-utils-cpu-torch)

| Original test file | Selected nodes |
|---|---|
| [snapshot/test/test_utils.py](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/snapshot/test/test_utils.py) | 10 |

<a id="execution-test-utils-cpu-torch"></a>

### PyTorch — test utils cpu torch

| Passed | Failed | Skipped or xfailed | Exit code |
|---|---|---|---|
| 10 | 0 | 0 | 0 |

Device: x86_64 / x86_64; cpu

Versions: library_version: 0.10.0; jittor_version: Not recorded; compat_version: Not recorded; torch_version: 2.11.0+cu126

Upstream: `c34264a58b12471dc3e2913ea586b32431872d4c`

| Original test file | Selected nodes |
|---|---|
| [snapshot/test/test_utils.py](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/snapshot/test/test_utils.py) | 10 |

<a id="execution-test-utils-cuda-jittor"></a>

### Jittor — test utils cuda jittor

| Passed | Failed | Skipped or xfailed | Exit code |
|---|---|---|---|
| 10 | 0 | 0 | 0 |

Device: NVIDIA GeForce RTX 4090; cuda

Versions: library_version: 0.10.0; jittor_version: 2.0.2; compat_version: 2.0.2; torch_version: 2.0.2

Upstream: `c34264a58b12471dc3e2913ea586b32431872d4c`

Jittor/compat: `0a23c2410cf3571e15200466b4caf4019f90d8cf`

Comparison: The same 10 official utility nodes run under the Jittor candidate and an independent native PyTorch CUDA oracle on the same RTX 4090 GPU; the upstream assertions are the comparison.; atol=0; rtol=0

Reference: [PyTorch — test utils cuda torch](#execution-test-utils-cuda-torch)

| Original test file | Selected nodes |
|---|---|
| [snapshot/test/test_utils.py](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/snapshot/test/test_utils.py) | 10 |

<a id="execution-test-utils-cuda-torch"></a>

### PyTorch — test utils cuda torch

| Passed | Failed | Skipped or xfailed | Exit code |
|---|---|---|---|
| 10 | 0 | 0 | 0 |

Device: NVIDIA GeForce RTX 4090; cuda

Versions: library_version: 0.10.0; jittor_version: Not recorded; compat_version: Not recorded; torch_version: 2.11.0+cu126

Upstream: `c34264a58b12471dc3e2913ea586b32431872d4c`

| Original test file | Selected nodes |
|---|---|
| [snapshot/test/test_utils.py](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/snapshot/test/test_utils.py) | 10 |

<a id="execution-test-tensorclass-cuda-jittor"></a>

### Jittor — test tensorclass cuda jittor

| Passed | Failed | Skipped or xfailed | Exit code |
|---|---|---|---|
| 16 | 0 | 0 | 0 |

Device: NVIDIA GeForce RTX 4090; cuda

Versions: library_version: 0.10.0; jittor_version: 2.0.2; compat_version: 2.0.2; torch_version: 2.0.2

Upstream: `c34264a58b12471dc3e2913ea586b32431872d4c`

Jittor/compat: `0a23c2410cf3571e15200466b4caf4019f90d8cf`

Comparison: 16 official tensorclass nodes (including explicit cuda:0 placement in test_device[device1]) run under the Jittor candidate and an independent native PyTorch CUDA oracle on the same RTX 4090 GPU; the upstream assertions are the comparison.; atol=0; rtol=0

Reference: [PyTorch — test tensorclass cuda torch](#execution-test-tensorclass-cuda-torch)

| Original test file | Selected nodes |
|---|---|
| [snapshot/test/test_tensorclass.py](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/snapshot/test/test_tensorclass.py) | 16 |

<a id="execution-test-tensorclass-cuda-torch"></a>

### PyTorch — test tensorclass cuda torch

| Passed | Failed | Skipped or xfailed | Exit code |
|---|---|---|---|
| 16 | 0 | 0 | 0 |

Device: NVIDIA GeForce RTX 4090; cuda

Versions: library_version: 0.10.0; jittor_version: Not recorded; compat_version: Not recorded; torch_version: 2.11.0+cu126

Upstream: `c34264a58b12471dc3e2913ea586b32431872d4c`

| Original test file | Selected nodes |
|---|---|
| [snapshot/test/test_tensorclass.py](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/snapshot/test/test_tensorclass.py) | 16 |

<a id="execution-test-functorch-cuda-jittor"></a>

### Jittor — test functorch cuda jittor

| Passed | Failed | Skipped or xfailed | Exit code |
|---|---|---|---|
| 6 | 0 | 0 | 0 |

Device: NVIDIA GeForce RTX 4090; cuda

Versions: library_version: 0.10.0; jittor_version: 2.0.2; compat_version: 2.0.2; torch_version: 2.0.2

Upstream: `c34264a58b12471dc3e2913ea586b32431872d4c`

Jittor/compat: `0a23c2410cf3571e15200466b4caf4019f90d8cf`

Comparison: 6 official TestPyTree nodes (including explicit cuda:0 transfer in test_device_map[dest1]) run under the Jittor candidate and an independent native PyTorch CUDA oracle on the same RTX 4090 GPU; the upstream assertions are the comparison.; atol=0; rtol=0

Reference: [PyTorch — test functorch cuda torch](#execution-test-functorch-cuda-torch)

| Original test file | Selected nodes |
|---|---|
| [snapshot/test/test_functorch.py](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/snapshot/test/test_functorch.py) | 6 |

<a id="execution-test-functorch-cuda-torch"></a>

### PyTorch — test functorch cuda torch

| Passed | Failed | Skipped or xfailed | Exit code |
|---|---|---|---|
| 6 | 0 | 0 | 0 |

Device: NVIDIA GeForce RTX 4090; cuda

Versions: library_version: 0.10.0; jittor_version: Not recorded; compat_version: Not recorded; torch_version: 2.11.0+cu126

Upstream: `c34264a58b12471dc3e2913ea586b32431872d4c`

| Original test file | Selected nodes |
|---|---|
| [snapshot/test/test_functorch.py](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/snapshot/test/test_functorch.py) | 6 |

<a id="execution-tutorial-tutorials-sphinx-tuto-tensordict-keys-py-cuda"></a>

### Jittor — tutorial:tutorials/sphinx tuto/tensordict keys.py:cuda

| Passed | Failed | Skipped or xfailed | Exit code |
|---|---|---|---|
| 0 | 0 | 0 | 0 |

Device: NVIDIA GeForce RTX 4090; cuda

Versions: library_version: 0.10.0; jittor_version: 2.0.2; compat_version: 2.0.2; torch_version: 2.0.2

Upstream: `c34264a58b12471dc3e2913ea586b32431872d4c`

Jittor/compat: `0a23c2410cf3571e15200466b4caf4019f90d8cf`

<a id="execution-tutorial-tutorials-sphinx-tuto-tensordict-slicing-py-cuda"></a>

### Jittor — tutorial:tutorials/sphinx tuto/tensordict slicing.py:cuda

| Passed | Failed | Skipped or xfailed | Exit code |
|---|---|---|---|
| 0 | 0 | 0 | 0 |

Device: NVIDIA GeForce RTX 4090; cuda

Versions: library_version: 0.10.0; jittor_version: 2.0.2; compat_version: 2.0.2; torch_version: 2.0.2

Upstream: `c34264a58b12471dc3e2913ea586b32431872d4c`

Jittor/compat: `0a23c2410cf3571e15200466b4caf4019f90d8cf`

<a id="execution-tutorial-tutorials-sphinx-tuto-tensordict-preallocation-py-cuda"></a>

### Jittor — tutorial:tutorials/sphinx tuto/tensordict preallocation.py:cuda

| Passed | Failed | Skipped or xfailed | Exit code |
|---|---|---|---|
| 0 | 0 | 0 | 0 |

Device: NVIDIA GeForce RTX 4090; cuda

Versions: library_version: 0.10.0; jittor_version: 2.0.2; compat_version: 2.0.2; torch_version: 2.0.2

Upstream: `c34264a58b12471dc3e2913ea586b32431872d4c`

Jittor/compat: `0a23c2410cf3571e15200466b4caf4019f90d8cf`
