<div align="center">

<img src="assets/banner.svg" alt="CryPG Wrapper – Universal Wrapper Engineering Platform" width="100%">

**One interface · Multiple languages · Explicit trust boundaries**

[Quickstart](#quickstart) · [Studio](studio/index.html) · [Architecture](docs/ARCHITECTURE.md) · [100 phases](docs/ROADMAP.md) · [DE](docs/MASTERCLASS-DE.md) · [EN](docs/MASTERCLASS-EN.md) · [Security](SECURITY.md)

[![Wrapper CI](https://github.com/Pierreg99/CryPG-Wrapper/actions/workflows/ci.yml/badge.svg)](https://github.com/Pierreg99/CryPG-Wrapper/actions/workflows/ci.yml)

</div>

## Status / Stand
Wave 3 prototype: ABI v1 plus scalar packed export, 17 primary-source generator targets, local CLI, policy and registry, offline Studio, local REST/MCP contracts and deterministic provider fixtures. CRYPG remains blocked. [Binding matrix](docs/BINDINGS.md) · [Baseline evidence](docs/EVIDENCE-WAVE1.md) · [Threat model](docs/THREAT-MODEL.md). New: authenticated loopback HTTP, explicit OpenAI request approval gate (live tests NOT_RUN), HMAC manifest authentication, local desktop ZIP and Android/iOS build scripts. Other live providers, public deployment and device acceptance remain open. [Wave 3 guide](docs/WAVE3.md) · [Wave 2 evidence](docs/EVIDENCE-WAVE2.md). New CI results must be checked on the actual PR.

## Quickstart
```sh
cargo test --workspace --locked
cargo build --workspace --locked
cargo run -p wrapper-cli -- add 20 22
cargo run -p wrapper-cli -- targets
cargo run -p wrapper-cli -- generate c
cargo run -p wrapper-cli -- benchmark
```
Open `studio/index.html` locally for the offline UI. The UI displays commands; its trusted WASM preview runs locally via a worker when served on loopback.

## Engineering map
Core • Native FFI • Language bindings • API • AI • MCP • CLI • Database • Desktop • Mobile • Web/WASM • Gaming • Hardware • Libraries • Generator • Studio • Registry • Security • Benchmark • Masterclass/DevOps.

## Deutsch
Rust-Kern mit geprüfter Addition, ABI v1, 17 Generatorzielen mit unterschiedlichem Teststand, CLI und lokalem Studio-Prototyp. Netzwerk und kostenpflichtige Aufrufe sind standardmäßig gesperrt. Die übrigen Integrationen sind Roadmap-Ziele, keine implementierten Funktionen.

## Contributing
Read [agent profiles](AGENTS.md), [security](SECURITY.md), and the [roadmap](docs/ROADMAP.md). Use feature branches and verified PRs. No automatic release or merge. License selection pending owner decision.
