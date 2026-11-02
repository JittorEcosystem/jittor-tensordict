# Tests and acceptance

[中文](testing.md) · [README](../README.en.md)

Three layers: `tests/` contains adapter contracts and tool negative controls without JIT; `upstream/snapshot/` contains unchanged official tests; complete tasks and hardware acceptance require separate device environments. CI runs only host contracts and packaging.

```bash
python tools/run_host_tests.py
python tools/upstream_inventory.py
python tools/check_support.py
python tools/run_upstream_tests.py --backend jittor --device cpu --suite utilities --output "$STATE/official-jittor.json"
# In an independent PyTorch environment:
python tools/run_upstream_tests.py --backend torch --device cpu --suite utilities --output "$STATE/official-torch.json"
```

`support/upstream-suites.json` defines selected file subsets; repeated `--node` selects exact official files/nodes. The runner isolates this repository's pytest configuration while retaining official conftest, rejects escaping paths, wrong framework identity, failed device probes and Jittor fallback. Third-party plugin autoload is disabled; tests requiring plugins need an explicitly maintained dependency/enablement policy. Missing dependencies and collection failures remain failures.

External evidence captures collected nodes, setup/call/teardown, skips, xfails, errors and versions. Exit zero without a real passed call still fails. A probe and parent-process fallback counter cannot establish placement for every parametrized test or worker. Promote support only after each required node has a real passed call, no setup/teardown failure, independent PyTorch numerical comparisons and corresponding hardware evidence.

5 current tests remain skipped because the independent oracle bootstrap is unavailable. Set `JITTOR_VERL_ORACLE_BOOTSTRAP` to a reviewed external bootstrap for acceptance; never count skips as passes. TensorDict's CUDA rebuild test requires explicit `--runtime`. CPU/CUDA runners are provided but not executed here; ROCm/Ascend remain pending with no misleading CUDA alias.

Three TensorDict CUDA regressions migrated from core live in `tests/test_dense_cuda.py`. Run explicitly with `JITTOR_TORCH_SHIM=1 python -m pytest --runtime tests/test_dense_cuda.py`. Missing CUDA or dependencies fail; migration grants no new hardware acceptance.

The support page aggregates official tests into the **Unit tests** row. Full module paths, per-device status, node mappings and limitations remain in [`scope.json` → `upstream_features` with `group=tests`](../support/scope.json); execution evidence remains in [`results.json` → `runtime_runs`](../support/results.json). Use `--node` to select a module or parameterized node. A module row with accepted nodes is not proof that its entire collection passed.

The pinned TensorDict tutorials are flat files under `tutorials/sphinx_tuto/`, not separate task directories. Each tutorial keeps its own topic (such as `tensordict_memory` or `tensorclass_fashion`) and pinned script link, instead of merging unrelated topics into one Sphinx directory row. Script identities and evidence remain in `scope.json.upstream_features` where `group=examples`.

Before validation, select a runnable representative script/configuration for each task. Record the script, model/checkpoint revision and size, dtype, actual device, numerical tolerances and target level (L1–L4); compare against an independent native PyTorch reference with matching configuration. Record only the measured scope and relevant outputs/gradients/state. The task does not require every script or model variant to run: unselected variants and models beyond available hardware (such as DeepSeek V4) remain unverified and are not failures. A partial task cell denotes coverage limits, not failure of the accepted representative configuration; do not extend its result to other models, scripts or chips. Container-only tutorials need no model checkpoint: explicitly record that it is not applicable and state their data shapes and operation scope instead.

Three TensorDict CUDA regressions migrated from core live in `tests/test_dense_cuda.py`. Run explicitly with `JITTOR_TORCH_SHIM=1 python -m pytest --runtime tests/test_dense_cuda.py`. Missing CUDA or dependencies fail; migration grants no new hardware acceptance.

## Complete fixed component protocol

The former Jittor main-repository component gate is now self-contained here:
indexing, boolean masks, lazy_stack and Linear: 29 tensor comparisons across base, seed-7 perturbation and three SGD steps, in 6 independent workers. This scope does not imply whole-library coverage.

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
the framework under test; no Jittor private test files are loaded. Both source
checkouts must be clean and committed. `--source-cache` accepts an exact clean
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
accepted by this protocol yet. Host tests validate evidence rejection, not
numerical/device support. Migration does not relabel old results as fresh runs;
update support evidence only after the complete protocol succeeds.

### Revalidate retained component evidence

Use clean checkouts at the original integration and core commits. Retain raw arrays/JSON, the fixed upstream checkout and wheel, and the actual installed prefixes of both interpreters:

```bash
python tools/protocol/collect_component_scorecard.py --jittor-source "$JITTOR_SOURCE" \
  --upstream "tensordict=$UPSTREAM" --wheel "tensordict=$WHEEL" \
  --run "tensordict=$MEASUREMENTS" --platform "cpu=$PLATFORM_JSON" \
  --baseline "$INTEGRATION_SHA" --report docs/testing.en.md \
  --command "$ORIGINAL_COMMAND" --output "$STATE/revalidated.json"
```

The command rechecks source identity, raw numerical fields, every phase and independent processes. Missing files, duplicate inputs, wrong commits and corrupt data fail; existing output is never overwritten. Acceptance covers only this repository's fixed component. `evidence.gate.entrypoint` / `case` / `device` identify the actual launcher and scenario, not an official pytest node or an automatic support-table upgrade.
