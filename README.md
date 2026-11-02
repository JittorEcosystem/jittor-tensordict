# Jittor tensordict

[English](README.en.md)

为固定版本的 tensordict 提供 Jittor + jittor-compat 集成。插件通过框架公开接口适配下游私有控制流；使用者继续使用下游原有 API。

| 组件 | 配套版本 |
|---|---|
| tensordict | 0.10.0，启用时校验私有源码摘要 |
| Jittor / jittor-compat | 2.0.2，安装元数据固定源码提交 |
| 集成包 | 2.0.0.dev1 |

host 测试验证源码守卫、注册、所有权与 fixture 行为。设备执行、数值对拍、完整训练和性能是独立范围，目前未验证。

- [安装与使用](docs/quickstart.md)
- [功能与芯片支持](docs/support.md)
- [测试与维护](docs/development.md)
- [固定版本官方文档和示例](https://github.com/pytorch/tensordict/tree/v0.10.0)

`jittor_tensordict/` 保存运行实现；`tests/` 保存 fixtures 与契约；`support/` 保存当前机器可读支持记录；`tools/` 保存测试和打包检查。原始日志、缓存和模型放在仓外。

## 验证与维护入口

[文档导航](docs/index.md)

- [官方教程与能力目录](docs/upstream-guide.md)
- [官方测试与验收](docs/testing.md)
- [常见任务测速](docs/benchmarks.md)

`upstream/` 保存带许可证和哈希锁的官方测试输入；`support/upstream-catalog.json` 是可再生成的功能发现索引，`scope.json` 是验收范围，`results.json` 是已执行主机证据，`case.template.json` 供新增用例。它们用途不同，不是重复报告。`examples/` 只保留最小官方 API 接入例子；完整教程直接链接官方。

[支持表](docs/support.md)以官方用户功能为主，按容器、索引/形状、嵌套数据、网络模块、存储和分布式等分类；本仓适配契约另列。官方功能由固定公开 API 和源码目录自动发现，新入口默认待验收。
