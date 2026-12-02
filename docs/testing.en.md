# Tests and acceptance

[中文](testing.md) · [README](../README.en.md)

Host tests are in `tests/`; official tests are in `upstream/snapshot/`. CI runs host tests and packaging checks. Device acceptance uses separate runtime environments.

```bash
python tools/run_host_tests.py
python tools/upstream_inventory.py
python tools/check_support.py
python tools/run_upstream_tests.py --backend jittor --device cpu --suite utilities --output "$STATE/official-jittor.json"
# In an independent PyTorch environment:
python tools/run_upstream_tests.py --backend torch --device cpu --suite utilities --output "$STATE/official-torch.json"
```

`support/upstream-suites.json` defines selected file subsets; repeated `--node` selects exact official files/nodes. The runner uses official conftest and validates test paths, framework identity, devices and fallback. Maintainers configure third-party pytest plugin dependencies and activation explicitly.

Execution records include collected nodes, setup/call/teardown, skips, xfails, errors and versions. Acceptance requires all three phases to pass for every selected node, with device placement and fallback records for each tested node and worker, plus independent PyTorch numerical comparisons.

5 current tests remain skipped because the independent oracle bootstrap is unavailable. Set `JITTOR_VERL_ORACLE_BOOTSTRAP` to a reviewed external bootstrap for acceptance. TensorDict's CUDA rebuild test requires explicit `--runtime`. Bounded official runtime evidence on pinned commit `062d595e` is recorded for CPU and NVIDIA / CUDA (RTX 4090); Ascend (910B3) retains prior `0a23c241` records pending re-verification and ROCm remains pending.

Three TensorDict CUDA regressions live in `tests/test_dense_cuda.py`. Run explicitly with `JITTOR_TORCH_SHIM=1 python -m pytest --runtime tests/test_dense_cuda.py`. Missing CUDA or dependencies fail.

The support page aggregates official tests into the **Unit tests** row. Full module paths, per-device status, node mappings and limitations remain in [`scope.json` → `upstream_features` with `group=tests`](../support/scope.json); execution evidence remains in [`results.json` → `runtime_runs`](../support/results.json). Use `--node` to select a module or parameterized node.

TensorDict tutorials appear as individual topics from `tutorials/sphinx_tuto/`, such as `tensordict_memory` and `tensorclass_fashion`, with links to pinned scripts. Script identities and evidence remain in `scope.json.upstream_features` where `group=examples`.

Select a representative script/configuration suitable for the target hardware. Record the script, model/checkpoint revision and size, dtype, device, numerical tolerances and target level (L1–L4), then compare with an independent native PyTorch reference using the same configuration. Acceptance covers the selected configuration; other configurations remain unverified. Container tutorials record data shapes and operation scope, with model checkpoint marked not applicable.

## Complete fixed component protocol

The component protocol covers:
indexing, boolean masks, lazy_stack and Linear: 29 tensor comparisons across base, seed-7 perturbation and three SGD steps, in 6 independent workers.

```bash
python tools/provision_component.py --state-root "$STATE/component" \
  --jittor-source "$JITTOR_SOURCE" --run
```

The provisioner pins official upstream Git and wheel identities, creates separate
candidate/oracle environments, resolves and saves their package locks, and runs
`tools/run_component_gate.py`. It preserves fixed weights, full output and
parameter/input gradient checks, actual device observations, zero fallback,
source hashes, independent binary PyTorch identity and the TensorDict training
trajectory. Output must be outside both checkouts. The explicit Jittor source is
the framework under test. Both source checkouts must be clean and committed. `--source-cache` accepts an exact clean
upstream checkout for offline Git reuse; package provisioning still needs the
package indexes. Runtime measurement is offline.

For already provisioned CPU/CUDA interpreters:

```bash
python tools/run_component_gate.py --jittor-source "$JITTOR_SOURCE" \
  --candidate-python "$CANDIDATE_PYTHON" --oracle-python "$ORACLE_PYTHON" \
  --device cpu --checkout "$UPSTREAM_SOURCE" --wheel "$UPSTREAM_WHEEL" \
  --output "$STATE/evidence" --cache-root "$STATE/benchmark-cache"
```

The scheduled/manual `component.yml` workflow runs CPU acceptance. CUDA requires
one explicitly allocated device and a matching CUDA oracle. ROCm/NPU are not
accepted by this protocol yet. Update support evidence after the complete protocol succeeds.

### Revalidate retained component evidence

Use clean checkouts at the original integration and core commits. Retain raw arrays/JSON, the fixed upstream checkout and wheel, and the actual installed prefixes of both interpreters:

```bash
python tools/protocol/collect_component_scorecard.py --jittor-source "$JITTOR_SOURCE" \
  --upstream "tensordict=$UPSTREAM" --wheel "tensordict=$WHEEL" \
  --run "tensordict=$MEASUREMENTS" --platform "cpu=$PLATFORM_JSON" \
  --baseline "$INTEGRATION_SHA" --report docs/testing.en.md \
  --command "$ORIGINAL_COMMAND" --output "$STATE/revalidated.json"
```

The command rechecks source identity, raw numerical fields, every phase and independent processes. Missing files, duplicate inputs, wrong commits and corrupt data fail; existing output is never overwritten. Acceptance covers only this repository's fixed component. `evidence.gate.entrypoint` / `case` / `device` identify the actual launcher and scenario; official pytest nodes are recorded by the test runner.

<a id="acceptance-criteria"></a>

## Acceptance criteria

**Unverified** means matching evidence is missing or insufficient. Record the tested configuration and results at the applicable level below.

| Level | Required evidence |
|---|---|
| L1: runs | The real official API completes the selected operation and returns the expected structure. |
| L2: numerical parity | Independent native PyTorch environment; same upstream version, checkpoint, all parameters and buffers, inputs, seed, dtype and device. Compare outputs/logits/loss and every relevant input and parameter gradient, including None/zero/NaN/Inf masks. Declare dtype-specific atol/rtol before execution. |
| L3: training/state parity | Multiple steps: loss, parameters and optimizer-state trajectories; checkpoint save/restore where claimed. |
| L4: performance acceptance | Synchronize execution, use realistic declared sizes, compare speed and peak memory against an independent baseline with a declared acceptance threshold. |

Every applicable level records actual tensor placement and zero fallback for each tested node and worker. CPU, CUDA, ROCm and Ascend results are independent; record the board, dtype and model for each. Inference or non-differentiable features may mark backward not applicable only with a specific reason.

Status meanings: **supported** is bounded by linked evidence; **partial** has explicit limits; **unsupported** requires a known incompatibility; **blocked** records a pending prerequisite or unresolved issue; **not applicable** requires a reason.

For TensorDict, compare keys, shapes, dtypes, values, aliases/mutations and relevant container state. Storage/memmap/serialization claims require persistence and reload checks. Differentiable operations require gradient parity.

Current execution summaries live in [validation records](validation.en.md#execution-results). The [support table](support.en.md) contains task-level status links only.
