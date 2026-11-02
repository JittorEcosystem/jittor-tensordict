# Source and fixture ownership

[中文](sources.md)

Runtime and adapter tests derive from [Jittor](https://github.com/Jittor/jittor/tree/0a23c2410cf3571e15200466b4caf4019f90d8cf/adapters/jittor_adapters/tensordict) at `0a23c2410cf3571e15200466b4caf4019f90d8cf`. Jittor's license is preserved at repository root. Files named `*_fixture.py` are retained byte-for-byte from that source, including their upstream notices; they are controlled source excerpts. Upstream runtime source hashes remain unchanged in the integration modules.

The upstream source reference is [tensordict 0.10.0](https://github.com/pytorch/tensordict/tree/v0.10.0). The TensorDict/verl shared axis-2 tripwire is retained independently in both repositories. External oracle bootstrap is not available in the pinned main baseline.

`upstream/snapshot/` separately preserves the unchanged official test directory at the pinned commit. Its upstream license is at the snapshot root; every file hash is in `upstream/lock.json`. See [snapshot maintenance](../support/README.en.md) for import scope and [testing](testing.en.md) for execution.

Capability discovery also preserves unchanged pinned `tensordict/__init__.py` and `tensordict/nn/__init__.py` under `upstream/snapshot/catalog/`, with copyright notices, MIT license and full hashes. They are static analysis inputs, not an imported runtime library.
