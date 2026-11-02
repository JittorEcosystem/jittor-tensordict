# 官方教程与能力目录

[English](upstream-guide.en.md) · [README](../README.md)

教程直接引用固定提交 `c34264a58b12471dc3e2913ea586b32431872d4c`，不复制一套易过期的完整教程：

- [Getting started](https://github.com/pytorch/tensordict/tree/c34264a58b12471dc3e2913ea586b32431872d4c/GETTING_STARTED.md)
- [Official tutorials](https://github.com/pytorch/tensordict/tree/c34264a58b12471dc3e2913ea586b32431872d4c/tutorials)
- [Gallery](https://github.com/pytorch/tensordict/tree/c34264a58b12471dc3e2913ea586b32431872d4c/gallery)
- [Benchmark examples](https://github.com/pytorch/tensordict/tree/c34264a58b12471dc3e2913ea586b32431872d4c/benchmarks)

这里只补 Jittor 环境部署、版本指纹和设备证据规则。上游示例可能要求模型、分布式集群或其它 adapter，不能由本仓库的主机测试推导其可用。verl 的训练链还可能依赖 TensorDict、Transformers、vLLM 等独立集成；它们需要分别安装和验收。

`support/upstream-catalog.json` 是从锁定的官方输入再生成的能力发现目录，包含测试文件、API 模块、教程示例。它不是“全部已支持功能”，目录数量也不是支持率分母。正式 pytest 参数化节点只有实际收集后才写入外部结果。

```bash
python tools/upstream_inventory.py
python tools/upstream_inventory.py --write-catalog
```

`upstream/lock.json` 记录固定版本、提交和每个快照文件的 SHA256。快照带完整官方测试目录与许可证，但不含完整项目源码；默认运行套件只是精选文件。增删改任一快照文件都会拒绝验证。升级时从新提交重新导入并人工审查差异，不能为消除报错直接刷新旧文件哈希。

最小接入例子：[examples/minimal.py](../examples/minimal.py)。在已部署 frontend 的专用环境中执行 `python examples/minimal.py`；这同样属于待验收的真实执行，不是 host CI。

[支持范围](support.md)首先按用户功能展示公开 API、索引/shape/批次、嵌套数据、tensorclass、神经网络、概率模块、存储、分布式及图执行，再列 adapter 契约。目录从固定的 root/nn `__all__` 与 source-tree 生成；不导入 TensorDict 或启动 JIT。原始入口文件来自同一固定提交，保留 MIT 版权头并加入逐文件哈希锁。新增入口默认待验收，不沿用其它行的通过结论。
