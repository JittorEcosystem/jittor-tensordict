# Support records

`scope.json` lists feature/device claims; `results.json` records current host verification; `case.template.json` starts new scenarios. Host passes never auto-promote hardware support. Historical changes live in Git.

`upstream-catalog.json` is generated official capability discovery; `upstream-suites.json` defines selected test files. Discovery is not support: `scope.json` alone owns scope. Run `python tools/upstream_inventory.py` and `python tools/check_support.py` for consistency. Start new cases from `case.template.json`, then supply tests and evidence before considering device promotion.

## Runtime evidence schema

`results.json.runtime_runs` maps stable run IDs to records; it is empty until execution. Each scope case declares `test_nodes` and references run IDs through `runtime_evidence.<device>`. Backend status is unverified/supported/partial/unsupported/not_applicable; qualified statuses require `limitations`.

A supported/partial claim requires kind=official-tests, backend=jittor, device/platform_family, hardware, probe_device, fallback_before/after, upstream_commit/library_version, framework_source_commit/compat_source_commit, jittor_version/integration_version/compat_version, runtime_source_sha256, collected/reports/collection_errors/exit_code. Every required node must pass setup/call/teardown; skips and xfails fail validation. `oracle_run_id` references independent torch evidence on the same platform/hardware/upstream. `comparison` supplies kind=official_assertions, reviewed_nodes, description, atol/rtol for reviewed numerical assertions. Runners provide raw records; attach oracle associations and assertion review only after review, never by inventing outcomes. Unverifiable installed source identity stays null until a traceable installation supplies evidence.

Run `python tools/check_support.py`, then `python tools/support_matrix.py --update` to regenerate the unique bilingual matrix. CI rejects drift. Keep full raw reports externally; commit only reviewed compact evidence.

## Official capabilities and adapter contracts

`scope.json.upstream_features` contains user-facing candidates discovered from pinned public `__all__` declarations, source entry points and official tutorials. `cases` retains local adapter/tool contracts. Both use the same evidence validation; discovery grants no device support. `upstream-catalog.json.public_exports` records root/nn exports with declaration/implementation paths. The two unchanged entry-point source files under snapshot `catalog/` are covered by the full hash lock.

Run `python tools/upstream_inventory.py --write-catalog`, then `python tools/support_matrix.py --update`. New public symbols, modules and guides become pending rows; existing evidence is preserved and disappeared rows require explicit review. CI check mode rejects missing/stale official rows and bilingual drift. Capabilities, APIs and guides overlap: row counts are neither support percentages nor official test counts.

If an accepted or partially accepted row changes sources, discovery_ids or public symbols, refresh refuses to carry forward acceptance without explicit review. Pending rows can refresh metadata but are never promoted.
