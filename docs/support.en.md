# Feature and hardware support

[中文](support.md) · [English](support.en.md)

This is the sole support matrix, generated from scope and evidence. Official capability discovery is not acceptance or a support-rate denominator.

Host contracts: 128 passed, 5 skipped; no tensor/device execution. Missing external oracle bootstrap remains an explicit skip.

| Capability | Host evidence | CPU | NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|---|---|---|
| Private accepted-leaf registry and validators | fixture_subset_passed | unverified | unverified | unverified | unverified |
| Detached packed reconstruction via public nested API | fixture_subset_passed | unverified | unverified | unverified | unverified |
| Source-pinned pickle transport preserving storage metadata | fixture_subset_passed | unverified | unverified | unverified | unverified |
| Opt-in verl position_ids reconstruction at axis2 | fixture_subset_passed | unverified | unverified | unverified | unverified |
| Batch indexing and clone microbenchmark | tool_negative_controls_only; numerical execution unverified | unverified | unverified | unverified | unverified |
| Field selection and clone microbenchmark | tool_negative_controls_only; numerical execution unverified | unverified | unverified | unverified | unverified |
| Stack two batches microbenchmark | tool_negative_controls_only; numerical execution unverified | unverified | unverified | unverified | unverified |
| Selected official container/utility tests | tool_negative_controls_only; numerical execution unverified | unverified | unverified | unverified | unverified |

Each accepted cell requires matching framework/integration/upstream identity, physical platform, zero fallback delta, full successful lifecycle of every required node and a separate PyTorch oracle with reviewed numerical assertions. Hardware-specific exceptions remain scoped.

[Testing / 测试](testing.en.md) · [Capability discovery / 能力目录](upstream-guide.en.md) · [Benchmarks / 测速](benchmarks.en.md)

Update scope and actual evidence, then run `python tools/support_matrix.py --update`. Host tests never automatically grant device support. See the support record schema.
