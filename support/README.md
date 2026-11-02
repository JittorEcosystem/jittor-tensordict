# 支持记录

`scope.json` 列出功能与设备声明；`results.json` 保存当前 host 验证；`case.template.json` 用于新增场景。host 通过不会自动提升设备支持状态。历史修改由 Git 保存。

`upstream-catalog.json` 是可再生成的官方功能发现目录；`upstream-suites.json` 声明精选测试文件。目录不代表支持；只有 `scope.json` 声明范围。执行 `python tools/upstream_inventory.py` 与 `python tools/check_support.py` 检查一致性。新增范围复制 `case.template.json`，先填测试和证据，再考虑设备状态。

## 真实执行证据结构

`results.json.runtime_runs` 用稳定 run id 索引记录；没有执行时为空。`scope.json` 每行填写 `test_nodes`，用 `runtime_evidence.<芯片>` 引用 run id，后端状态可为 unverified/supported/partial/unsupported/not_applicable。部分/不支持/不适用须填写 `limitations`。

提升 supported/partial 必须有 `kind=official-tests`、backend=jittor、device/platform_family、hardware、probe_device、fallback_before/after、upstream_commit/library_version、framework_source_commit/compat_source_commit、jittor_version/integration_version/compat_version、runtime_source_sha256、collected/reports/collection_errors/exit_code。每个要求节点必须 setup/call/teardown 全通过，skip/xfail 不接受。`oracle_run_id` 引用同芯片同硬件同上游的独立 torch 记录。`comparison` 填 kind=official_assertions、reviewed_nodes、description、atol/rtol，明确审查的数值断言和容差。运行器提供原始记录；人工审查后附加 oracle 关联与断言范围，不能凭空补结果。源码身份无法从安装元数据确认时保持空值并重新提供可追溯安装证据。

执行 `python tools/check_support.py` 后 `python tools/support_matrix.py --update` 生成唯一双语支持表；CI 检查生成表没有漂移。真实硬件证据保留原始外部报告，Git 只保留审查后的精简记录。

## 官方功能与适配契约

`scope.json.upstream_features` 是从固定版本公开 `__all__`、源码入口和官方教程自动发现的用户功能；`cases` 继续保留本仓 adapter/tool 契约。两部分共用证据校验，发现功能不授予任何设备支持。`upstream-catalog.json.public_exports` 记录 root/nn 公开符号和声明/实现路径；两份原始入口源码在快照 `catalog/` 内受完整哈希锁保护。

运行 `python tools/upstream_inventory.py --write-catalog` 再运行 `python tools/support_matrix.py --update`。新增公开符号、模块或教程会加入待验收行；现有证据保留，消失条目要求显式审查后处理。CI 默认检查模式拒绝遗漏或过期的官方行，并检查双语表一致。能力/API/指南可交叉，条目数不是支持率，也不等于官方测试数量。

已验收或部分验收条目的 sources、discovery_ids 或公开 symbols 改变时，刷新会拒绝自动沿用结论，必须显式复核；未验收条目可以更新来源，但不会提升状态。
