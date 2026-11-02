# 功能与芯片支持

[English](support.en.md) · [首页](../README.md)

host fixture 契约仅执行 Python 控制流，不做张量计算，因此不授予 CPU、CUDA、ROCm 或昇腾支持。当前数量和限制记录在[测试结果](../support/results.json)。

| 场景 | host 覆盖 | CPU | CUDA | ROCm | 昇腾 |
|---|---|---|---|---|---|
| Private accepted-leaf registry and validators | fixture 契约 | 未验证 | 未验证 | 未验证 | 未验证 |
| Detached packed reconstruction via public nested API | fixture 契约 | 未验证 | 未验证 | 未验证 | 未验证 |
| Source-pinned pickle transport preserving storage metadata | fixture 契约 | 未验证 | 未验证 | 未验证 | 未验证 |
| Opt-in verl position_ids reconstruction at axis2 | fixture 契约 | 未验证 | 未验证 | 未验证 | 未验证 |

每项设备声明都需要确切的上游、框架、插件提交，硬件、模型与精度，真实执行的测试及独立参考。缺硬件时保持未验证。可选外部 oracle bootstrap 不随本仓发行，显式提供前相关测试保持可见跳过。目前不声明完整 PPO/GRPO、模型训练、多卡扩展或速度支持。
