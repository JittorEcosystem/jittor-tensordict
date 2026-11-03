# Repository rules

- Own only this downstream library's private integration; core math and public Torch semantics belong in Jittor/compat.
- Sync and record the remote baseline before editing; preserve local work.
- Keep Chinese/English documentation paired, source guards and fixture licenses intact.
- Host fixture contracts do not establish numerical/device or full-library support.
- Use installed jittor-compat or explicit JITTOR_COMPAT_SOURCE; never infer a sibling checkout.
- Run host tests and wheel/sdist checks. Exclude real device tests unless explicitly configured.
- Keep raw logs, caches, models and artifacts outside the repository. Stage task files only.

- Support/validation template: read `support/README.md#validation-template`. Generate `docs/support*.md` and `docs/validation*.md` together with `tools/support_matrix.py`; do not hand-edit generated states or create dated reports. Names belong in `support/tasks.json`, evidence in scope/results. Preserve stable task anchors, bilingual pages and negative evidence. Run generation and host regression checks.

- `support/tasks.json` key insertion order is the sole manual task priority. Keep unit tests first, then core workflows, extensions, scaling and specialized tasks; render both languages and both support/validation pages in that order. Explicitly place new tasks; never alphabetize or sort by validation status.

- Audit the complete runnable tutorial tree, including Sphinx-gallery top-level execution. Keep TensorDict and tensorclass data pipelines separate (different container contracts), but name them by workflow rather than example dataset. Core storage/device behavior precedes application pipelines; optimization benchmarks come last.
