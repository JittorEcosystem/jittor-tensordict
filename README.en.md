# Jittor tensordict

[中文](README.md)

Version-pinned tensordict integration for Jittor + jittor-compat. The plugin adapts downstream-private control flow through public framework interfaces. Use the original downstream APIs.

| Component | Version |
|---|---|
| tensordict | 0.10.0, private source hashes checked at activation |
| Jittor / jittor-compat | 2.0.2, source pinned in packaging |
| Integration | 2.0.0.dev1 |

Host tests validate source guards, registration, ownership and fixture behavior. Device execution, numerical parity, full training and performance are separate, currently unverified scopes.

- [Installation](docs/quickstart.en.md)
- [Feature and chip support](docs/support.en.md)
- [Tests and maintenance](docs/development.en.md)
- [Pinned upstream documentation and examples](https://github.com/pytorch/tensordict/tree/v0.10.0)

`jittor_tensordict/` owns runtime integration; `tests/` owns fixtures and contracts; `support/` owns current machine-readable support records; `tools/` owns test/package checks. Raw logs, caches and models stay outside the repository.
