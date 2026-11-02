# 测试与验收

[English](testing.en.md) · [README](../README.md)

分三层维护：`tests/` 是不启动 JIT 的 adapter 契约与工具负向测试；`upstream/snapshot/` 是未修改的官方测试；完整任务和多芯片验收需要独立设备环境。默认 CI 只运行第一层和打包检查。

```bash
python tools/run_host_tests.py
python tools/upstream_inventory.py
python tools/check_support.py
python tools/run_upstream_tests.py --backend jittor --device cpu --suite utilities --output "$STATE/official-jittor.json"
# In an independent PyTorch environment:
python tools/run_upstream_tests.py --backend torch --device cpu --suite utilities --output "$STATE/official-torch.json"
```

`--suite` 的定义在 `support/upstream-suites.json`；也可重复 `--node` 指定官方文件或节点。运行器隔离本仓库 pytest 配置，保留官方 conftest，拒绝路径越界、backend 身份错误、设备探针错误及 Jittor CPU 回退。禁用自动加载外部 pytest 插件；需要插件的官方测试必须明确维护 runner 依赖与启用策略。任何依赖缺失和收集失败必须修复或记录，不能作为通过。

结果记录收集节点、setup/call/teardown、skip、xfail、错误和版本。exit 0 但没有真正 call passed 时仍失败。设备探针和主进程 fallback 监控不能证明每个参数化测试或分布式子进程的设备；逐项提升支持时需检查每个要求节点的真实 call 通过、无 setup/teardown 失败、独立 PyTorch 数值对照及相应硬件证据。

当前 5 项仍因独立 oracle bootstrap 缺失而跳过，设置 `JITTOR_VERL_ORACLE_BOOTSTRAP` 指向经过审查的外部 bootstrap 才能补验；不能删除 skip 或算作通过。TensorDict CUDA 重建测试以 `--runtime` 显式启用。CPU/CUDA 执行器已提供，但未运行；ROCm/Ascend 仅列待验收，不提供伪装 CUDA 的执行入口。

主仓迁入的三项 TensorDict CUDA 回归位于 `tests/test_dense_cuda.py`，用 `JITTOR_TORCH_SHIM=1 python -m pytest --runtime tests/test_dense_cuda.py` 显式执行。缺少 CUDA 或依赖会失败；迁移本身不代表新增硬件验收。

支持页将官方测试汇总为一行 **单测**。完整模块路径、逐设备状态、节点映射与限制保留在 [`scope.json` 的 `upstream_features`（`group=tests`）](../support/scope.json)，执行证据保留在 [`results.json` 的 `runtime_runs`](../support/results.json)。可用 `--node` 选择模块或参数化节点；模块内有已验收节点不代表其完整收集范围均通过。

固定版本的 TensorDict 教程平铺在 `tutorials/sphinx_tuto/` 下，没有独立任务子目录。因此每篇教程保留各自主题（如 `tensordict_memory`、`tensorclass_fashion`）及固定脚本链接，不将无关主题全部合并成 Sphinx 目录一行。脚本身份与证据保留在 `scope.json.upstream_features` 的 `group=examples` 项中。

验收前为每个任务选择可运行的代表脚本/配置，记录脚本、模型/checkpoint 修订与规模、dtype、真实 device、数值容差和目标等级（L1–L4）；与同配置的独立原生 PyTorch 参考对拍，仅记录实测范围及相关输出/梯度/状态。无需跑完该目录所有脚本或模型变体；未选变体、现有硬件无法运行的模型（如 DeepSeek V4）保持未验证，不算失败。任务单元格标“部分”表示覆盖范围有限，不表示已验收代表配置失败，也不能外推到其它模型、脚本或芯片。纯容器教程无需模型 checkpoint：应明确注明不适用，并记录数据形状与操作范围。

