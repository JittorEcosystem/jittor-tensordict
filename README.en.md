# Jittor TensorDict

[中文](README.md) · [Documentation](docs/index.en.md)

Integrate a pinned **TensorDict** release with **Jittor + jittor.compat**. After installing and activating the Jittor frontend, retain official `TensorDict`, `tensorclass` and neural-network module APIs.

## Versions and status

| Component | Compatible version |
|---|---|
| TensorDict | 0.10.0 |
| Jittor / jittor-compat | 2.0.2 |
| Adapter | 2.0.0.dev1 (development release) |

Host contracts have passed. Bounded official unit-test and tutorial verification records on pinned framework commit `062d595e` are available for CPU and NVIDIA / CUDA (RTX 4090), while prior Ascend (910B3) records from `0a23c241` are preserved pending re-verification; see [support](docs/support.en.md) and [validation records](docs/validation.en.md).

## Getting started

1. Follow [installation and usage](docs/quickstart.en.md) to install dependencies and activate the Jittor frontend. Core and compat are installed as dependencies.
2. Follow the [pinned official tutorials](docs/upstream-guide.en.md), retaining upstream APIs and usage patterns.
3. Validate the intended functionality using the [testing guide](docs/testing.en.md), then measure batch indexing, field selection and stacking with the [benchmark guide](docs/benchmarks.en.md).

## Documentation

| Task | Guide |
|---|---|
| Install and try the adapter | [Installation and usage](docs/quickstart.en.md) |
| Check a feature or chip | [Feature and hardware support](docs/support.en.md) |
| Run tests and inspect current acceptance | [Testing](docs/testing.en.md) |
| Compare latency and throughput | [Benchmarks](docs/benchmarks.en.md) |
| Maintain this adapter or start another | [Development](docs/development.en.md) |

## Repository layout

```text
jittor_tensordict/  TensorDict-specific integration
upstream/           Pinned official tests and source checks
tests/              Adapter-owned tests
examples/           Minimal integration examples
support/            Feature scope, current evidence and scenario template
tools/              Test, benchmark and maintenance tools
docs/               User and maintainer documentation
```

Maintain one repository per downstream project. General computation belongs in Jittor; public Torch semantics belong in compat. This repository owns only TensorDict-specific integration. Other adapters can reuse its layout and maintenance approach.

[License](LICENSE.txt) · [Official TensorDict](https://github.com/pytorch/tensordict)
