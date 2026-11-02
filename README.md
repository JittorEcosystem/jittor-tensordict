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
