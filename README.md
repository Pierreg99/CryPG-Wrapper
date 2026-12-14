<div align="center">

<img src="assets/banner.svg" alt="CryPG Wrapper – Universal Wrapper Engineering Platform" width="100%">

**One interface · Multiple languages · Explicit trust boundaries**

[Quickstart](#quickstart) · [Studio](studio/index.html) · [Architecture](docs/ARCHITECTURE.md) · [100 phases](docs/ROADMAP.md) · [DE](docs/MASTERCLASS-DE.md) · [EN](docs/MASTERCLASS-EN.md) · [Security](SECURITY.md)

[![Wrapper CI](https://github.com/Pierreg99/CryPG-Wrapper/actions/workflows/ci.yml/badge.svg)](https://github.com/Pierreg99/CryPG-Wrapper/actions/workflows/ci.yml)

</div>

## Status / Stand
Foundation prototype. Rust ABI v1, C/C++/Python generators, local CLI, policy and registry, offline Studio planner. Eighteen targets inventoried; only three generators implemented. CI results must be checked on the actual PR; no production readiness claim.

## Quickstart
```sh
cargo test --workspace --locked
cargo build --workspace --locked
cargo run -p wrapper-cli -- add 20 22
cargo run -p wrapper-cli -- targets
cargo run -p wrapper-cli -- generate c
cargo run -p wrapper-cli -- benchmark
```
Open `studio/index.html` locally for the offline UI. The UI displays commands, never executes them.

## Engineering map
Core • Native FFI • Language bindings • API • AI • MCP • CLI • Database • Desktop • Mobile • Web/WASM • Gaming • Hardware • Libraries • Generator • Studio • Registry • Security • Benchmark • Masterclass/DevOps.

## Deutsch
Rust-Kern mit geprüfter Addition, ABI v1, C/C++/Python-Bindings, CLI und lokalem Studio-Prototyp. Netzwerk und kostenpflichtige Aufrufe sind standardmäßig gesperrt. Die übrigen Integrationen sind Roadmap-Ziele, keine implementierten Funktionen.

## Contributing
Read [agent profiles](AGENTS.md), [security](SECURITY.md), and the [roadmap](docs/ROADMAP.md). Use feature branches and verified PRs. No automatic release or merge. License selection pending owner decision.
