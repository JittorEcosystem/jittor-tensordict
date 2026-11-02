# 功能与芯片支持

[中文](support.md) · [English](support.en.md)

## 单测与当前验收

主机契约：148 通过、5 跳过；没有张量/设备执行。缺少外部独立 oracle bootstrap 的项目保持明确跳过。

已记录 Jittor 官方测试运行：0 份；完整通过的节点/硬件组合：0 个。这是执行记录，不自动等于数值验收；原生 PyTorch 烟测和历史运行不计入当前 Jittor 运行。

[测试范围与复现命令](testing.md) · `python tools/run_host_tests.py`

### Adapter 与工具契约

以下保留已有本仓检查，不代表上游功能全集。fixture 通过不能提升完整工作流的支持状态。

| 能力 | 主机证据 | CPU | NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|---|---|---|
| 私有叶节点注册与校验 | 受控 fixture 契约通过 | 待验收 | 待验收 | 待验收 | 待验收 |
| 公开 nested API 重建打包张量 | 受控 fixture 契约通过 | 待验收 | 待验收 | 待验收 | 待验收 |
| 固定源码的合并存储传输 | 受控 fixture 契约通过 | 待验收 | 待验收 | 待验收 | 待验收 |
| 轴 2 position_ids 传输 | 受控 fixture 契约通过 | 待验收 | 待验收 | 待验收 | 待验收 |
| 批次索引与复制 | 工具负向测试；数值待验收 | 待验收 | 待验收 | 待验收 | 待验收 |
| 字段选择与复制 | 工具负向测试；数值待验收 | 待验收 | 待验收 | 待验收 | 待验收 |
| 两个 batch 堆叠 | 工具负向测试；数值待验收 | 待验收 | 待验收 | 待验收 | 待验收 |
| 精选官方容器与工具测试 | 工具负向测试；数值待验收 | 待验收 | 待验收 | 待验收 | 待验收 |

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

## 官方能力范围

固定上游：[TensorDict 0.10.0 @ c34264a58b12](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/README.md)。

按固定源码展开 12 类、142 个能力条目。公开 API、容器操作与可选教程分开列出，存在交叉；条目数不是支持率，也不表示任意组合均可运行。

每行链接到固定版本的官方实现、配置、示例或指南。可选指南和 prototype 模块保留其可选/原型性质。“待验收”表示尚无 Jittor 验收证据，不表示上游没有该能力。

这是从官方入口发现的验收清单，不是所有行为的完整规格。具体 shape、嵌套布局、dtype、存储后端、worker 进程和硬件组合仍需分别验收。配置、源码模块和测试文件的完整发现目录见[上游指南](upstream-guide.md)。

### 容器与结构转换

