# Support records

| File | Purpose |
|---|---|
| `scope.json` | Tests, examples and per-device status |
| `results.json` | Host results and `runtime_runs` execution evidence |
| `tasks.json` | Chinese and English task names and their editorial order |
| `upstream-catalog.json` | Official files and execution entry points |
| `upstream-suites.json` | Selected official test files |
| `case.template.json` | Fields for a new scenario |

## Execution evidence

A scope row selects `test_nodes` and references a stable run ID through `runtime_evidence.<device>`. Partial, failed, blocked, unsupported and not-applicable states require `limitations`.

supported/partial claims pass `tools/check_support.py`: record actual Jittor execution, chip and hardware, the device probe, zero fallback delta, and upstream/framework/compat/adapter versions and source identities. Every selected node must pass setup/call/teardown; skips and xfails are excluded. `oracle_run_id` references independent PyTorch on the same platform, hardware and upstream revision. `comparison` provides `kind=official_assertions`, `reviewed_nodes`, `description`, `atol` and `rtol`. Source identity requires traceable installation evidence. Raw logs and artifacts stay outside the repository.

Select representative configurations using the [acceptance criteria](../docs/testing.en.md#acceptance-criteria). A plan uses `selection.<device>` fields `reason`, `target_level` (Host or L1–L4), `command` and `reference_command`; optional `model`, `input`, `dtype`, `atol` and `rtol` describe the checkpoint, input, precision and tolerances. Retain run references and reasons for failed executions.

## Scope and updates

`upstream_features` holds official test modules and executable scripts, identified by full source paths; `cases` holds local adapter/tool contracts. The support table aggregates tests into Unit tests and examples by task directory; flat tutorials retain individual topics. Per-script identities and evidence remain in the scope records.

After reviewing an upstream update, run `python tools/upstream_inventory.py --write-catalog`. New targets start unverified; review linked evidence before removing a target. Maintain original snapshots, licenses and file hashes together.

<a id="validation-template"></a>

## Support and validation template

Run `python tools/check_support.py`, then `python tools/support_matrix.py --update` to generate both languages of the support and validation pages. Do not hand-edit generated pages or create dated reports. Maintain names in `tasks.json` and preserve stable task anchors. CI checks generated pages, links and evidence consistency.

The support page contains an explanation, links and the matrix. Statuses link to fixed validation headings with Device / Selected scope / Result / Evidence / Not covered columns. Accepted subsets appear as partially verified; negative configurations remain in their corresponding details. Statuses come from reviewed execution evidence.

The key insertion order in `tasks.json` is the sole manual task priority: unit tests first, then core workflows, extensions, scaling and specialized tasks. Both languages and both pages follow it. Place new tasks explicitly; do not sort by name or validation status.

## Task granularity and priority

Tasks cover every executable Sphinx tutorial. TensorDict and tensorclass pipelines are verified separately and named by container and workflow, rather than example dataset. Fields, shapes, indexing and storage precede application pipelines and loading optimizations.

### Tutorial execution evidence

`tools/run_tutorial.py` runs an official tutorial on the requested device and registers the evidence:

```bash
python tools/run_tutorial.py --script tutorials/sphinx_tuto/tensordict_keys.py --device ascend \
  --evidence "$STATE/keys.json" --output-dir "$STATE/tmp" --record
```

The record binds the script bytes, upstream and framework source identity, the device probe and hardware, and a zero-fallback interval, and requires the tutorial to make an actual accelerator allocation; a run that never touches the device is not counted. Records with `kind=tutorial` are checked by `check_support.py`.
