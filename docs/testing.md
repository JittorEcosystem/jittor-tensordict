# 测试与验收

[English](testing.en.md) · [README](../README.md)

主机测试位于 `tests/`，官方测试位于 `upstream/snapshot/`。CI 执行主机测试和打包检查；设备验收使用独立运行环境。

```bash
python tools/run_host_tests.py
python tools/upstream_inventory.py
python tools/check_support.py
python tools/run_upstream_tests.py --backend jittor --device cpu --suite utilities --output "$STATE/official-jittor.json"
# In an independent PyTorch environment:
python tools/run_upstream_tests.py --backend torch --device cpu --suite utilities --output "$STATE/official-torch.json"
```

`--suite` 的定义在 `support/upstream-suites.json`；也可重复 `--node` 指定官方文件或节点。运行器使用官方 conftest，校验测试路径、backend 身份、设备与 fallback。外部 pytest 插件由维护者显式配置依赖和启用方式。

结果记录收集节点、setup/call/teardown、skip、xfail、错误和版本。验收要求选定节点的三个阶段全部通过，并提供各测试节点与 worker 的设备位置、fallback 记录和独立 PyTorch 数值对照。

当前 5 项仍因独立 oracle bootstrap 缺失而跳过，设置 `JITTOR_VERL_ORACLE_BOOTSTRAP` 指向经过审查的外部 bootstrap 才能补验。TensorDict CUDA 重建测试以 `--runtime` 显式启用。已记录 CPU 与 NVIDIA / CUDA（RTX 4090）在固定提交 `062d595e` 上的部分官方运行证据；Ascend（910B3）保留旧提交 `0a23c241` 证据并待复验，ROCm 仍待验收。

三项 TensorDict CUDA 回归位于 `tests/test_dense_cuda.py`，用 `JITTOR_TORCH_SHIM=1 python -m pytest --runtime tests/test_dense_cuda.py` 显式执行。缺少 CUDA 或依赖会失败。

支持页将官方测试汇总为一行 **单测**。完整模块路径、逐设备状态、节点映射与限制保留在 [`scope.json` 的 `upstream_features`（`group=tests`）](../support/scope.json)，执行证据保留在 [`results.json` 的 `runtime_runs`](../support/results.json)。可用 `--node` 选择模块或参数化节点。

TensorDict 教程按 `tutorials/sphinx_tuto/` 中的主题分别列项，例如 `tensordict_memory` 和 `tensorclass_fashion`，链接到固定版本脚本。脚本身份与证据保留在 `scope.json.upstream_features` 的 `group=examples` 项中。

每个任务选择适配目标硬件的代表脚本/配置，记录脚本、模型/checkpoint 修订与规模、dtype、device、容差和目标等级（L1–L4），与同配置的独立原生 PyTorch 参考对拍。验收范围为选定配置；其余配置记为未验证。纯容器教程记录数据形状、操作范围，并将模型 checkpoint 标为不适用。

## 完整固定组件协议

组件协议覆盖：索引、布尔 mask、lazy_stack 和 Linear；base、seed-7 扰动及 3 步 SGD 共 29 个张量、6 个独立进程。

```bash
python tools/provision_component.py --state-root "$STATE/component" \
  --jittor-source "$JITTOR_SOURCE" --run
```

准备工具固定官方源码提交与 wheel 字节，创建独立 candidate/oracle 环境，解析并保存
依赖锁，再运行 `tools/run_component_gate.py`。协议保留固定权重、完整输出和参数/输入
梯度比较、实际设备观察、零 fallback、源码哈希、独立真实 PyTorch 二进制身份，以及
TensorDict 三步训练轨迹。产物必须位于两个仓库之外。显式 Jittor 源码是被测框架；
两个源码仓库必须干净且已提交。`--source-cache` 可复用精确
匹配的干净上游 Git checkout；依赖准备仍需访问包索引，数值执行阶段离线。

已准备好的 CPU/CUDA 解释器可直接运行：

```bash
python tools/run_component_gate.py --jittor-source "$JITTOR_SOURCE" \
  --candidate-python "$CANDIDATE_PYTHON" --oracle-python "$ORACLE_PYTHON" \
  --device cpu --checkout "$UPSTREAM_SOURCE" --wheel "$UPSTREAM_WHEEL" \
  --output "$STATE/evidence" --cache-root "$STATE/benchmark-cache"
```

`component.yml` 定时/手工工作流执行 CPU 验收。CUDA 要求明确分配一张卡并使用匹配的
CUDA oracle；该协议尚不接受 ROCm/NPU。完整协议通过后更新支持证据。

### 重新核验已保存的组件证据

在原始集成与核心提交的干净 checkout 中，保留原始数组、JSON、固定上游 checkout、wheel 与两个解释器的实际安装目录：

```bash
python tools/protocol/collect_component_scorecard.py --jittor-source "$JITTOR_SOURCE" \
  --upstream "tensordict=$UPSTREAM" --wheel "tensordict=$WHEEL" \
  --run "tensordict=$MEASUREMENTS" --platform "cpu=$PLATFORM_JSON" \
  --baseline "$INTEGRATION_SHA" --report docs/testing.md \
  --command "$ORIGINAL_COMMAND" --output "$STATE/revalidated.json"
```

该入口重新校验来源、原始数值、完整阶段与独立进程；缺文件、重复输入、错误提交或损坏数据均失败，且不覆盖旧输出。结果只接受本仓固定组件，使用真实的 `evidence.gate.entrypoint` / `case` / `device` 标识，官方 pytest 节点另由测试运行器记录。

<a id="acceptance-criteria"></a>

## 验收标准

**未验证**表示缺少匹配证据或验收深度不足。按下列等级记录实测配置与结果。

| 层次 | 所需证据 |
|---|---|
| L1：能运行 | 真实官方 API 完成指定操作并返回预期结构。 |
| L2：数值对齐 | 独立原生 PyTorch 环境；上游版本、checkpoint、全部参数与 buffers、输入、seed、dtype、device 一致。对比输出/logits/loss，以及所有相关输入梯度和参数梯度，包含 None/零/NaN/Inf 掩码。运行前声明各 dtype 的 atol/rtol。 |
| L3：训练/状态对齐 | 多步 loss、参数和优化器状态轨迹；声明 checkpoint 能力时还需保存与恢复验收。 |
| L4：性能验收 | 同步执行，使用明确的真实规模，与独立基线比较速度及峰值内存，并声明验收阈值。 |

每个适用层次都记录测试节点及 worker 的实际张量位置和零 fallback。CPU、CUDA、ROCm、Ascend 分别验收，记录各自的型号、dtype 和模型。推理或不可微功能的 backward 可标不适用，但必须说明具体原因。

状态含义：**已验收**受链接证据范围限制；**部分**必须说明限制；**不支持**需有已知不兼容依据；**阻塞**记录待满足的前置条件或待解决的问题；**不适用**必须说明原因。

TensorDict 应对比 keys、shape、dtype、值、别名/修改行为及相关容器状态；storage、memmap、序列化能力还需持久化和重新加载检查。可微操作还需梯度对齐。

当前执行摘要见[验证记录](validation.md#execution-results)；[支持表](support.md)只保留任务级状态入口。