| 能力 / 官方依据 | CPU | NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|---|---|
| [LazyStackedTensorDict：惰性堆叠容器](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/_lazy.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [TensorDict：具名张量批次容器](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/_td.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [TensorDictBase：容器公共接口](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/base.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [UnbatchedTensor：非批次张量包装](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/_unbatched.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [from_any：容器与结构转换公开接口](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/base.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [from_dict：容器与结构转换公开接口](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/base.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [from_namedtuple：容器与结构转换公开接口](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/base.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [from_pytree：容器与结构转换公开接口](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/_td.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [from_struct_array：容器与结构转换公开接口](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/base.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [from_tuple：容器与结构转换公开接口](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/base.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [fromkeys：容器与结构转换公开接口](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/_td.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [is_batchedtensor：容器与结构转换公开接口](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/utils.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [is_tensor_collection：容器与结构转换公开接口](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/_td.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [make_tensordict：容器与结构转换公开接口](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/functional.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [make_tensordict：容器与结构转换公开接口](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/common.py) | 待验收 | 待验收 | 待验收 | 待验收 |

### 键、索引与字段操作

| 能力 / 官方依据 | CPU | NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|---|---|
| [NestedKey：嵌套键类型](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/_nestedkey.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [get_defaults_to_none：键、索引与字段操作公开接口](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/base.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [parse_tensor_dict_string：键、索引与字段操作公开接口](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/utils.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [set_get_defaults_to_none：键、索引与字段操作公开接口](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/base.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [unravel_key：键、索引与字段操作公开接口](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/utils.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [unravel_key_list：键、索引与字段操作公开接口](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/utils.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [切片、布尔/高级索引及批次写入](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/_td.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/tensordict_slicing.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [字段选择、排除、重命名与更新](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/base.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/tensordict_keys.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [嵌套键访问与键展开/还原](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/_nestedkey.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/base.py) | 待验收 | 待验收 | 待验收 | 待验收 |

### 形状与批次操作

| 能力 / 官方依据 | CPU | NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|---|---|
| [cat：形状与批次操作公开接口](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/_td.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [dense_stack_tds：形状与批次操作公开接口](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/functional.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [lazy_legacy：形状与批次操作公开接口](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/utils.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [lazy_stack：形状与批次操作公开接口](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/_td.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [list_to_stack：形状与批次操作公开接口](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/utils.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [maybe_dense_stack：形状与批次操作公开接口](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/_td.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [merge_tensordicts：形状与批次操作公开接口](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/functional.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [pad：形状与批次操作公开接口](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/functional.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [pad_sequence：形状与批次操作公开接口](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/functional.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [set_lazy_legacy：形状与批次操作公开接口](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/utils.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [set_list_to_stack：形状与批次操作公开接口](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/utils.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [stack：形状与批次操作公开接口](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/_td.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [permute/transpose/squeeze/unsqueeze/expand](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/base.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [split/chunk/unbind/gather](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/base.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [batch_size 与叶张量形状约束](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/base.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/tensordict_shapes.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [reshape/view/flatten/unflatten](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/base.py) | 待验收 | 待验收 | 待验收 | 待验收 |

### 嵌套数据与 tensorclass

| 能力 / 官方依据 | CPU | NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|---|---|
| [MetaData：嵌套数据与 tensorclass公开接口](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/tensorclass.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [NonTensorData：嵌套数据与 tensorclass公开接口](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/tensorclass.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [NonTensorDataBase：嵌套数据与 tensorclass公开接口](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/tensorclass.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [NonTensorStack：嵌套数据与 tensorclass公开接口](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/tensorclass.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [TensorClass：类型化张量数据类](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/tensorclass.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [capture_non_tensor_stack：嵌套数据与 tensorclass公开接口](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/utils.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [default_is_leaf：嵌套数据与 tensorclass公开接口](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/base.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [from_dataclass：嵌套数据与 tensorclass公开接口](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/tensorclass.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [is_leaf_nontensor：嵌套数据与 tensorclass公开接口](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/base.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [is_non_tensor：嵌套数据与 tensorclass公开接口](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/utils.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [is_tensorclass：嵌套数据与 tensorclass公开接口](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/utils.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [set_capture_non_tensor_stack：嵌套数据与 tensorclass公开接口](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/utils.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [tensorclass：张量数据类装饰器](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/tensorclass.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [嵌套与不等长叶数据、padding 转换](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/_lazy.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/base.py) / [3](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/test/test_tensordict.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [tensorclass 字段、索引与张量操作](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/tensorclass.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/test/test_tensorclass.py) | 待验收 | 待验收 | 待验收 | 待验收 |

### 逐叶张量操作与数值工具

| 能力 / 官方依据 | CPU | NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|---|---|
| [assert_allclose_td：逐叶张量操作与数值工具公开接口](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/utils.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [assert_close：逐叶张量操作与数值工具公开接口](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/utils.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [逐叶 apply/map 与复制](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/base.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [逐叶算术、归约与梯度接口](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/_reductions.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/_torch_func.py) / [3](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/test/test_tensordict.py) | 待验收 | 待验收 | 待验收 | 待验收 |

### 神经网络模块与参数管理

| 能力 / 官方依据 | CPU | NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|---|---|
| [TensorDictParams：参数与 buffer 容器](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/__init__.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [as_tensordict_module：神经网络模块与参数管理公开接口](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/__init__.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [from_module：神经网络模块与参数管理公开接口](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/_td.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [from_modules：神经网络模块与参数管理公开接口](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/_td.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [EnsembleModule：神经网络模块与参数管理公开接口](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/ensemble.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [TensorDictModule：按输入/输出键包装模块](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/common.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [TensorDictModuleBase：神经网络模块与参数管理公开接口](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/common.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [TensorDictModuleWrapper：神经网络模块与参数管理公开接口](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/common.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [TensorDictParams：参数与 buffer 容器](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/params.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [TensorDictSequential：按键串联模块](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/sequence.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [WrapModule：神经网络模块与参数管理公开接口](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/common.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [as_tensordict_module：神经网络模块与参数管理公开接口](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/__init__.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [dispatch：神经网络模块与参数管理公开接口](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/common.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [get_functional：神经网络模块与参数管理公开接口](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/functional_modules.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [is_functional：神经网络模块与参数管理公开接口](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/functional_modules.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [make_functional：神经网络模块与参数管理公开接口](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/functional_modules.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [repopulate_module：神经网络模块与参数管理公开接口](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/functional_modules.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [set_skip_existing：神经网络模块与参数管理公开接口](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/utils.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [skip_existing：神经网络模块与参数管理公开接口](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/utils.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [CUDA 图执行实现](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/cudagraphs.py) | 待验收 | 待验收 | 待验收 | 待验收 |

### 概率模块与分布

| 能力 / 官方依据 | CPU | NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|---|---|
| [AddStateIndependentNormalScale：概率模块与分布公开接口](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/distributions/__init__.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [CompositeDistribution：复合概率分布](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/distributions/__init__.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [InteractionType：概率模块与分布公开接口](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/probabilistic.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [NormalParamExtractor：概率模块与分布公开接口](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/distributions/__init__.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [OneHotCategorical：概率模块与分布公开接口](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/distributions/__init__.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [ProbabilisticTensorDictModule：概率采样模块](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/probabilistic.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [ProbabilisticTensorDictSequential：概率模块与分布公开接口](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/probabilistic.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [TruncatedNormal：概率模块与分布公开接口](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/distributions/__init__.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [add_custom_mapping：概率模块与分布公开接口](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/utils.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [biased_softplus：概率模块与分布公开接口](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/utils.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [composite_lp_aggregate：概率模块与分布公开接口](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/__init__.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [inv_softplus：概率模块与分布公开接口](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/utils.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [mappings：概率模块与分布公开接口](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/utils.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [rand_one_hot：概率模块与分布公开接口](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/distributions/__init__.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [set_composite_lp_aggregate：概率模块与分布公开接口](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/__init__.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [set_interaction_type：概率模块与分布公开接口](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/probabilistic.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [复合分布实现](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/distributions/composite.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [连续概率分布模块](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/distributions/continuous.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [离散概率分布模块](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/distributions/discrete.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [截断正态分布实现](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/distributions/truncated_normal.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [概率分布参数变换工具](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/distributions/utils.py) | 待验收 | 待验收 | 待验收 | 待验收 |

### 存储、memmap 与序列化

| 能力 / 官方依据 | CPU | NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|---|---|
| [MemoryMappedTensor：磁盘映射张量](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/memmap.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [PersistentTensorDict：持久化容器](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/persistent.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [from_consolidated：存储、memmap 与序列化公开接口](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/_td.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [from_h5：存储、memmap 与序列化公开接口](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/base.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [load：存储、memmap 与序列化公开接口](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/_td.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [load_memmap：存储、memmap 与序列化公开接口](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/_td.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [memmap：存储、memmap 与序列化公开接口](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/_td.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [save：存储、memmap 与序列化公开接口](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/__init__.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/_td.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [合并存储与重建](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/_td.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/base.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [HDF5 持久化读写](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/persistent.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/test/test_h5.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [结构锁定、原位更新与预分配](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/base.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/tensordict_preallocation.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [序列化及跨进程重建](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/_reductions.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/test/test_tensordict.py) | 待验收 | 待验收 | 待验收 | 待验收 |

### 设备与分布式传输

| 能力 / 官方依据 | CPU | NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|---|---|
| [设备/dtype 转换与 pinned memory](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/benchmarks/common/h2d_test.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/base.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [分布式 send/recv/gather 与异步传输](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/docs/source/distributed.rst) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/base.py) / [3](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/test/test_distributed.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [共享内存与多进程数据交换](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/base.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/test/test_distributed.py) | 待验收 | 待验收 | 待验收 | 待验收 |

### 函数变换、编译与图执行

| 能力 / 官方依据 | CPU | NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|---|---|
| [CudaGraphModule：CUDA 图模块入口](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/__init__.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [FX 图优化原型入口](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/prototype/fx.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/test/test_fx.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [PyTree 注册与结构转换](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/benchmarks/common/pytree_benchmarks_test.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/_pytree.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [torch.compile 兼容入口](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/benchmarks/compile/compile_td_test.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/test/test_compile.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [vmap/functorch 与函数式模块](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/nn/functional_modules.py) [2](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/test/test_functorch.py) | 待验收 | 待验收 | 待验收 | 待验收 |

### 其它公开 API 与新增模块入口

| 能力 / 官方依据 | CPU | NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|---|---|
| [容器上下文管理机制](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/_contextlib.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [数据集互操作入口](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/_datasets.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [张量集合公共协议](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/_tensorcollection.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [TensorDict 兼容导入入口](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tensordict/tensordict.py) | 待验收 | 待验收 | 待验收 | 待验收 |

### 官方教程与可选功能指南

| 能力 / 官方依据 | CPU | NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|---|---|
| [分布式传输（官方指南/示例）](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/docs/source/distributed.rst) | 待验收 | 待验收 | 待验收 | 待验收 |
| [FX 原型（官方指南/示例）](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/docs/source/fx.rst) | 待验收 | 待验收 | 待验收 | 待验收 |
| [容器操作概览（官方指南/示例）](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/docs/source/overview.rst) | 待验收 | 待验收 | 待验收 | 待验收 |
| [神经网络参考 API（官方指南/示例）](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/docs/source/reference/nn.rst) | 待验收 | 待验收 | 待验收 | 待验收 |
| [tensorclass 参考 API（官方指南/示例）](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/docs/source/reference/tc.rst) | 待验收 | 待验收 | 待验收 | 待验收 |
| [容器参考 API（官方指南/示例）](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/docs/source/reference/td.rst) | 待验收 | 待验收 | 待验收 | 待验收 |
| [保存与读取（官方指南/示例）](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/docs/source/saving.rst) | 待验收 | 待验收 | 待验收 | 待验收 |
| [Fashion 数据加载（官方指南/示例）](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/data_fashion.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [模型导出示例（官方指南/示例）](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/export.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [流式 TensorDict 示例（官方指南/示例）](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/streamed_tensordict.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [tensorclass Fashion 示例（官方指南/示例）](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/tensorclass_fashion.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [tensorclass ImageNet 示例（官方指南/示例）](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/tensorclass_imagenet.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [键与嵌套结构（官方指南/示例）](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/tensordict_keys.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [内存管理（官方指南/示例）](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/tensordict_memory.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [键驱动神经网络（官方指南/示例）](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/tensordict_module.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [预分配与原位数据写入（官方指南/示例）](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/tensordict_preallocation.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [shape 与 batch 语义（官方指南/示例）](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/tensordict_shapes.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [切片与索引（官方指南/示例）](https://github.com/pytorch/tensordict/blob/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials/sphinx_tuto/tensordict_slicing.py) | 待验收 | 待验收 | 待验收 | 待验收 |


每个已验收单元格都要求框架/集成/上游源码匹配、真实平台、零 fallback 增量、每个要求节点完整通过，以及独立 PyTorch 对照和数值断言审查。单卡结论不能扩展为整个芯片家族。

[Testing / 测试](testing.md) · [Capability discovery / 能力目录](upstream-guide.md) · [Benchmarks / 测速](benchmarks.md)

先更新范围和真实证据，再执行 `python tools/support_matrix.py --update`。主机通过不自动提升设备状态；字段格式见 support 记录说明。
