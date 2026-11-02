# Feature and hardware support

[中文](support.md) · [README](../README.en.md)

Host fixture contracts exercise Python control flow without tensor computation. They do not grant CPU, CUDA, ROCm or Ascend support. Current counts and limitations are maintained in [results](../support/results.json).

| Scenario | Host coverage | CPU | CUDA | ROCm | Ascend |
|---|---|---|---|---|---|
| Private accepted-leaf registry and validators | Fixture contracts | Unverified | Unverified | Unverified | Unverified |
| Detached packed reconstruction via public nested API | Fixture contracts | Unverified | Unverified | Unverified | Unverified |
| Source-pinned pickle transport preserving storage metadata | Fixture contracts | Unverified | Unverified | Unverified | Unverified |
| Opt-in verl position_ids reconstruction at axis2 | Fixture contracts | Unverified | Unverified | Unverified | Unverified |

Every device claim requires exact upstream/framework/plugin commits, hardware, model/dtype, real executed tests and an independent reference. Missing hardware stays unverified. The optional external oracle bootstrap is not bundled: its checks remain visible skips until explicitly supplied. No complete PPO/GRPO, model training, distributed scaling or speed claim is made.
