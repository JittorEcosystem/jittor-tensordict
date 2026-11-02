# 功能与芯片支持

[中文](support.md) · [English](support.en.md)

## 单测与当前验收

已记录 Jittor 官方测试运行：0 份；完整通过的节点/硬件组合：0 个。这是执行记录，不自动等于数值验收；原生 PyTorch 烟测和历史运行不计入当前 Jittor 运行。

[测试范围与复现命令](testing.md) · `python tools/run_host_tests.py`

本仓主机契约测试：163 通过、5 跳过；不代表张量或设备执行。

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

## 测试与示例

单测汇总为一行，示例按上游任务目录聚合，在同一表内列出大项。发现入口不代表运行验收。

| 测试 / 示例 | CPU | NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|---|---|
| [单测](testing.md) | 未验证 | 未验证 | 未验证 | 未验证 |
| [data_fashion](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/data_fashion.py) | 未验证 | 未验证 | 未验证 | 未验证 |
| [export](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/export.py) | 未验证 | 未验证 | 未验证 | 未验证 |
| [streamed_tensordict](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/streamed_tensordict.py) | 未验证 | 未验证 | 未验证 | 未验证 |
| [tensorclass_fashion](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/tensorclass_fashion.py) | 未验证 | 未验证 | 未验证 | 未验证 |
| [tensorclass_imagenet](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/tensorclass_imagenet.py) | 未验证 | 未验证 | 未验证 | 未验证 |
| [tensordict_keys](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/tensordict_keys.py) | 未验证 | 未验证 | 未验证 | 未验证 |
| [tensordict_memory](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/tensordict_memory.py) | 未验证 | 未验证 | 未验证 | 未验证 |
| [tensordict_module](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/tensordict_module.py) | 未验证 | 未验证 | 未验证 | 未验证 |
| [tensordict_preallocation](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/tensordict_preallocation.py) | 未验证 | 未验证 | 未验证 | 未验证 |
| [tensordict_shapes](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/tensordict_shapes.py) | 未验证 | 未验证 | 未验证 | 未验证 |
| [tensordict_slicing](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/tensordict_slicing.py) | 未验证 | 未验证 | 未验证 | 未验证 |

示例任务行链接到固定版本的上游目录。没有独立任务目录的平铺教程保留为各自主题。脚本身份、证据与限制保留在[测试记录](testing.md)中；某个变体通过不代表该任务下全部脚本、模型或硬件组合通过。

每个任务先选择可运行的代表配置，记录脚本、checkpoint/模型规模、dtype、device、容差与目标验收等级，再与同配置的独立原生参考对拍。验收不要求跑完目录内所有脚本；未选变体或硬件无法运行的大模型保持未验证，不算失败。“部分”表示覆盖范围有限，不表示已验收的代表配置失败。


单测证据只覆盖已记录的节点与硬件。已验收子集在此汇总为“部分”，即使每个模块都有少量证据，也不能推导整套单测通过；完整验收需要完整收集与执行证据。模块/节点映射及限制见测试页入口。主机契约与原生 PyTorch 运行不会提升此行状态。

本仓 adapter/工具契约与证据字段保留在[维护记录](../support/README.md)，不据此提升官方测试或示例的支持状态。

[Testing / 测试](testing.md) · [Official guides / 官方教程](upstream-guide.md) · [Benchmarks / 测速](benchmarks.md)
