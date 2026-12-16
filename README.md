<div align="center">

<img src="assets/banner.svg" alt="CryPG-Wrapper — Universal Wrapper Engineering" width="100%">

**CRYO ULTRA FUSION · ABI / FFI / SDK / PROTOCOLS / STUDIO**

[![Quickstart](assets/cta-start.svg)](#quickstart) [![Wrapper Studio](assets/cta-studio.svg)](studio/index.html) [![100 Phases](assets/cta-roadmap.svg)](docs/ROADMAP.md) [![Security](assets/cta-security.svg)](SECURITY.md) [![Masterclass DE](assets/cta-de.svg)](docs/MASTERCLASS-DE.md) [![Masterclass EN](assets/cta-en.svg)](docs/MASTERCLASS-EN.md)
 
[![Wrapper CI](https://github.com/Pierreg99/CryPG-Wrapper/actions/workflows/ci.yml/badge.svg)](https://github.com/Pierreg99/CryPG-Wrapper/actions/workflows/ci.yml)

</div>


<!-- crypg-cockpit:start -->
## Project cockpit / Projektzentrale

[![ROADMAP – Roadmap](assets/cockpit/roadmap.svg)](docs/cockpit/ROADMAP.md) [![PROGRESS – Fortschritt](assets/cockpit/progress.svg)](docs/cockpit/PROGRESS.md) [![PLAN – Plan](assets/cockpit/plan.svg)](docs/cockpit/PLAN.md) 

[![HANDOFF – Aufgabenübergabe](assets/cockpit/handoff.svg)](docs/cockpit/HANDOFF.md) [![HANDOVER – Betriebsübergabe](assets/cockpit/handover.svg)](docs/cockpit/HANDOVER.md) [![SCRIPTS – Skripte](assets/cockpit/scripts.svg)](docs/cockpit/SCRIPTS.md) 

[ROADMAP / Roadmap](docs/cockpit/ROADMAP.md) · [PROGRESS / Fortschritt](docs/cockpit/PROGRESS.md) · [PLAN / Plan](docs/cockpit/PLAN.md) · [HANDOFF / Aufgabenübergabe](docs/cockpit/HANDOFF.md) · [HANDOVER / Betriebsübergabe](docs/cockpit/HANDOVER.md) · [SCRIPTS / Skripte](docs/cockpit/SCRIPTS.md)

<!-- crypg-cockpit:end -->

## Engineering cockpit / Entwicklungszentrale
| Core | Integration | Assurance |
|---|---|---|
| Rust ABI v1, 17 generator targets | REST loopback, MCP legacy + modern subset | Historical CI evidence |
| CLI, native bindings, WASM | Provider request contracts, explicit approval | Ed25519 verification, HMAC |
| Studio DAG planner, WebGL capability probe | GraphQL/gRPC/WS loopback (Wave 5 passed) | Cargo SBOM, seeded tests, benchmark |

**Status:** prototype, no release approval. See [Wave 16](docs/WAVE16.md), [CPG integration](docs/CPG-INTEGRATION.md), [Wave 16 evidence](docs/EVIDENCE-WAVE16.md), [Federation Wave 16](docs/FEDERATION-WAVE16.json), [Wave 15](docs/WAVE15.md), [Wave 15 evidence](docs/EVIDENCE-WAVE15.md), [Federation Wave 15](docs/FEDERATION-WAVE15.json), [Wave 14](docs/WAVE14.md), [Wave 14 evidence](docs/EVIDENCE-WAVE14.md), [Federation Wave 14](docs/FEDERATION-WAVE14.json), [Wave 13](docs/WAVE13.md), [Wave 13 evidence](docs/EVIDENCE-WAVE13.md), [Federation Wave 13](docs/FEDERATION-WAVE13.json), [Wave 12](docs/WAVE12.md), [Wave 12 evidence](docs/EVIDENCE-WAVE12.md), [Federation Wave 12](docs/FEDERATION-WAVE12.json), [Wave 11](docs/WAVE11.md), [Wave 11 evidence](docs/EVIDENCE-WAVE11.md), [Federation Wave 11](docs/FEDERATION-WAVE11.json), [Wave 10](docs/WAVE10.md), [Wave 10 evidence](docs/EVIDENCE-WAVE10.md), [Federation Wave 10](docs/FEDERATION-WAVE10.json), [Wave 9](docs/WAVE9.md), [Wave 9 baseline evidence](docs/EVIDENCE-WAVE9.md), [Federation Wave 9](docs/FEDERATION-WAVE9.json), [Wave 8](docs/WAVE8.md), [Wave 8 baseline evidence](docs/EVIDENCE-WAVE8.md), [Federation handoff](docs/FEDERATION-WAVE8.json), [Wave 7 follow-up](docs/WAVE7-FOLLOWUP.md), [Wave 7 evidence](docs/EVIDENCE-WAVE7.md), [Wave 7](docs/WAVE7.md), [Wave 6 evidence](docs/EVIDENCE-WAVE6.md), [Wave 6](docs/WAVE6.md), [Wave 5 evidence](docs/EVIDENCE-WAVE5.md), [Wave 5](docs/WAVE5.md), [Wave 4 evidence](docs/EVIDENCE-WAVE4.md), [Wave 4](docs/WAVE4.md), [binding matrix](docs/BINDINGS.md), [architecture](docs/ARCHITECTURE.md), [Wave 3 evidence](docs/EVIDENCE-WAVE3.md), [100-phase status](docs/ROADMAP.md). Wave 7 historical Linux/Windows passed, including APK archives, official MCP SDK, C#/Kotlin and host ABI. Signed sandbox and instrumented ABI fuzzing passed. macOS/iOS/Swift queued. Device acceptance, full SBOM, independent security audit and release approval remain open. Latest baseline Linux/Windows ABI, negative sandbox boundaries and hash-lock generation passed. Wave 8 hash replay and Linux Swift passed; remaining optional compilers and mobile device gates not run. Wave 9 adds local vector store, PostgreSQL contract, Studio project JSON and combined package inventory; Wave 9 Linux/Windows, TypeScript, vector persistence, Studio project import/export and sandbox regression passed; Wave 10 PostgreSQL 18.7, LuaJIT, game state WASM, vector capacity and combined package inventory passed. Emulator BLOCKED; macOS queued; Dart/Zig NOT_RUN. Wave 11 Linux/Windows, Three.js scene graph, WebGL2 readback (hardware unknown), sandbox write denial and APK verification passed; emulator blocked, macOS queued, Dart/Zig not run. Wave 12 adds desktop runtime, pinned Zig fallback and Cargo graph inventory.

## Quickstart
```sh
cargo test --workspace --locked
cargo build --workspace --locked
cargo run -p wrapper-cli -- add 20 22
cargo run -p wrapper-cli -- targets
python3 -m unittest discover -s tests -p 'test_*.py'
python3 scripts/sbom.py
python3 scripts/benchmark.py target/debug/crypg-wrap
```
Serve Studio locally: `python3 -m http.server 8000 --bind 127.0.0.1`, then open `/studio/`. Visual SVG graph planning does not execute pipelines. Local network and Chromium test steps are in CI. WASM preview accepts only trusted local builds.

## 20 engineering domains
Core · Native FFI · Language bindings · API · AI · MCP · CLI · Database · Desktop · Mobile · Web/WASM · Gaming · Hardware · Libraries · Generator · Studio · Registry · Security · Benchmark · Masterclass/DevOps.

## Deutsch
Rust-Kern, 17 Generatorziele, lokale API, MCP-Subset, Studio und Sicherheitsmodule. Keine produktive Gesamtfreigabe. Live-Provider nur mit expliziter Freigabe, Schätzbudget und vertrauenswürdigem Operator. Mobile Geräteabnahmen, vollständige Protokollkonformität und weitere Integrationen bleiben offen.
 
## Evidence & contribution
[CI](https://github.com/Pierreg99/CryPG-Wrapper/actions) · [PRs](https://github.com/Pierreg99/CryPG-Wrapper/pulls) · [Agents](AGENTS.md) · [Threat model](docs/THREAT-MODEL.md)
No auto-merge, paid calls or release without explicit authorization. License selection pending.

Wave 12: Linux/Windows desktop ZIP native ABI, Zig and sandbox passed; Tk GUI and Dart NOT_RUN, emulator BLOCKED, macOS queued. Wave 13 native EGL, Dart and unsigned build evidence gates pending.

Wave 13: all host CI jobs and iOS XCFramework build passed; Dart FFI passed; native EGL/GUI/emulator blocked or not run. Wave 14 adds native runtime fallback, library ownership, detached signature verification and OS inventory; tests pending.

Wave 15 adds bounded disposable iOS simulator execution, strict Ed25519 evidence verification and explicit SBOM coverage. Windows GUI passed at Wave 14; new gates pending.

Wave 16: public CPG program container integration; native Wrapper roundtrip and bounded EGL fallback pending. Wave 15 Linux/Windows passed; macOS queued. No private signing source or production key in public CI.

CPG v2: multi-target program container and three-host native library roundtrip added; public contract pinned, production signing remains external. CI pending.

Wave 16 follow-up: three-host logical library ownership passed; iOS simulator boot timed out; CPG v1/v2 Linux and v2 Windows native library roundtrips passed in prior PR #11 CI. New simulator readiness, EGL retry and responsive Studio gates pending. No production signing.

## Astra Wave 17
[Guide](docs/WAVE17.md) · [Evidence](docs/EVIDENCE-WAVE17.md) · [Federation](docs/FEDERATION-WAVE17.json). Wave 16 CI: CPG Linux/Windows passed; simulator migration and EGL metadata/download failure repaired in this draft; new acceptance pending.

## Astra Wave 18
[Guide](docs/WAVE18.md) · [Evidence](docs/EVIDENCE-WAVE18.md) · [Federation](docs/FEDERATION-WAVE18.json). CPG v2 native roundtrip verified on Linux, Windows and macOS ARM64; simulator launch and native EGL initialization remain open. New runtime tests pending.
