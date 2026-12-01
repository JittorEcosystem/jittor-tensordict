# 验证记录

[中文](validation.md) · [English](validation.en.md)

单测优先；其余按常用核心任务、扩展、规模化及专项场景排序。

按任务查看选定配置、执行结果及未覆盖范围。

验收规则见[测试说明](testing.md#acceptance-criteria)，更新方式见[维护约定](../support/README.md#validation-template)。

<a id="unit-tests"></a>

## 单测

| 设备 | 选定范围 | 结果 | 证据 | 未覆盖范围 |
|---|---|---|---|---|
| CPU | snapshot/test/test_utils.py::test_make_cache_key, snapshot/test/test_utils.py::test_unravel_key, snapshot/test/test_utils.py::test_unravel_key_list[list], snapshot/test/test_utils.py::test_unravel_key_list[tuple], snapshot/test/test_utils.py::test_unravel_key_to_tuple, snapshot/test/test_utils.py::test_isin_2dim[0], snapshot/test/test_utils.py::test_isin_2dim[1], snapshot/test/test_utils.py::test_remove_duplicates_1dim[device0-0-tensor1], snapshot/test/test_utils.py::test_remove_duplicates_1dim[device0-0-tensor3], snapshot/test/test_utils.py::test_remove_duplicates_2dims[device0-0]; x86_64 / x86_64 | 部分验证 | [Jittor — test utils cpu jittor](#execution-test-utils-cpu-jittor) | Selected 10 official utility nodes pass on CPU, NVIDIA RTX 4090 CUDA, and Ascend 910B3; remaining nodes are not scored (CUDA device1 remove_duplicates fails in Jittor 0a23c241 ops/sorting.py torch.unique CPU/CUDA scatter). |
| NVIDIA / CUDA | snapshot/test/test_functorch.py::TestPyTree::test_pytree_map, snapshot/test/test_functorch.py::TestPyTree::test_pytree_map_batch, snapshot/test/test_functorch.py::TestPyTree::test_pytree_vs_apply, snapshot/test/test_functorch.py::TestPyTree::test_device_map[dest0], snapshot/test/test_functorch.py::TestPyTree::test_device_map[dest1], snapshot/test/test_functorch.py::TestPyTree::test_shape_map; NVIDIA GeForce RTX 4090 | 部分验证 | [Jittor — test functorch cuda jittor](#execution-test-functorch-cuda-jittor) | RTX 4090 CUDA selection covers 6 official TestPyTree nodes (including explicit cuda:0 test_device_map[dest1]); vmap/functorch transform nodes are not scored. |
| NVIDIA / CUDA | test/test_memmap.py | 阻塞 | — | Blocked on CUDA (RTX 4090) at collection: jittor.compat.torch lacks StorageBase (used by MemoryMappedTensor). |
| NVIDIA / CUDA | test/test_nn.py | 阻塞 | — | Blocked on CUDA (RTX 4090) at collection: jittor.compat.torch.distributions lacks Binomial. |
| NVIDIA / CUDA | snapshot/test/test_tensorclass.py::TestTensorClass::test_device[device0], snapshot/test/test_tensorclass.py::TestTensorClass::test_device[device1], snapshot/test/test_tensorclass.py::TestTensorClass::test_indexing[True], snapshot/test/test_tensorclass.py::TestTensorClass::test_indexing[False], snapshot/test/test_tensorclass.py::TestTensorClass::test_reshape, snapshot/test/test_tensorclass.py::TestTensorClass::test_permute, snapshot/test/test_tensorclass.py::TestTensorClass::test_squeeze, snapshot/test/test_tensorclass.py::TestTensorClass::test_unsqueeze, snapshot/test/test_tensorclass.py::TestTensorClass::test_view, snapshot/test/test_tensorclass.py::TestTensorClass::test_unbind, snapshot/test/test_tensorclass.py::TestTensorClass::test_select, snapshot/test/test_tensorclass.py::TestTensorClass::test_consolidate[False], snapshot/test/test_tensorclass.py::TestTensorClass::test_to_tensordict, snapshot/test/test_tensorclass.py::TestTensorClass::test_to_lazystack, snapshot/test/test_tensorclass.py::TestTensorClass::test_pre_allocate, snapshot/test/test_tensorclass.py::TestTensorClass::test_nested; NVIDIA GeForce RTX 4090 | 部分验证 | [Jittor — test tensorclass cuda jittor](#execution-test-tensorclass-cuda-jittor) | RTX 4090 CUDA selection covers 16 official tensorclass nodes (including explicit cuda:0 test_device[device1]); the remaining test_tensorclass.py nodes are not scored. |
| NVIDIA / CUDA | test/test_tensordict.py | 阻塞 | — | Blocked on CUDA (RTX 4090) at collection: jittor.compat.torch lacks Tensor.bernoulli_. |
| NVIDIA / CUDA | snapshot/test/test_utils.py::test_make_cache_key, snapshot/test/test_utils.py::test_unravel_key, snapshot/test/test_utils.py::test_unravel_key_list[list], snapshot/test/test_utils.py::test_unravel_key_list[tuple], snapshot/test/test_utils.py::test_unravel_key_to_tuple, snapshot/test/test_utils.py::test_isin_2dim[0], snapshot/test/test_utils.py::test_isin_2dim[1], snapshot/test/test_utils.py::test_remove_duplicates_1dim[device0-0-tensor1], snapshot/test/test_utils.py::test_remove_duplicates_1dim[device0-0-tensor3], snapshot/test/test_utils.py::test_remove_duplicates_2dims[device0-0]; NVIDIA GeForce RTX 4090 | 部分验证 | [Jittor — test utils cuda jittor](#execution-test-utils-cuda-jittor) | Selected 10 official utility nodes pass on CPU, NVIDIA RTX 4090 CUDA, and Ascend 910B3; remaining nodes are not scored (CUDA device1 remove_duplicates fails in Jittor 0a23c241 ops/sorting.py torch.unique CPU/CUDA scatter). |
| AMD / ROCm | 尚未登记配置 | 未验证 | — | 未验证 |
| Ascend | snapshot/test/test_utils.py::test_make_cache_key, snapshot/test/test_utils.py::test_unravel_key, snapshot/test/test_utils.py::test_unravel_key_list[list], snapshot/test/test_utils.py::test_unravel_key_list[tuple], snapshot/test/test_utils.py::test_unravel_key_to_tuple, snapshot/test/test_utils.py::test_isin_2dim[0], snapshot/test/test_utils.py::test_isin_2dim[1], snapshot/test/test_utils.py::test_remove_duplicates_1dim[device0-0-tensor1], snapshot/test/test_utils.py::test_remove_duplicates_1dim[device0-0-tensor3], snapshot/test/test_utils.py::test_remove_duplicates_2dims[device0-0]; Ascend 910B3 | 部分验证 | [Jittor — test utils ascend jittor](#execution-test-utils-ascend-jittor) | Selected 10 official utility nodes pass on CPU, NVIDIA RTX 4090 CUDA, and Ascend 910B3; remaining nodes are not scored (CUDA device1 remove_duplicates fails in Jittor 0a23c241 ops/sorting.py torch.unique CPU/CUDA scatter). |

<a id="tutorials-sphinx-tuto-tensordict-keys-py"></a>

## 张量字段与嵌套键

[官方示例](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/tensordict_keys.py)

| 设备 | 选定范围 | 结果 | 证据 | 未覆盖范围 |
|---|---|---|---|---|
| CPU | 尚未登记配置 | 未验证 | — | 未验证 |
| NVIDIA / CUDA | tutorials/sphinx_tuto/tensordict_keys.py; NVIDIA GeForce RTX 4090 | 部分验证 | [Jittor — tutorial:tutorials/sphinx tuto/tensordict keys.py:cuda](#execution-tutorial-tutorials-sphinx-tuto-tensordict-keys-py-cuda) | 其他配置与设备 |
| AMD / ROCm | 尚未登记配置 | 未验证 | — | 未验证 |
| Ascend | tutorials/sphinx_tuto/tensordict_keys.py; Ascend 910B3 | 部分验证 | [Jittor — tutorial:tutorials/sphinx tuto/tensordict keys.py:ascend](#execution-tutorial-tutorials-sphinx-tuto-tensordict-keys-py-ascend) | 其他配置与设备 |

<a id="tutorials-sphinx-tuto-tensordict-shapes-py"></a>

## 张量形状与批次操作

[官方示例](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/tensordict_shapes.py)

| 设备 | 选定范围 | 结果 | 证据 | 未覆盖范围 |
|---|---|---|---|---|
| CPU | 尚未登记配置 | 未验证 | — | 未验证 |
| NVIDIA / CUDA | tutorials/sphinx_tuto/tensordict_shapes.py | 阻塞 | — | Blocked on CUDA (RTX 4090): jittor.compat.torch Tensor lacks is_shared() required by LazyStackedTensorDict repr. |
| AMD / ROCm | 尚未登记配置 | 未验证 | — | 未验证 |
| Ascend | 尚未登记配置 | 未验证 | — | 未验证 |

<a id="tutorials-sphinx-tuto-tensordict-slicing-py"></a>

## 张量切片与索引

[官方示例](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/tensordict_slicing.py)

| 设备 | 选定范围 | 结果 | 证据 | 未覆盖范围 |
|---|---|---|---|---|
| CPU | 尚未登记配置 | 未验证 | — | 未验证 |
| NVIDIA / CUDA | tutorials/sphinx_tuto/tensordict_slicing.py; NVIDIA GeForce RTX 4090 | 部分验证 | [Jittor — tutorial:tutorials/sphinx tuto/tensordict slicing.py:cuda](#execution-tutorial-tutorials-sphinx-tuto-tensordict-slicing-py-cuda) | 其他配置与设备 |
| AMD / ROCm | 尚未登记配置 | 未验证 | — | 未验证 |
| Ascend | tutorials/sphinx_tuto/tensordict_slicing.py; Ascend 910B3 | 部分验证 | [Jittor — tutorial:tutorials/sphinx tuto/tensordict slicing.py:ascend](#execution-tutorial-tutorials-sphinx-tuto-tensordict-slicing-py-ascend) | 其他配置与设备 |

<a id="tutorials-sphinx-tuto-tensordict-memory-py"></a>

## 张量设备、共享内存与内存映射

[官方示例](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/tensordict_memory.py)

| 设备 | 选定范围 | 结果 | 证据 | 未覆盖范围 |
|---|---|---|---|---|
| CPU | 尚未登记配置 | 未验证 | — | 未验证 |
| NVIDIA / CUDA | tutorials/sphinx_tuto/tensordict_memory.py | 阻塞 | — | Blocked on CUDA (RTX 4090): jittor.compat.torch lacks StorageBase required by MemoryMappedTensor. |
| AMD / ROCm | 尚未登记配置 | 未验证 | — | 未验证 |
| Ascend | 尚未登记配置 | 未验证 | — | 未验证 |

<a id="tutorials-sphinx-tuto-tensordict-module-py"></a>

## 具名输入输出网络模块

[官方示例](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/tensordict_module.py)

| 设备 | 选定范围 | 结果 | 证据 | 未覆盖范围 |
|---|---|---|---|---|
| CPU | 尚未登记配置 | 未验证 | — | 未验证 |
| NVIDIA / CUDA | tutorials/sphinx_tuto/tensordict_module.py | 阻塞 | — | Blocked on CUDA (RTX 4090): TensorDictModule/TensorDictSequential sections execute, then blocked by missing torch.utils.benchmark (and torch.distributions.LKJCholesky). |
| AMD / ROCm | 尚未登记配置 | 未验证 | — | 未验证 |
| Ascend | 尚未登记配置 | 未验证 | — | 未验证 |

<a id="tutorials-sphinx-tuto-data-fashion-py"></a>

## TensorDict 数据集与训练管线

[官方示例](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/data_fashion.py)

| 设备 | 选定范围 | 结果 | 证据 | 未覆盖范围 |
|---|---|---|---|---|
| CPU | 尚未登记配置 | 未验证 | — | 未验证 |
| NVIDIA / CUDA | tutorials/sphinx_tuto/data_fashion.py | 阻塞 | — | Blocked on CUDA (RTX 4090): torchvision.datasets.FashionMNIST is a stub without len(), and MemoryMappedTensor requires missing torch.StorageBase. |
| AMD / ROCm | 尚未登记配置 | 未验证 | — | 未验证 |
| Ascend | 尚未登记配置 | 未验证 | — | 未验证 |

<a id="tutorials-sphinx-tuto-tensorclass-fashion-py"></a>

## Tensorclass 数据集与训练管线

[官方示例](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/tensorclass_fashion.py)

| 设备 | 选定范围 | 结果 | 证据 | 未覆盖范围 |
|---|---|---|---|---|
| CPU | 尚未登记配置 | 未验证 | — | 未验证 |
| NVIDIA / CUDA | tutorials/sphinx_tuto/tensorclass_fashion.py | 阻塞 | — | Blocked on CUDA (RTX 4090): torchvision.datasets.FashionMNIST is a stub without len(), and MemoryMappedTensor requires missing torch.StorageBase. |
| AMD / ROCm | 尚未登记配置 | 未验证 | — | 未验证 |
| Ascend | 尚未登记配置 | 未验证 | — | 未验证 |

<a id="tutorials-sphinx-tuto-streamed-tensordict-py"></a>

## 流式张量数据

[官方示例](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/streamed_tensordict.py)

| 设备 | 选定范围 | 结果 | 证据 | 未覆盖范围 |
|---|---|---|---|---|
| CPU | 尚未登记配置 | 未验证 | — | 未验证 |
| NVIDIA / CUDA | tutorials/sphinx_tuto/streamed_tensordict.py | 阻塞 | — | Blocked on CUDA (RTX 4090): jittor.compat.torch Tensor lacks is_shared() required by LazyStackedTensorDict repr. |
| AMD / ROCm | 尚未登记配置 | 未验证 | — | 未验证 |
| Ascend | 尚未登记配置 | 未验证 | — | 未验证 |

<a id="tutorials-sphinx-tuto-export-py"></a>

## 模型导出

[官方示例](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/export.py)

| 设备 | 选定范围 | 结果 | 证据 | 未覆盖范围 |
|---|---|---|---|---|
| CPU | 尚未登记配置 | 未验证 | — | 未验证 |
| NVIDIA / CUDA | tutorials/sphinx_tuto/export.py | 阻塞 | — | Blocked on CUDA (RTX 4090): jittor.compat.torch.distributions lacks LKJCholesky (imported by tensordict.nn.distributions), and torch.export is unsupported. |
| AMD / ROCm | 尚未登记配置 | 未验证 | — | 未验证 |
| Ascend | 尚未登记配置 | 未验证 | — | 未验证 |

<a id="tutorials-sphinx-tuto-tensordict-preallocation-py"></a>

## 张量内存预分配

[官方示例](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/tensordict_preallocation.py)

| 设备 | 选定范围 | 结果 | 证据 | 未覆盖范围 |
|---|---|---|---|---|
| CPU | 尚未登记配置 | 未验证 | — | 未验证 |
| NVIDIA / CUDA | tutorials/sphinx_tuto/tensordict_preallocation.py; NVIDIA GeForce RTX 4090 | 部分验证 | [Jittor — tutorial:tutorials/sphinx tuto/tensordict preallocation.py:cuda](#execution-tutorial-tutorials-sphinx-tuto-tensordict-preallocation-py-cuda) | 其他配置与设备 |
| AMD / ROCm | 尚未登记配置 | 未验证 | — | 未验证 |
| Ascend | tutorials/sphinx_tuto/tensordict_preallocation.py; Ascend 910B3 | 部分验证 | [Jittor — tutorial:tutorials/sphinx tuto/tensordict preallocation.py:ascend](#execution-tutorial-tutorials-sphinx-tuto-tensordict-preallocation-py-ascend) | 其他配置与设备 |

<a id="tutorials-sphinx-tuto-tensorclass-imagenet-py"></a>

## Tensorclass 批量加载与预处理加速

[官方示例](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/tensorclass_imagenet.py)

| 设备 | 选定范围 | 结果 | 证据 | 未覆盖范围 |
|---|---|---|---|---|
| CPU | 尚未登记配置 | 未验证 | — | 未验证 |
| NVIDIA / CUDA | tutorials/sphinx_tuto/tensorclass_imagenet.py | 阻塞 | — | Blocked on CUDA (RTX 4090): torchvision.datasets.ImageFolder is a stub without len() (plus missing hymenoptera_data dataset and torch.StorageBase for MemoryMappedTensor). |
| AMD / ROCm | 尚未登记配置 | 未验证 | — | 未验证 |
| Ascend | 尚未登记配置 | 未验证 | — | 未验证 |

<a id="execution-results"></a>

## 执行摘要

已记录 Jittor 官方测试运行：5 份；完整通过的节点/硬件组合：52 个。

[测试范围与复现命令](testing.md) · `python tools/run_host_tests.py`

本仓主机契约测试：254 通过、5 跳过。

<a id="execution-test-utils-ascend-jittor"></a>

### Jittor — test utils ascend jittor

| 通过 | 失败 | 跳过或预期失败 | 退出码 |
|---|---|---|---|
| 10 | 0 | 0 | 0 |

设备：Ascend 910B3; ascend

版本：library_version: 0.10.0; jittor_version: 2.0.2; compat_version: 2.0.2; torch_version: 2.0.2

上游: `c34264a58b12471dc3e2913ea586b32431872d4c`

Jittor/compat: `0a23c2410cf3571e15200466b4caf4019f90d8cf`

对照：The same official utility nodes run under the Jittor candidate and an independent native PyTorch oracle on the same Ascend chip; the upstream assertions are the comparison.; atol=0; rtol=0

参考：[PyTorch — test utils ascend torch](#execution-test-utils-ascend-torch)

| 官方测试文件 | 选定节点数 |
|---|---|
| [snapshot/test/test_utils.py](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/snapshot/test/test_utils.py) | 10 |

<a id="execution-test-utils-ascend-torch"></a>

### PyTorch — test utils ascend torch

| 通过 | 失败 | 跳过或预期失败 | 退出码 |
|---|---|---|---|
| 10 | 0 | 0 | 0 |

设备：Ascend 910B3; ascend

版本：library_version: 0.10.0; jittor_version: 未记录; compat_version: 未记录; torch_version: 2.10.0+cpu

上游: `c34264a58b12471dc3e2913ea586b32431872d4c`

| 官方测试文件 | 选定节点数 |
|---|---|
| [snapshot/test/test_utils.py](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/snapshot/test/test_utils.py) | 10 |

<a id="execution-tutorial-tutorials-sphinx-tuto-tensordict-keys-py-ascend"></a>

### Jittor — tutorial:tutorials/sphinx tuto/tensordict keys.py:ascend

| 通过 | 失败 | 跳过或预期失败 | 退出码 |
|---|---|---|---|
| 0 | 0 | 0 | 0 |

设备：Ascend 910B3; ascend

版本：library_version: 0.10.0; jittor_version: 2.0.2; compat_version: 2.0.2; torch_version: 2.0.2

上游: `c34264a58b12471dc3e2913ea586b32431872d4c`

Jittor/compat: `0a23c2410cf3571e15200466b4caf4019f90d8cf`

<a id="execution-tutorial-tutorials-sphinx-tuto-tensordict-slicing-py-ascend"></a>

### Jittor — tutorial:tutorials/sphinx tuto/tensordict slicing.py:ascend

| 通过 | 失败 | 跳过或预期失败 | 退出码 |
|---|---|---|---|
| 0 | 0 | 0 | 0 |

设备：Ascend 910B3; ascend

版本：library_version: 0.10.0; jittor_version: 2.0.2; compat_version: 2.0.2; torch_version: 2.0.2

上游: `c34264a58b12471dc3e2913ea586b32431872d4c`

Jittor/compat: `0a23c2410cf3571e15200466b4caf4019f90d8cf`

<a id="execution-tutorial-tutorials-sphinx-tuto-tensordict-preallocation-py-ascend"></a>

### Jittor — tutorial:tutorials/sphinx tuto/tensordict preallocation.py:ascend

| 通过 | 失败 | 跳过或预期失败 | 退出码 |
|---|---|---|---|
| 0 | 0 | 0 | 0 |

设备：Ascend 910B3; ascend

版本：library_version: 0.10.0; jittor_version: 2.0.2; compat_version: 2.0.2; torch_version: 2.0.2

上游: `c34264a58b12471dc3e2913ea586b32431872d4c`

Jittor/compat: `0a23c2410cf3571e15200466b4caf4019f90d8cf`

<a id="execution-test-utils-cpu-jittor"></a>

### Jittor — test utils cpu jittor

| 通过 | 失败 | 跳过或预期失败 | 退出码 |
|---|---|---|---|
| 10 | 0 | 0 | 0 |

设备：x86_64 / x86_64; cpu

版本：library_version: 0.10.0; jittor_version: 2.0.2; compat_version: 2.0.2; torch_version: 2.0.2

上游: `c34264a58b12471dc3e2913ea586b32431872d4c`

Jittor/compat: `0a23c2410cf3571e15200466b4caf4019f90d8cf`

对照：The same 10 official utility nodes run under the Jittor candidate and an independent native PyTorch oracle on the same CPU host; the upstream assertions are the comparison.; atol=0; rtol=0

参考：[PyTorch — test utils cpu torch](#execution-test-utils-cpu-torch)

| 官方测试文件 | 选定节点数 |
|---|---|
| [snapshot/test/test_utils.py](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/snapshot/test/test_utils.py) | 10 |

<a id="execution-test-utils-cpu-torch"></a>

### PyTorch — test utils cpu torch

| 通过 | 失败 | 跳过或预期失败 | 退出码 |
|---|---|---|---|
| 10 | 0 | 0 | 0 |

设备：x86_64 / x86_64; cpu

版本：library_version: 0.10.0; jittor_version: 未记录; compat_version: 未记录; torch_version: 2.11.0+cu126

上游: `c34264a58b12471dc3e2913ea586b32431872d4c`

| 官方测试文件 | 选定节点数 |
|---|---|
| [snapshot/test/test_utils.py](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/snapshot/test/test_utils.py) | 10 |

<a id="execution-test-utils-cuda-jittor"></a>

### Jittor — test utils cuda jittor

| 通过 | 失败 | 跳过或预期失败 | 退出码 |
|---|---|---|---|
| 10 | 0 | 0 | 0 |

设备：NVIDIA GeForce RTX 4090; cuda

版本：library_version: 0.10.0; jittor_version: 2.0.2; compat_version: 2.0.2; torch_version: 2.0.2

上游: `c34264a58b12471dc3e2913ea586b32431872d4c`

Jittor/compat: `0a23c2410cf3571e15200466b4caf4019f90d8cf`

对照：The same 10 official utility nodes run under the Jittor candidate and an independent native PyTorch CUDA oracle on the same RTX 4090 GPU; the upstream assertions are the comparison.; atol=0; rtol=0

参考：[PyTorch — test utils cuda torch](#execution-test-utils-cuda-torch)

| 官方测试文件 | 选定节点数 |
|---|---|
| [snapshot/test/test_utils.py](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/snapshot/test/test_utils.py) | 10 |

<a id="execution-test-utils-cuda-torch"></a>

### PyTorch — test utils cuda torch

| 通过 | 失败 | 跳过或预期失败 | 退出码 |
|---|---|---|---|
| 10 | 0 | 0 | 0 |

设备：NVIDIA GeForce RTX 4090; cuda

版本：library_version: 0.10.0; jittor_version: 未记录; compat_version: 未记录; torch_version: 2.11.0+cu126

上游: `c34264a58b12471dc3e2913ea586b32431872d4c`

| 官方测试文件 | 选定节点数 |
|---|---|
| [snapshot/test/test_utils.py](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/snapshot/test/test_utils.py) | 10 |

<a id="execution-test-tensorclass-cuda-jittor"></a>

### Jittor — test tensorclass cuda jittor

| 通过 | 失败 | 跳过或预期失败 | 退出码 |
|---|---|---|---|
| 16 | 0 | 0 | 0 |

设备：NVIDIA GeForce RTX 4090; cuda

版本：library_version: 0.10.0; jittor_version: 2.0.2; compat_version: 2.0.2; torch_version: 2.0.2

上游: `c34264a58b12471dc3e2913ea586b32431872d4c`

Jittor/compat: `0a23c2410cf3571e15200466b4caf4019f90d8cf`

对照：16 official tensorclass nodes (including explicit cuda:0 placement in test_device[device1]) run under the Jittor candidate and an independent native PyTorch CUDA oracle on the same RTX 4090 GPU; the upstream assertions are the comparison.; atol=0; rtol=0

参考：[PyTorch — test tensorclass cuda torch](#execution-test-tensorclass-cuda-torch)

| 官方测试文件 | 选定节点数 |
|---|---|
| [snapshot/test/test_tensorclass.py](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/snapshot/test/test_tensorclass.py) | 16 |

<a id="execution-test-tensorclass-cuda-torch"></a>

### PyTorch — test tensorclass cuda torch

| 通过 | 失败 | 跳过或预期失败 | 退出码 |
|---|---|---|---|
| 16 | 0 | 0 | 0 |

设备：NVIDIA GeForce RTX 4090; cuda

版本：library_version: 0.10.0; jittor_version: 未记录; compat_version: 未记录; torch_version: 2.11.0+cu126

上游: `c34264a58b12471dc3e2913ea586b32431872d4c`

| 官方测试文件 | 选定节点数 |
|---|---|
| [snapshot/test/test_tensorclass.py](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/snapshot/test/test_tensorclass.py) | 16 |

<a id="execution-test-functorch-cuda-jittor"></a>

### Jittor — test functorch cuda jittor

| 通过 | 失败 | 跳过或预期失败 | 退出码 |
|---|---|---|---|
| 6 | 0 | 0 | 0 |

设备：NVIDIA GeForce RTX 4090; cuda

版本：library_version: 0.10.0; jittor_version: 2.0.2; compat_version: 2.0.2; torch_version: 2.0.2

上游: `c34264a58b12471dc3e2913ea586b32431872d4c`

Jittor/compat: `0a23c2410cf3571e15200466b4caf4019f90d8cf`

对照：6 official TestPyTree nodes (including explicit cuda:0 transfer in test_device_map[dest1]) run under the Jittor candidate and an independent native PyTorch CUDA oracle on the same RTX 4090 GPU; the upstream assertions are the comparison.; atol=0; rtol=0

参考：[PyTorch — test functorch cuda torch](#execution-test-functorch-cuda-torch)

| 官方测试文件 | 选定节点数 |
|---|---|
| [snapshot/test/test_functorch.py](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/snapshot/test/test_functorch.py) | 6 |

<a id="execution-test-functorch-cuda-torch"></a>

### PyTorch — test functorch cuda torch

| 通过 | 失败 | 跳过或预期失败 | 退出码 |
|---|---|---|---|
| 6 | 0 | 0 | 0 |

设备：NVIDIA GeForce RTX 4090; cuda

版本：library_version: 0.10.0; jittor_version: 未记录; compat_version: 未记录; torch_version: 2.11.0+cu126

上游: `c34264a58b12471dc3e2913ea586b32431872d4c`

| 官方测试文件 | 选定节点数 |
|---|---|
| [snapshot/test/test_functorch.py](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/snapshot/test/test_functorch.py) | 6 |

<a id="execution-tutorial-tutorials-sphinx-tuto-tensordict-keys-py-cuda"></a>

### Jittor — tutorial:tutorials/sphinx tuto/tensordict keys.py:cuda

| 通过 | 失败 | 跳过或预期失败 | 退出码 |
|---|---|---|---|
| 0 | 0 | 0 | 0 |

设备：NVIDIA GeForce RTX 4090; cuda

版本：library_version: 0.10.0; jittor_version: 2.0.2; compat_version: 2.0.2; torch_version: 2.0.2

上游: `c34264a58b12471dc3e2913ea586b32431872d4c`

Jittor/compat: `0a23c2410cf3571e15200466b4caf4019f90d8cf`

<a id="execution-tutorial-tutorials-sphinx-tuto-tensordict-slicing-py-cuda"></a>

### Jittor — tutorial:tutorials/sphinx tuto/tensordict slicing.py:cuda

| 通过 | 失败 | 跳过或预期失败 | 退出码 |
|---|---|---|---|
| 0 | 0 | 0 | 0 |

设备：NVIDIA GeForce RTX 4090; cuda

版本：library_version: 0.10.0; jittor_version: 2.0.2; compat_version: 2.0.2; torch_version: 2.0.2

上游: `c34264a58b12471dc3e2913ea586b32431872d4c`

Jittor/compat: `0a23c2410cf3571e15200466b4caf4019f90d8cf`

<a id="execution-tutorial-tutorials-sphinx-tuto-tensordict-preallocation-py-cuda"></a>

### Jittor — tutorial:tutorials/sphinx tuto/tensordict preallocation.py:cuda

| 通过 | 失败 | 跳过或预期失败 | 退出码 |
|---|---|---|---|
| 0 | 0 | 0 | 0 |

设备：NVIDIA GeForce RTX 4090; cuda

版本：library_version: 0.10.0; jittor_version: 2.0.2; compat_version: 2.0.2; torch_version: 2.0.2

上游: `c34264a58b12471dc3e2913ea586b32431872d4c`

Jittor/compat: `0a23c2410cf3571e15200466b4caf4019f90d8cf`
