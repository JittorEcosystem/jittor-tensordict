# 功能与芯片支持

[中文](support.md) · [English](support.en.md)

## 单测与当前验收

已记录 Jittor 官方测试运行：0 份；完整通过的节点/硬件组合：0 个。这是执行记录，不自动等于数值验收；原生 PyTorch 烟测和历史运行不计入当前 Jittor 运行。

[测试范围与复现命令](testing.md) · `python tools/run_host_tests.py`

本仓主机契约测试：151 通过、5 跳过；不代表张量或设备执行。

## 验收标准

**未验证（待验收）**表示没有匹配证据，或已有证据深度不足，不等于不支持。主机测试只验证 fixture、适配逻辑和工具。已有有限验收只覆盖记录中的节点及断言，不自动授予 L2/L3。

| 层次 | 所需证据 |
|---|---|
| L1：能运行 | 真实官方 API 无错误执行；仅导入成功不够，不声明数值一致。 |
| L2：数值对齐 | 独立原生 PyTorch 环境；上游版本、checkpoint、全部参数与 buffers、输入、seed、dtype、device 一致。对比输出/logits/loss，以及所有相关输入梯度和参数梯度，包含 None/零/NaN/Inf 掩码。运行前声明各 dtype 的 atol/rtol，不要求逐位相同。 |
| L3：训练/状态对齐 | 多步 loss、参数和优化器状态轨迹；声明 checkpoint 能力时还需保存与恢复验收。 |
| L4：性能验收 | 同步执行，使用明确的真实规模，与独立基线比较速度及峰值内存，并声明验收阈值；仅输出耗时不算验收。 |

每个适用层次都要求节点实际张量位于声明的真实设备，并且零 fallback；父进程探针不能证明 worker 或测试节点。CPU、CUDA、ROCm、Ascend 分别验收，一张卡、一个 dtype 或模型不能代表整个家族。推理或不可微功能的 backward 可标不适用，但必须说明具体原因。

状态含义：**已验收**受链接证据范围限制；**部分**必须说明限制；**不支持**需有已知不兼容依据；**阻塞**表示记录中的前置条件或未解决失败，不是通过（解决前保留待验收并说明限制）；**不适用**必须说明原因。L1–L4 是验收定义，不是本次新增的通过徽章。

TensorDict 应对比 keys、shape、dtype、值、别名/修改行为及相关容器状态；storage、memmap、序列化能力还需持久化和重新加载检查。纯容器操作不强求 logits；只有可微操作要求梯度对齐。

## 官方测试

10 个原始测试模块。每行是测试目标，不表示其中所有参数化节点或设备均已通过。

| 测试 / 示例及原始路径 | CPU | NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|---|---|
| [test/test_compile.py](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/test/test_compile.py) | 未验证 | 未验证 | 未验证 | 未验证 |
| [test/test_distributed.py](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/test/test_distributed.py) | 未验证 | 未验证 | 未验证 | 未验证 |
| [test/test_functorch.py](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/test/test_functorch.py) | 未验证 | 未验证 | 未验证 | 未验证 |
| [test/test_fx.py](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/test/test_fx.py) | 未验证 | 未验证 | 未验证 | 未验证 |
| [test/test_h5.py](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/test/test_h5.py) | 未验证 | 未验证 | 未验证 | 未验证 |
| [test/test_memmap.py](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/test/test_memmap.py) | 未验证 | 未验证 | 未验证 | 未验证 |
| [test/test_nn.py](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/test/test_nn.py) | 未验证 | 未验证 | 未验证 | 未验证 |
| [test/test_tensorclass.py](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/test/test_tensorclass.py) | 未验证 | 未验证 | 未验证 | 未验证 |
| [test/test_tensordict.py](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/test/test_tensordict.py) | 未验证 | 未验证 | 未验证 | 未验证 |
| [test/test_utils.py](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/test/test_utils.py) | 未验证 | 未验证 | 未验证 | 未验证 |

## 官方示例

11 个具有执行入口的官方示例/教程脚本。依赖、资源和启动参数以固定原件为准；发现入口不代表已经运行成功。配置、辅助模块与普通文档不单列为验收项。

| 测试 / 示例及原始路径 | CPU | NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|---|---|
| [tutorials/sphinx_tuto/data_fashion.py](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/data_fashion.py) | 未验证 | 未验证 | 未验证 | 未验证 |
| [tutorials/sphinx_tuto/export.py](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/export.py) | 未验证 | 未验证 | 未验证 | 未验证 |
| [tutorials/sphinx_tuto/streamed_tensordict.py](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/streamed_tensordict.py) | 未验证 | 未验证 | 未验证 | 未验证 |
| [tutorials/sphinx_tuto/tensorclass_fashion.py](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/tensorclass_fashion.py) | 未验证 | 未验证 | 未验证 | 未验证 |
| [tutorials/sphinx_tuto/tensorclass_imagenet.py](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/tensorclass_imagenet.py) | 未验证 | 未验证 | 未验证 | 未验证 |
| [tutorials/sphinx_tuto/tensordict_keys.py](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/tensordict_keys.py) | 未验证 | 未验证 | 未验证 | 未验证 |
| [tutorials/sphinx_tuto/tensordict_memory.py](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/tensordict_memory.py) | 未验证 | 未验证 | 未验证 | 未验证 |
| [tutorials/sphinx_tuto/tensordict_module.py](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/tensordict_module.py) | 未验证 | 未验证 | 未验证 | 未验证 |
| [tutorials/sphinx_tuto/tensordict_preallocation.py](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/tensordict_preallocation.py) | 未验证 | 未验证 | 未验证 | 未验证 |
| [tutorials/sphinx_tuto/tensordict_shapes.py](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/tensordict_shapes.py) | 未验证 | 未验证 | 未验证 | 未验证 |
| [tutorials/sphinx_tuto/tensordict_slicing.py](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/tensordict_slicing.py) | 未验证 | 未验证 | 未验证 | 未验证 |

本仓 adapter/工具契约与证据字段保留在[维护记录](../support/README.md)，不据此提升官方测试或示例的支持状态。

[Testing / 测试](testing.md) · [Official guides / 官方教程](upstream-guide.md) · [Benchmarks / 测速](benchmarks.md)