主仓迁入的三项 TensorDict CUDA 回归位于 `tests/test_dense_cuda.py`，用 `JITTOR_TORCH_SHIM=1 python -m pytest --runtime tests/test_dense_cuda.py` 显式执行。缺少 CUDA 或依赖会失败；迁移本身不代表新增硬件验收。

## 完整固定组件协议

原 Jittor 主仓组件门禁现在由本仓独立维护：索引、布尔 mask、lazy_stack 和 Linear；base、seed-7 扰动及 3 步 SGD 共 29 个张量、6 个独立进程。
这些场景不能代表整库覆盖。

```bash
python tools/provision_component.py --state-root "$STATE/component" \
  --jittor-source "$JITTOR_SOURCE" --run
```

准备工具固定官方源码提交与 wheel 字节，创建独立 candidate/oracle 环境，解析并保存
依赖锁，再运行 `tools/run_component_gate.py`。协议保留固定权重、完整输出和参数/输入
梯度比较、实际设备观察、零 fallback、源码哈希、独立真实 PyTorch 二进制身份，以及
TensorDict 三步训练轨迹。产物必须位于两个仓库之外。显式 Jittor 源码是被测框架，
不加载主仓私有测试文件；两个源码仓库必须干净且已提交。`--source-cache` 可复用精确
匹配的干净上游 Git checkout；依赖准备仍需访问包索引，数值执行阶段离线。

已准备好的 CPU/CUDA 解释器可直接运行：

```bash
python tools/run_component_gate.py --jittor-source "$JITTOR_SOURCE" \
  --candidate-python "$CANDIDATE_PYTHON" --oracle-python "$ORACLE_PYTHON" \
  --device cpu --checkout "$UPSTREAM_SOURCE" --wheel "$UPSTREAM_WHEEL" \
  --output "$STATE/evidence" --cache-root "$STATE/benchmark-cache"
```

`component.yml` 定时/手工工作流执行 CPU 验收。CUDA 要求明确分配一张卡并使用匹配的
CUDA oracle；该协议尚不接受 ROCm/NPU。主机测试只证明错误证据会被拒绝，不能证明
数值或设备支持。迁移不会把旧记录改成新验收；完整协议实际通过后再更新支持证据。

验收前为每个任务选择可运行的代表脚本/配置，记录脚本、模型/checkpoint 修订与规模、dtype、真实 device、数值容差和目标等级（L1–L4）；与同配置的独立原生 PyTorch 参考对拍，仅记录实测范围及相关输出/梯度/状态。无需跑完该目录所有脚本或模型变体；未选变体、现有硬件无法运行的模型（如 DeepSeek V4）保持未验证，不算失败。任务单元格标“部分”表示覆盖范围有限，不表示已验收代表配置失败，也不能外推到其它模型、脚本或芯片。纯容器教程无需模型 checkpoint：应明确注明不适用，并记录数据形状与操作范围。

### 重新核验已保存的组件证据

在原始集成与核心提交的干净 checkout 中，保留原始数组、JSON、固定上游 checkout、wheel 与两个解释器的实际安装目录：

```bash
python tools/protocol/collect_component_scorecard.py --jittor-source "$JITTOR_SOURCE" \
  --upstream "tensordict=$UPSTREAM" --wheel "tensordict=$WHEEL" \
  --run "tensordict=$MEASUREMENTS" --platform "cpu=$PLATFORM_JSON" \
  --baseline "$INTEGRATION_SHA" --report docs/testing.md \
  --command "$ORIGINAL_COMMAND" --output "$STATE/revalidated.json"
```

该入口重新校验来源、原始数值、完整阶段与独立进程；缺文件、重复输入、错误提交或损坏数据均失败，且不覆盖旧输出。结果只接受本仓固定组件，使用真实的 `evidence.gate.entrypoint` / `case` / `device` 标识，不是官方 pytest 节点，也不自动升级支持表。

<a id="acceptance-criteria"></a>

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


当前执行摘要见[验证记录](validation.md#execution-results)；[支持表](support.md)只保留任务级状态入口。
