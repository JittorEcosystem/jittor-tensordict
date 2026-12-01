# 验证记录

[中文](validation.md) · [English](validation.en.md)

单测优先；其余按常用核心任务、扩展、规模化及专项场景排序。

按任务查看选定配置、执行结果及未覆盖范围。

验收规则见[测试说明](testing.md#acceptance-criteria)，更新方式见[维护约定](../support/README.md#validation-template)。

<a id="unit-tests"></a>

## 单测

| 设备 | 选定范围 | 结果 | 证据 | 未覆盖范围 |
|---|---|---|---|---|
| CPU | snapshot/test/test_tensordict.py::TestGeneric::test_depth, snapshot/test/test_tensordict.py::TestGeneric::test_cat_td[device0], snapshot/test/test_tensordict.py::TestGeneric::test_cat_from_tensordict, snapshot/test/test_tensordict.py::TestGeneric::test_clone_empty[True], snapshot/test/test_tensordict.py::TestGeneric::test_clone_empty[False], snapshot/test/test_tensordict.py::TestGeneric::test_construct_from_kwargs, snapshot/test/test_tensordict.py::TestGeneric::test_dtype, snapshot/test/test_tensordict.py::TestGeneric::test_empty, snapshot/test/test_tensordict.py::TestGeneric::test_exclude_nested[True], snapshot/test/test_tensordict.py::TestGeneric::test_exclude_nested[False], snapshot/test/test_tensordict.py::TestGeneric::test_expand[device0], snapshot/test/test_tensordict.py::TestGeneric::test_expand_as, snapshot/test/test_tensordict.py::TestGeneric::test_expand_with_singleton[device0], snapshot/test/test_tensordict.py::TestGeneric::test_flatten_empty[in_out0], snapshot/test/test_tensordict.py::TestGeneric::test_flatten_empty[in_out1], snapshot/test/test_tensordict.py::TestGeneric::test_flatten_empty[in_out2], snapshot/test/test_tensordict.py::TestGeneric::test_flatten_empty[in_out3], snapshot/test/test_tensordict.py::TestGeneric::test_flatten_empty[in_out4], snapshot/test/test_tensordict.py::TestGeneric::test_flatten_00, snapshot/test/test_tensordict.py::TestGeneric::test_fromkeys, snapshot/test/test_tensordict.py::TestGeneric::test_from_any, snapshot/test/test_tensordict.py::TestGeneric::test_from_any_list, snapshot/test/test_tensordict.py::TestGeneric::test_from_any_userdict, snapshot/test/test_tensordict.py::TestGeneric::test_from_dataclass, snapshot/test/test_tensordict.py::TestGeneric::test_from_dict_instance, snapshot/test/test_tensordict.py::TestGeneric::test_getitem_nested, snapshot/test/test_tensordict.py::TestGeneric::test_inferred_view_size, snapshot/test/test_tensordict.py::TestGeneric::test_is_empty, snapshot/test/test_tensordict.py::TestGeneric::test_is_in, snapshot/test/test_tensordict.py::TestGeneric::test_keys_view, snapshot/test/test_tensordict.py::TestGeneric::test_mask_td[device0], snapshot/test/test_tensordict.py::TestTensorDictsRequiresGrad::test_expand[device0-td], snapshot/test/test_tensordict.py::TestTensorDictsRequiresGrad::test_expand[device0-stacked_td], snapshot/test/test_tensordict.py::TestTensorDictsRequiresGrad::test_expand[device0-sub_td], snapshot/test/test_tensordict.py::TestTensorDictsRequiresGrad::test_expand[device0-idx_td], snapshot/test/test_tensordict.py::TestTensorDictsRequiresGrad::test_expand[device0-unsqueezed_td], snapshot/test/test_tensordict.py::TestTensorDictsRequiresGrad::test_expand[device0-td_reset_bs], snapshot/test/test_tensordict.py::TestTensorDictsRequiresGrad::test_squeeze[device0-td], snapshot/test/test_tensordict.py::TestTensorDictsRequiresGrad::test_squeeze[device0-stacked_td], snapshot/test/test_tensordict.py::TestTensorDictsRequiresGrad::test_squeeze[device0-idx_td], snapshot/test/test_tensordict.py::TestTensorDictsRequiresGrad::test_squeeze[device0-td_reset_bs], snapshot/test/test_tensordict.py::TestTensorDictsRequiresGrad::test_view[device0-td], snapshot/test/test_tensordict.py::TestTensorDictsRequiresGrad::test_view[device0-stacked_td], snapshot/test/test_tensordict.py::TestTensorDictsRequiresGrad::test_view[device0-sub_td], snapshot/test/test_tensordict.py::TestTensorDictsRequiresGrad::test_view[device0-unsqueezed_td], snapshot/test/test_tensordict.py::TestTensorDictsRequiresGrad::test_view[device0-td_reset_bs]; x86_64 / x86_64 | 部分验证 | [Jittor — test tensordict cpu jittor](#execution-test-tensordict-cpu-jittor) | Unblocked at collection on Jittor/compat 6af550ad (12,180 nodes collected); 46 shared CPU/CUDA nodes pass on CPU (46/46) and 66 nodes pass on RTX 4090 CUDA (66/66 including test_create_on_device and 19 explicit cuda:0 device1 nodes across TestGeneric and TestTensorDictsRequiresGrad); remaining test_tensordict.py nodes are not scored. |
| CPU | snapshot/test/test_utils.py::test_make_cache_key, snapshot/test/test_utils.py::test_unravel_key, snapshot/test/test_utils.py::test_unravel_key_list[list], snapshot/test/test_utils.py::test_unravel_key_list[tuple], snapshot/test/test_utils.py::test_unravel_key_to_tuple, snapshot/test/test_utils.py::test_isin_1dim[0-tensor1], snapshot/test/test_utils.py::test_isin_1dim[0-tensor3], snapshot/test/test_utils.py::test_isin_1dim[1-tensor1], snapshot/test/test_utils.py::test_isin_1dim[1-tensor3], snapshot/test/test_utils.py::test_isin_1dim[-1-tensor1], snapshot/test/test_utils.py::test_isin_1dim[-1-tensor3], snapshot/test/test_utils.py::test_isin_1dim[-2-tensor1], snapshot/test/test_utils.py::test_isin_1dim[-2-tensor3], snapshot/test/test_utils.py::test_isin_2dim[0], snapshot/test/test_utils.py::test_isin_2dim[1], snapshot/test/test_utils.py::test_isin_2dim[-1], snapshot/test/test_utils.py::test_isin_2dim[-2], snapshot/test/test_utils.py::test_remove_duplicates_1dim[device0-0-tensor1], snapshot/test/test_utils.py::test_remove_duplicates_1dim[device0-0-tensor3], snapshot/test/test_utils.py::test_remove_duplicates_1dim[device0-0-next], snapshot/test/test_utils.py::test_remove_duplicates_1dim[device0-1-tensor1], snapshot/test/test_utils.py::test_remove_duplicates_1dim[device0-1-tensor3], snapshot/test/test_utils.py::test_remove_duplicates_1dim[device0-1-next], snapshot/test/test_utils.py::test_remove_duplicates_1dim[device0--1-tensor1], snapshot/test/test_utils.py::test_remove_duplicates_1dim[device0--1-tensor3], snapshot/test/test_utils.py::test_remove_duplicates_1dim[device0--1-next], snapshot/test/test_utils.py::test_remove_duplicates_1dim[device0--2-tensor1], snapshot/test/test_utils.py::test_remove_duplicates_1dim[device0--2-tensor3], snapshot/test/test_utils.py::test_remove_duplicates_1dim[device0--2-next], snapshot/test/test_utils.py::test_remove_duplicates_2dims[device0-0], snapshot/test/test_utils.py::test_remove_duplicates_2dims[device0-1], snapshot/test/test_utils.py::test_remove_duplicates_2dims[device0-2], snapshot/test/test_utils.py::test_remove_duplicates_2dims[device0--1], snapshot/test/test_utils.py::test_remove_duplicates_2dims[device0--2], snapshot/test/test_utils.py::test_remove_duplicates_2dims[device0--3]; x86_64 / x86_64 | 部分验证 | [Jittor — test utils cpu jittor](#execution-test-utils-cpu-jittor) | 35 shared CPU/CUDA official utility nodes pass on CPU (35/35) and RTX 4090 CUDA (53/53 including all 18 explicit cuda:0 device1 remove_duplicates nodes) on Jittor/compat 6af550ad; test_parse_tensor_dict_string fails on Jittor tuple Size repr and combinatorial test_getitem_batch_size* nodes are not scored. Ascend 910B3 passed 10 nodes on prior pin 0a23c241 and awaits re-verification on 6af550ad. |
| NVIDIA / CUDA | snapshot/test/test_functorch.py::TestPyTree::test_pytree_map, snapshot/test/test_functorch.py::TestPyTree::test_pytree_map_batch, snapshot/test/test_functorch.py::TestPyTree::test_pytree_vs_apply, snapshot/test/test_functorch.py::TestPyTree::test_device_map[dest0], snapshot/test/test_functorch.py::TestPyTree::test_device_map[dest1], snapshot/test/test_functorch.py::TestPyTree::test_shape_map; NVIDIA GeForce RTX 4090 | 部分验证 | [Jittor — test functorch cuda jittor](#execution-test-functorch-cuda-jittor) | RTX 4090 CUDA selection covers 6 official TestPyTree nodes (including explicit cuda:0 test_device_map[dest1]) on Jittor/compat 6af550ad; vmap/functorch transform nodes are not scored. |
| NVIDIA / CUDA | test/test_memmap.py | 阻塞 | — | Blocked on CUDA (RTX 4090) at collection on Jittor/compat 6af550ad: jittor.compat.torch lacks StorageBase (used by MemoryMappedTensor). |
| NVIDIA / CUDA | test/test_nn.py | 阻塞 | — | Blocked on CUDA (RTX 4090) at collection on Jittor/compat 6af550ad: progressed past Binomial and LKJCholesky, now blocked in TestInteractionType because jittor.compat.torch.distributions lacks Cauchy (and additional unimplemented distributions). |
| NVIDIA / CUDA | snapshot/test/test_tensorclass.py::TestTensorClass::test_device[device0], snapshot/test/test_tensorclass.py::TestTensorClass::test_device[device1], snapshot/test/test_tensorclass.py::TestTensorClass::test_indexing[True], snapshot/test/test_tensorclass.py::TestTensorClass::test_indexing[False], snapshot/test/test_tensorclass.py::TestTensorClass::test_reshape, snapshot/test/test_tensorclass.py::TestTensorClass::test_permute, snapshot/test/test_tensorclass.py::TestTensorClass::test_squeeze, snapshot/test/test_tensorclass.py::TestTensorClass::test_unsqueeze, snapshot/test/test_tensorclass.py::TestTensorClass::test_view, snapshot/test/test_tensorclass.py::TestTensorClass::test_unbind, snapshot/test/test_tensorclass.py::TestTensorClass::test_select, snapshot/test/test_tensorclass.py::TestTensorClass::test_consolidate[False], snapshot/test/test_tensorclass.py::TestTensorClass::test_to_tensordict, snapshot/test/test_tensorclass.py::TestTensorClass::test_to_lazystack, snapshot/test/test_tensorclass.py::TestTensorClass::test_pre_allocate, snapshot/test/test_tensorclass.py::TestTensorClass::test_nested; NVIDIA GeForce RTX 4090 | 部分验证 | [Jittor — test tensorclass cuda jittor](#execution-test-tensorclass-cuda-jittor) | RTX 4090 CUDA selection covers 16 official tensorclass nodes (including explicit cuda:0 test_device[device1]) on Jittor/compat 6af550ad; the remaining test_tensorclass.py nodes are not scored. |
| NVIDIA / CUDA | snapshot/test/test_tensordict.py::TestGeneric::test_depth, snapshot/test/test_tensordict.py::TestGeneric::test_cat_td[device0], snapshot/test/test_tensordict.py::TestGeneric::test_cat_from_tensordict, snapshot/test/test_tensordict.py::TestGeneric::test_clone_empty[True], snapshot/test/test_tensordict.py::TestGeneric::test_clone_empty[False], snapshot/test/test_tensordict.py::TestGeneric::test_construct_from_kwargs, snapshot/test/test_tensordict.py::TestGeneric::test_dtype, snapshot/test/test_tensordict.py::TestGeneric::test_empty, snapshot/test/test_tensordict.py::TestGeneric::test_exclude_nested[True], snapshot/test/test_tensordict.py::TestGeneric::test_exclude_nested[False], snapshot/test/test_tensordict.py::TestGeneric::test_expand[device0], snapshot/test/test_tensordict.py::TestGeneric::test_expand_as, snapshot/test/test_tensordict.py::TestGeneric::test_expand_with_singleton[device0], snapshot/test/test_tensordict.py::TestGeneric::test_flatten_empty[in_out0], snapshot/test/test_tensordict.py::TestGeneric::test_flatten_empty[in_out1], snapshot/test/test_tensordict.py::TestGeneric::test_flatten_empty[in_out2], snapshot/test/test_tensordict.py::TestGeneric::test_flatten_empty[in_out3], snapshot/test/test_tensordict.py::TestGeneric::test_flatten_empty[in_out4], snapshot/test/test_tensordict.py::TestGeneric::test_flatten_00, snapshot/test/test_tensordict.py::TestGeneric::test_fromkeys, snapshot/test/test_tensordict.py::TestGeneric::test_from_any, snapshot/test/test_tensordict.py::TestGeneric::test_from_any_list, snapshot/test/test_tensordict.py::TestGeneric::test_from_any_userdict, snapshot/test/test_tensordict.py::TestGeneric::test_from_dataclass, snapshot/test/test_tensordict.py::TestGeneric::test_from_dict_instance, snapshot/test/test_tensordict.py::TestGeneric::test_getitem_nested, snapshot/test/test_tensordict.py::TestGeneric::test_inferred_view_size, snapshot/test/test_tensordict.py::TestGeneric::test_is_empty, snapshot/test/test_tensordict.py::TestGeneric::test_is_in, snapshot/test/test_tensordict.py::TestGeneric::test_keys_view, snapshot/test/test_tensordict.py::TestGeneric::test_mask_td[device0], snapshot/test/test_tensordict.py::TestTensorDictsRequiresGrad::test_expand[device0-td], snapshot/test/test_tensordict.py::TestTensorDictsRequiresGrad::test_expand[device0-stacked_td], snapshot/test/test_tensordict.py::TestTensorDictsRequiresGrad::test_expand[device0-sub_td], snapshot/test/test_tensordict.py::TestTensorDictsRequiresGrad::test_expand[device0-idx_td], snapshot/test/test_tensordict.py::TestTensorDictsRequiresGrad::test_expand[device0-unsqueezed_td], snapshot/test/test_tensordict.py::TestTensorDictsRequiresGrad::test_expand[device0-td_reset_bs], snapshot/test/test_tensordict.py::TestTensorDictsRequiresGrad::test_squeeze[device0-td], snapshot/test/test_tensordict.py::TestTensorDictsRequiresGrad::test_squeeze[device0-stacked_td], snapshot/test/test_tensordict.py::TestTensorDictsRequiresGrad::test_squeeze[device0-idx_td], snapshot/test/test_tensordict.py::TestTensorDictsRequiresGrad::test_squeeze[device0-td_reset_bs], snapshot/test/test_tensordict.py::TestTensorDictsRequiresGrad::test_view[device0-td], snapshot/test/test_tensordict.py::TestTensorDictsRequiresGrad::test_view[device0-stacked_td], snapshot/test/test_tensordict.py::TestTensorDictsRequiresGrad::test_view[device0-sub_td], snapshot/test/test_tensordict.py::TestTensorDictsRequiresGrad::test_view[device0-unsqueezed_td], snapshot/test/test_tensordict.py::TestTensorDictsRequiresGrad::test_view[device0-td_reset_bs]; NVIDIA GeForce RTX 4090 | 部分验证 | [Jittor — test tensordict cuda jittor](#execution-test-tensordict-cuda-jittor) | Unblocked at collection on Jittor/compat 6af550ad (12,180 nodes collected); 46 shared CPU/CUDA nodes pass on CPU (46/46) and 66 nodes pass on RTX 4090 CUDA (66/66 including test_create_on_device and 19 explicit cuda:0 device1 nodes across TestGeneric and TestTensorDictsRequiresGrad); remaining test_tensordict.py nodes are not scored. |
| NVIDIA / CUDA | snapshot/test/test_utils.py::test_make_cache_key, snapshot/test/test_utils.py::test_unravel_key, snapshot/test/test_utils.py::test_unravel_key_list[list], snapshot/test/test_utils.py::test_unravel_key_list[tuple], snapshot/test/test_utils.py::test_unravel_key_to_tuple, snapshot/test/test_utils.py::test_isin_1dim[0-tensor1], snapshot/test/test_utils.py::test_isin_1dim[0-tensor3], snapshot/test/test_utils.py::test_isin_1dim[1-tensor1], snapshot/test/test_utils.py::test_isin_1dim[1-tensor3], snapshot/test/test_utils.py::test_isin_1dim[-1-tensor1], snapshot/test/test_utils.py::test_isin_1dim[-1-tensor3], snapshot/test/test_utils.py::test_isin_1dim[-2-tensor1], snapshot/test/test_utils.py::test_isin_1dim[-2-tensor3], snapshot/test/test_utils.py::test_isin_2dim[0], snapshot/test/test_utils.py::test_isin_2dim[1], snapshot/test/test_utils.py::test_isin_2dim[-1], snapshot/test/test_utils.py::test_isin_2dim[-2], snapshot/test/test_utils.py::test_remove_duplicates_1dim[device0-0-tensor1], snapshot/test/test_utils.py::test_remove_duplicates_1dim[device0-0-tensor3], snapshot/test/test_utils.py::test_remove_duplicates_1dim[device0-0-next], snapshot/test/test_utils.py::test_remove_duplicates_1dim[device0-1-tensor1], snapshot/test/test_utils.py::test_remove_duplicates_1dim[device0-1-tensor3], snapshot/test/test_utils.py::test_remove_duplicates_1dim[device0-1-next], snapshot/test/test_utils.py::test_remove_duplicates_1dim[device0--1-tensor1], snapshot/test/test_utils.py::test_remove_duplicates_1dim[device0--1-tensor3], snapshot/test/test_utils.py::test_remove_duplicates_1dim[device0--1-next], snapshot/test/test_utils.py::test_remove_duplicates_1dim[device0--2-tensor1], snapshot/test/test_utils.py::test_remove_duplicates_1dim[device0--2-tensor3], snapshot/test/test_utils.py::test_remove_duplicates_1dim[device0--2-next], snapshot/test/test_utils.py::test_remove_duplicates_2dims[device0-0], snapshot/test/test_utils.py::test_remove_duplicates_2dims[device0-1], snapshot/test/test_utils.py::test_remove_duplicates_2dims[device0-2], snapshot/test/test_utils.py::test_remove_duplicates_2dims[device0--1], snapshot/test/test_utils.py::test_remove_duplicates_2dims[device0--2], snapshot/test/test_utils.py::test_remove_duplicates_2dims[device0--3]; NVIDIA GeForce RTX 4090 | 部分验证 | [Jittor — test utils cuda jittor](#execution-test-utils-cuda-jittor) | 35 shared CPU/CUDA official utility nodes pass on CPU (35/35) and RTX 4090 CUDA (53/53 including all 18 explicit cuda:0 device1 remove_duplicates nodes) on Jittor/compat 6af550ad; test_parse_tensor_dict_string fails on Jittor tuple Size repr and combinatorial test_getitem_batch_size* nodes are not scored. Ascend 910B3 passed 10 nodes on prior pin 0a23c241 and awaits re-verification on 6af550ad. |
| AMD / ROCm | 尚未登记配置 | 未验证 | — | 未验证 |
| Ascend | snapshot/test/test_utils.py::test_make_cache_key, snapshot/test/test_utils.py::test_unravel_key, snapshot/test/test_utils.py::test_unravel_key_list[list], snapshot/test/test_utils.py::test_unravel_key_list[tuple], snapshot/test/test_utils.py::test_unravel_key_to_tuple, snapshot/test/test_utils.py::test_isin_1dim[0-tensor1], snapshot/test/test_utils.py::test_isin_1dim[0-tensor3], snapshot/test/test_utils.py::test_isin_1dim[1-tensor1], snapshot/test/test_utils.py::test_isin_1dim[1-tensor3], snapshot/test/test_utils.py::test_isin_1dim[-1-tensor1], snapshot/test/test_utils.py::test_isin_1dim[-1-tensor3], snapshot/test/test_utils.py::test_isin_1dim[-2-tensor1], snapshot/test/test_utils.py::test_isin_1dim[-2-tensor3], snapshot/test/test_utils.py::test_isin_2dim[0], snapshot/test/test_utils.py::test_isin_2dim[1], snapshot/test/test_utils.py::test_isin_2dim[-1], snapshot/test/test_utils.py::test_isin_2dim[-2], snapshot/test/test_utils.py::test_remove_duplicates_1dim[device0-0-tensor1], snapshot/test/test_utils.py::test_remove_duplicates_1dim[device0-0-tensor3], snapshot/test/test_utils.py::test_remove_duplicates_1dim[device0-0-next], snapshot/test/test_utils.py::test_remove_duplicates_1dim[device0-1-tensor1], snapshot/test/test_utils.py::test_remove_duplicates_1dim[device0-1-tensor3], snapshot/test/test_utils.py::test_remove_duplicates_1dim[device0-1-next], snapshot/test/test_utils.py::test_remove_duplicates_1dim[device0--1-tensor1], snapshot/test/test_utils.py::test_remove_duplicates_1dim[device0--1-tensor3], snapshot/test/test_utils.py::test_remove_duplicates_1dim[device0--1-next], snapshot/test/test_utils.py::test_remove_duplicates_1dim[device0--2-tensor1], snapshot/test/test_utils.py::test_remove_duplicates_1dim[device0--2-tensor3], snapshot/test/test_utils.py::test_remove_duplicates_1dim[device0--2-next], snapshot/test/test_utils.py::test_remove_duplicates_2dims[device0-0], snapshot/test/test_utils.py::test_remove_duplicates_2dims[device0-1], snapshot/test/test_utils.py::test_remove_duplicates_2dims[device0-2], snapshot/test/test_utils.py::test_remove_duplicates_2dims[device0--1], snapshot/test/test_utils.py::test_remove_duplicates_2dims[device0--2], snapshot/test/test_utils.py::test_remove_duplicates_2dims[device0--3]; Ascend 910B3 | 未验证 | [Jittor — test utils ascend jittor](#execution-test-utils-ascend-jittor) | 35 shared CPU/CUDA official utility nodes pass on CPU (35/35) and RTX 4090 CUDA (53/53 including all 18 explicit cuda:0 device1 remove_duplicates nodes) on Jittor/compat 6af550ad; test_parse_tensor_dict_string fails on Jittor tuple Size repr and combinatorial test_getitem_batch_size* nodes are not scored. Ascend 910B3 passed 10 nodes on prior pin 0a23c241 and awaits re-verification on 6af550ad. |

<a id="tutorials-sphinx-tuto-tensordict-keys-py"></a>

## 张量字段与嵌套键

[官方示例](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/tensordict_keys.py)

| 设备 | 选定范围 | 结果 | 证据 | 未覆盖范围 |
|---|---|---|---|---|
| CPU | 尚未登记配置 | 未验证 | — | 未验证 |
| NVIDIA / CUDA | tutorials/sphinx_tuto/tensordict_keys.py; NVIDIA GeForce RTX 4090 | 部分验证 | [Jittor — tutorial:tutorials/sphinx tuto/tensordict keys.py:cuda](#execution-tutorial-tutorials-sphinx-tuto-tensordict-keys-py-cuda) | Verified on RTX 4090 CUDA under Jittor/compat 6af550ad; Ascend 910B3 passed on prior pin 0a23c241 and awaits re-verification on 6af550ad; CPU/ROCm unverified. |
| AMD / ROCm | 尚未登记配置 | 未验证 | — | 未验证 |
| Ascend | tutorials/sphinx_tuto/tensordict_keys.py; Ascend 910B3 | 未验证 | [Jittor — tutorial:tutorials/sphinx tuto/tensordict keys.py:ascend](#execution-tutorial-tutorials-sphinx-tuto-tensordict-keys-py-ascend) | Verified on RTX 4090 CUDA under Jittor/compat 6af550ad; Ascend 910B3 passed on prior pin 0a23c241 and awaits re-verification on 6af550ad; CPU/ROCm unverified. |

<a id="tutorials-sphinx-tuto-tensordict-shapes-py"></a>

## 张量形状与批次操作

[官方示例](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/tensordict_shapes.py)

| 设备 | 选定范围 | 结果 | 证据 | 未覆盖范围 |
|---|---|---|---|---|
| CPU | 尚未登记配置 | 未验证 | — | 未验证 |
| NVIDIA / CUDA | tutorials/sphinx_tuto/tensordict_shapes.py | 阻塞 | — | Blocked on CUDA (RTX 4090) on Jittor/compat 6af550ad: LazyStackedTensorDict repr now passes via Tensor.is_shared(), then torch.stack([tensordict, cloned_tensordict]) fails because jittor.compat.torch.stack does not dispatch __torch_function__ for TensorDict (JittorError: type &lt;TensorDict&gt; not support for jittor array). |
| AMD / ROCm | 尚未登记配置 | 未验证 | — | 未验证 |
| Ascend | 尚未登记配置 | 未验证 | — | 未验证 |

<a id="tutorials-sphinx-tuto-tensordict-slicing-py"></a>

## 张量切片与索引

[官方示例](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/tensordict_slicing.py)

| 设备 | 选定范围 | 结果 | 证据 | 未覆盖范围 |
|---|---|---|---|---|
| CPU | 尚未登记配置 | 未验证 | — | 未验证 |
| NVIDIA / CUDA | tutorials/sphinx_tuto/tensordict_slicing.py; NVIDIA GeForce RTX 4090 | 部分验证 | [Jittor — tutorial:tutorials/sphinx tuto/tensordict slicing.py:cuda](#execution-tutorial-tutorials-sphinx-tuto-tensordict-slicing-py-cuda) | Verified on RTX 4090 CUDA under Jittor/compat 6af550ad; Ascend 910B3 passed on prior pin 0a23c241 and awaits re-verification on 6af550ad; CPU/ROCm unverified. |
| AMD / ROCm | 尚未登记配置 | 未验证 | — | 未验证 |
| Ascend | tutorials/sphinx_tuto/tensordict_slicing.py; Ascend 910B3 | 未验证 | [Jittor — tutorial:tutorials/sphinx tuto/tensordict slicing.py:ascend](#execution-tutorial-tutorials-sphinx-tuto-tensordict-slicing-py-ascend) | Verified on RTX 4090 CUDA under Jittor/compat 6af550ad; Ascend 910B3 passed on prior pin 0a23c241 and awaits re-verification on 6af550ad; CPU/ROCm unverified. |

<a id="tutorials-sphinx-tuto-tensordict-memory-py"></a>

## 张量设备、共享内存与内存映射

[官方示例](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/tensordict_memory.py)

| 设备 | 选定范围 | 结果 | 证据 | 未覆盖范围 |
|---|---|---|---|---|
| CPU | 尚未登记配置 | 未验证 | — | 未验证 |
| NVIDIA / CUDA | tutorials/sphinx_tuto/tensordict_memory.py | 阻塞 | — | Blocked on CUDA (RTX 4090) on Jittor/compat 6af550ad: jittor.compat.torch lacks StorageBase required by MemoryMappedTensor. |
| AMD / ROCm | 尚未登记配置 | 未验证 | — | 未验证 |
| Ascend | 尚未登记配置 | 未验证 | — | 未验证 |

<a id="tutorials-sphinx-tuto-tensordict-module-py"></a>

## 具名输入输出网络模块

[官方示例](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/tensordict_module.py)

| 设备 | 选定范围 | 结果 | 证据 | 未覆盖范围 |
|---|---|---|---|---|
| CPU | 尚未登记配置 | 未验证 | — | 未验证 |
| NVIDIA / CUDA | tutorials/sphinx_tuto/tensordict_module.py; NVIDIA GeForce RTX 4090 | 部分验证 | [Jittor — tutorial:tutorials/sphinx tuto/tensordict module.py:cuda](#execution-tutorial-tutorials-sphinx-tuto-tensordict-module-py-cuda) | 其他配置与设备 |
| AMD / ROCm | 尚未登记配置 | 未验证 | — | 未验证 |
| Ascend | 尚未登记配置 | 未验证 | — | 未验证 |

<a id="tutorials-sphinx-tuto-data-fashion-py"></a>

## TensorDict 数据集与训练管线

[官方示例](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/data_fashion.py)

| 设备 | 选定范围 | 结果 | 证据 | 未覆盖范围 |
|---|---|---|---|---|
| CPU | 尚未登记配置 | 未验证 | — | 未验证 |
| NVIDIA / CUDA | tutorials/sphinx_tuto/data_fashion.py | 阻塞 | — | Blocked on CUDA (RTX 4090) on Jittor/compat 6af550ad: torchvision.datasets.FashionMNIST is a stub without len(), and MemoryMappedTensor requires missing torch.StorageBase. |
| AMD / ROCm | 尚未登记配置 | 未验证 | — | 未验证 |
| Ascend | 尚未登记配置 | 未验证 | — | 未验证 |

<a id="tutorials-sphinx-tuto-tensorclass-fashion-py"></a>

## Tensorclass 数据集与训练管线

[官方示例](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/tensorclass_fashion.py)

| 设备 | 选定范围 | 结果 | 证据 | 未覆盖范围 |
|---|---|---|---|---|
| CPU | 尚未登记配置 | 未验证 | — | 未验证 |
| NVIDIA / CUDA | tutorials/sphinx_tuto/tensorclass_fashion.py | 阻塞 | — | Blocked on CUDA (RTX 4090) on Jittor/compat 6af550ad: torchvision.datasets.FashionMNIST is a stub without len(), and MemoryMappedTensor requires missing torch.StorageBase. |
| AMD / ROCm | 尚未登记配置 | 未验证 | — | 未验证 |
| Ascend | 尚未登记配置 | 未验证 | — | 未验证 |

<a id="tutorials-sphinx-tuto-streamed-tensordict-py"></a>

## 流式张量数据

[官方示例](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/streamed_tensordict.py)

| 设备 | 选定范围 | 结果 | 证据 | 未覆盖范围 |
|---|---|---|---|---|
| CPU | 尚未登记配置 | 未验证 | — | 未验证 |
| NVIDIA / CUDA | tutorials/sphinx_tuto/streamed_tensordict.py | 阻塞 | — | Blocked on CUDA (RTX 4090) on Jittor/compat 6af550ad: LazyStackedTensorDict repr now passes via Tensor.is_shared(), then data + 1 fails because jittor.compat.torch lacks _foreach_add. |
| AMD / ROCm | 尚未登记配置 | 未验证 | — | 未验证 |
| Ascend | 尚未登记配置 | 未验证 | — | 未验证 |

<a id="tutorials-sphinx-tuto-export-py"></a>

## 模型导出

[官方示例](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/export.py)

| 设备 | 选定范围 | 结果 | 证据 | 未覆盖范围 |
|---|---|---|---|---|
| CPU | 尚未登记配置 | 未验证 | — | 未验证 |
| NVIDIA / CUDA | tutorials/sphinx_tuto/export.py | 阻塞 | — | Blocked on CUDA (RTX 4090) on Jittor/compat 6af550ad: LKJCholesky import now passes, then blocked by NotImplementedError because jittor.compat.torch does not implement torch.export.ExportedProgram.graph_module. |
| AMD / ROCm | 尚未登记配置 | 未验证 | — | 未验证 |
| Ascend | 尚未登记配置 | 未验证 | — | 未验证 |

<a id="tutorials-sphinx-tuto-tensordict-preallocation-py"></a>

## 张量内存预分配

[官方示例](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/tensordict_preallocation.py)

| 设备 | 选定范围 | 结果 | 证据 | 未覆盖范围 |
|---|---|---|---|---|
| CPU | 尚未登记配置 | 未验证 | — | 未验证 |
| NVIDIA / CUDA | tutorials/sphinx_tuto/tensordict_preallocation.py; NVIDIA GeForce RTX 4090 | 部分验证 | [Jittor — tutorial:tutorials/sphinx tuto/tensordict preallocation.py:cuda](#execution-tutorial-tutorials-sphinx-tuto-tensordict-preallocation-py-cuda) | Verified on RTX 4090 CUDA under Jittor/compat 6af550ad; Ascend 910B3 passed on prior pin 0a23c241 and awaits re-verification on 6af550ad; CPU/ROCm unverified. |
| AMD / ROCm | 尚未登记配置 | 未验证 | — | 未验证 |
| Ascend | tutorials/sphinx_tuto/tensordict_preallocation.py; Ascend 910B3 | 未验证 | [Jittor — tutorial:tutorials/sphinx tuto/tensordict preallocation.py:ascend](#execution-tutorial-tutorials-sphinx-tuto-tensordict-preallocation-py-ascend) | Verified on RTX 4090 CUDA under Jittor/compat 6af550ad; Ascend 910B3 passed on prior pin 0a23c241 and awaits re-verification on 6af550ad; CPU/ROCm unverified. |

<a id="tutorials-sphinx-tuto-tensorclass-imagenet-py"></a>

## Tensorclass 批量加载与预处理加速

[官方示例](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/tensorclass_imagenet.py)

| 设备 | 选定范围 | 结果 | 证据 | 未覆盖范围 |
|---|---|---|---|---|
| CPU | 尚未登记配置 | 未验证 | — | 未验证 |
| NVIDIA / CUDA | tutorials/sphinx_tuto/tensorclass_imagenet.py | 阻塞 | — | Blocked on CUDA (RTX 4090) on Jittor/compat 6af550ad: torchvision.datasets.ImageFolder is a stub without len() (plus missing hymenoptera_data dataset and torch.StorageBase for MemoryMappedTensor). |
| AMD / ROCm | 尚未登记配置 | 未验证 | — | 未验证 |
| Ascend | 尚未登记配置 | 未验证 | — | 未验证 |

<a id="execution-results"></a>

## 执行摘要

已记录 Jittor 官方测试运行：7 份；完整通过的节点/硬件组合：232 个。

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
| 35 | 0 | 0 | 0 |

设备：x86_64 / x86_64; cpu

版本：library_version: 0.10.0; jittor_version: 2.0.2; compat_version: 2.0.2; torch_version: 2.0.2

上游: `c34264a58b12471dc3e2913ea586b32431872d4c`

Jittor/compat: `6af550ad8b49b3eb3cba6747bb12b1f72b2c1270`

对照：The same 35 official utility nodes run under the Jittor candidate (6af550ad) and an independent native PyTorch oracle on the same CPU host; the upstream assertions are the comparison.; atol=0; rtol=0

参考：[PyTorch — test utils cpu torch](#execution-test-utils-cpu-torch)

| 官方测试文件 | 选定节点数 |
|---|---|
| [snapshot/test/test_utils.py](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/snapshot/test/test_utils.py) | 35 |

<a id="execution-test-utils-cpu-torch"></a>

### PyTorch — test utils cpu torch

| 通过 | 失败 | 跳过或预期失败 | 退出码 |
|---|---|---|---|
| 35 | 0 | 0 | 0 |

设备：x86_64 / x86_64; cpu

版本：library_version: 0.10.0; jittor_version: 未记录; compat_version: 未记录; torch_version: 2.11.0+cu126

上游: `c34264a58b12471dc3e2913ea586b32431872d4c`

| 官方测试文件 | 选定节点数 |
|---|---|
| [snapshot/test/test_utils.py](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/snapshot/test/test_utils.py) | 35 |

<a id="execution-test-utils-cuda-jittor"></a>

### Jittor — test utils cuda jittor

| 通过 | 失败 | 跳过或预期失败 | 退出码 |
|---|---|---|---|
| 53 | 0 | 0 | 0 |

设备：NVIDIA GeForce RTX 4090; cuda

版本：library_version: 0.10.0; jittor_version: 2.0.2; compat_version: 2.0.2; torch_version: 2.0.2

上游: `c34264a58b12471dc3e2913ea586b32431872d4c`

Jittor/compat: `6af550ad8b49b3eb3cba6747bb12b1f72b2c1270`

对照：All 53 non-combinatorial official utility nodes (35 shared CPU/CUDA nodes plus all 18 explicit cuda:0 device1 remove_duplicates nodes) run under the Jittor candidate (6af550ad) and an independent native PyTorch CUDA oracle on the same RTX 4090 GPU; the upstream assertions are the comparison.; atol=0; rtol=0

参考：[PyTorch — test utils cuda torch](#execution-test-utils-cuda-torch)

| 官方测试文件 | 选定节点数 |
|---|---|
| [snapshot/test/test_utils.py](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/snapshot/test/test_utils.py) | 53 |

<a id="execution-test-utils-cuda-torch"></a>

### PyTorch — test utils cuda torch

| 通过 | 失败 | 跳过或预期失败 | 退出码 |
|---|---|---|---|
| 53 | 0 | 0 | 0 |

设备：NVIDIA GeForce RTX 4090; cuda

版本：library_version: 0.10.0; jittor_version: 未记录; compat_version: 未记录; torch_version: 2.11.0+cu126

上游: `c34264a58b12471dc3e2913ea586b32431872d4c`

| 官方测试文件 | 选定节点数 |
|---|---|
| [snapshot/test/test_utils.py](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/snapshot/test/test_utils.py) | 53 |

<a id="execution-test-tensorclass-cuda-jittor"></a>

### Jittor — test tensorclass cuda jittor

| 通过 | 失败 | 跳过或预期失败 | 退出码 |
|---|---|---|---|
| 16 | 0 | 0 | 0 |

设备：NVIDIA GeForce RTX 4090; cuda

版本：library_version: 0.10.0; jittor_version: 2.0.2; compat_version: 2.0.2; torch_version: 2.0.2

上游: `c34264a58b12471dc3e2913ea586b32431872d4c`

Jittor/compat: `6af550ad8b49b3eb3cba6747bb12b1f72b2c1270`

对照：16 official tensorclass nodes (including explicit cuda:0 placement in test_device[device1]) run under the Jittor candidate (6af550ad) and an independent native PyTorch CUDA oracle on the same RTX 4090 GPU; the upstream assertions are the comparison.; atol=0; rtol=0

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

Jittor/compat: `6af550ad8b49b3eb3cba6747bb12b1f72b2c1270`

对照：6 official TestPyTree nodes (including explicit cuda:0 transfer in test_device_map[dest1]) run under the Jittor candidate (6af550ad) and an independent native PyTorch CUDA oracle on the same RTX 4090 GPU; the upstream assertions are the comparison.; atol=0; rtol=0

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

Jittor/compat: `6af550ad8b49b3eb3cba6747bb12b1f72b2c1270`

<a id="execution-tutorial-tutorials-sphinx-tuto-tensordict-slicing-py-cuda"></a>

### Jittor — tutorial:tutorials/sphinx tuto/tensordict slicing.py:cuda

| 通过 | 失败 | 跳过或预期失败 | 退出码 |
|---|---|---|---|
| 0 | 0 | 0 | 0 |

设备：NVIDIA GeForce RTX 4090; cuda

版本：library_version: 0.10.0; jittor_version: 2.0.2; compat_version: 2.0.2; torch_version: 2.0.2

上游: `c34264a58b12471dc3e2913ea586b32431872d4c`

Jittor/compat: `6af550ad8b49b3eb3cba6747bb12b1f72b2c1270`

<a id="execution-tutorial-tutorials-sphinx-tuto-tensordict-preallocation-py-cuda"></a>

### Jittor — tutorial:tutorials/sphinx tuto/tensordict preallocation.py:cuda

| 通过 | 失败 | 跳过或预期失败 | 退出码 |
|---|---|---|---|
| 0 | 0 | 0 | 0 |

设备：NVIDIA GeForce RTX 4090; cuda

版本：library_version: 0.10.0; jittor_version: 2.0.2; compat_version: 2.0.2; torch_version: 2.0.2

上游: `c34264a58b12471dc3e2913ea586b32431872d4c`

Jittor/compat: `6af550ad8b49b3eb3cba6747bb12b1f72b2c1270`

<a id="execution-test-tensordict-cpu-jittor"></a>

### Jittor — test tensordict cpu jittor

| 通过 | 失败 | 跳过或预期失败 | 退出码 |
|---|---|---|---|
| 46 | 0 | 0 | 0 |

设备：x86_64 / x86_64; cpu

版本：library_version: 0.10.0; jittor_version: 2.0.2; compat_version: 2.0.2; torch_version: 2.0.2

上游: `c34264a58b12471dc3e2913ea586b32431872d4c`

Jittor/compat: `6af550ad8b49b3eb3cba6747bb12b1f72b2c1270`

对照：The same 46 official TestGeneric and TestTensorDictsRequiresGrad nodes run under the Jittor candidate (6af550ad) and an independent native PyTorch oracle on the same CPU host; the upstream assertions are the comparison.; atol=0; rtol=0

参考：[PyTorch — test tensordict cpu torch](#execution-test-tensordict-cpu-torch)

| 官方测试文件 | 选定节点数 |
|---|---|
| [snapshot/test/test_tensordict.py](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/snapshot/test/test_tensordict.py) | 46 |

<a id="execution-test-tensordict-cpu-torch"></a>

### PyTorch — test tensordict cpu torch

| 通过 | 失败 | 跳过或预期失败 | 退出码 |
|---|---|---|---|
| 46 | 0 | 0 | 0 |

设备：x86_64 / x86_64; cpu

版本：library_version: 0.10.0; jittor_version: 未记录; compat_version: 未记录; torch_version: 2.11.0+cu126

上游: `c34264a58b12471dc3e2913ea586b32431872d4c`

| 官方测试文件 | 选定节点数 |
|---|---|
| [snapshot/test/test_tensordict.py](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/snapshot/test/test_tensordict.py) | 46 |

<a id="execution-test-tensordict-cuda-jittor"></a>

### Jittor — test tensordict cuda jittor

| 通过 | 失败 | 跳过或预期失败 | 退出码 |
|---|---|---|---|
| 66 | 0 | 0 | 0 |

设备：NVIDIA GeForce RTX 4090; cuda

版本：library_version: 0.10.0; jittor_version: 2.0.2; compat_version: 2.0.2; torch_version: 2.0.2

上游: `c34264a58b12471dc3e2913ea586b32431872d4c`

Jittor/compat: `6af550ad8b49b3eb3cba6747bb12b1f72b2c1270`

对照：66 official TestGeneric and TestTensorDictsRequiresGrad nodes (46 shared CPU/CUDA nodes plus test_create_on_device and 19 explicit cuda:0 device1 nodes) run under the Jittor candidate (6af550ad) and an independent native PyTorch CUDA oracle on the same RTX 4090 GPU; the upstream assertions are the comparison.; atol=0; rtol=0

参考：[PyTorch — test tensordict cuda torch](#execution-test-tensordict-cuda-torch)

| 官方测试文件 | 选定节点数 |
|---|---|
| [snapshot/test/test_tensordict.py](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/snapshot/test/test_tensordict.py) | 66 |

<a id="execution-test-tensordict-cuda-torch"></a>

### PyTorch — test tensordict cuda torch

| 通过 | 失败 | 跳过或预期失败 | 退出码 |
|---|---|---|---|
| 66 | 0 | 0 | 0 |

设备：NVIDIA GeForce RTX 4090; cuda

版本：library_version: 0.10.0; jittor_version: 未记录; compat_version: 未记录; torch_version: 2.11.0+cu126

上游: `c34264a58b12471dc3e2913ea586b32431872d4c`

| 官方测试文件 | 选定节点数 |
|---|---|
| [snapshot/test/test_tensordict.py](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/snapshot/test/test_tensordict.py) | 66 |

<a id="execution-tutorial-tutorials-sphinx-tuto-tensordict-module-py-cuda"></a>

### Jittor — tutorial:tutorials/sphinx tuto/tensordict module.py:cuda

| 通过 | 失败 | 跳过或预期失败 | 退出码 |
|---|---|---|---|
| 0 | 0 | 0 | 0 |

设备：NVIDIA GeForce RTX 4090; cuda

版本：library_version: 0.10.0; jittor_version: 2.0.2; compat_version: 2.0.2; torch_version: 2.0.2

上游: `c34264a58b12471dc3e2913ea586b32431872d4c`

Jittor/compat: `6af550ad8b49b3eb3cba6747bb12b1f72b2c1270`
