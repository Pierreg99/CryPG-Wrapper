# Masterclass EN – foundation
1. Install Rust; run `cargo test --workspace --locked`.
2. Run `cargo run -p wrapper-cli -- add 20 22` for checked i32 arithmetic.
3. Run `cargo build --workspace --locked` to build the library and CLI.
4. Run `cargo run -p wrapper-cli -- generate c` for the C header; C++ also needs it.
5. Python: load only a trusted absolute library path; Linux smoke: `python3 tests/python_smoke.py`.
6. Run `cargo run -p wrapper-cli -- benchmark` for a local timing measurement.
7. Registry and policy deny network/paid access by default; units are not monetary costs.
Further lessons are planned in the roadmap.

## Wave 2 extension
- Scalar ABI: high word status, low word int32 bits; see BINDINGS.md.
- Local contracts: `python3 -m unittest discover -s tests -p test_adapters.py`.
- MCP subset: `python3 -m adapters.mcp_stdio`; no external providers.
- WASM: `rustup target add wasm32-unknown-unknown`, `cargo build -p wrapper-core --target wasm32-unknown-unknown`, `node tests/wasm_smoke.mjs`.

## Wave 3: security and platforms
Loopback HTTP authentication, single-use provider approval, HMAC manifests, desktop ZIP and mobile build scripts: see [WAVE3](WAVE3.md). Tests use fake transport only.

## Wave 4: supply chain and protocols
Run `python3 -m adapters.mcp_modern_stdio` for the modern subset. After Cargo build, run `python3 -m unittest discover -s tests -p test_wave4.py`. Generate Cargo inventory with `python3 scripts/sbom.py` and benchmark with `python3 scripts/benchmark.py target/debug/crypg-wrap`. Live calls require explicit approval. [Details](WAVE4.md).

## Wave 5: real loopback transports
[WAVE5](WAVE5.md): GraphQL, gRPC, WebSocket, browser smoke and NDK/Xcode builds. Distinguish build evidence from device acceptance.

## Wave 6: artifacts and reproducible gates
[WAVE6](WAVE6.md): Android debug APK, CI archives, resolved version snapshot and SDK smoke. Signed Linux runtime and coverage-guided fuzzing have a bounded manual gate. No device or release approval.

## Wave 7: evidence over assumptions
[WAVE7](WAVE7.md): MCP cache metadata, actual APK archives, authorized ARM64 device smoke, SDK version snapshot and host ABI matrix. Extended fuzz/sandbox gates run only on relevant changes or manual dispatch.

## Wave 7: verified SDK and fuzzing acceptance
[EVIDENCE-WAVE7](EVIDENCE-WAVE7.md) records observed results. [Follow-up](WAVE7-FOLLOWUP.md): runner-specific hash locks, negative sandbox probe, explicit Android device gate. No full platform or release approval.

## Master Wave 8
[Platform and supply-chain gates](WAVE8.md): XCFramework slices, optional x86_64 emulator, hash lock replay, language and keyboard tests. [Federation handoff](FEDERATION-WAVE8.json). No device acceptance without logs.

## Master Wave 9
[WAVE9](WAVE9.md): persistent local vector search, parameterized PostgreSQL interface, JSON project import/export and combined package SBOM. No external embedding API or device acceptance.

## Master Wave 10
[WAVE10](WAVE10.md): private local PostgreSQL cluster, vector capacity, game state WASM, hardware contract and toolchain inventory. No device or production approval without evidence.

## Master Wave 11
[WAVE11](WAVE11.md): Three.js scene graph, local WebGL2 readback, CPU reference fallback, APK integrity and sandbox write boundary. No hardware/device acceptance without evidence.

## Master Wave 12
[WAVE12](WAVE12.md): desktop ZIP integrity, native self-tests, optional Tk GUI test, pinned Zig archive, Cargo dependency graph and hardware ABI contract.

## Astra Master Wave 13
[WAVE13](WAVE13.md): native EGL/GLES readback, pinned Dart SDK verification and unsigned build evidence. Physical acceleration remains unknown.

## Astra Master Wave 14
[WAVE14](WAVE14.md): headerless EGL runtime, explicit library ownership, Ed25519 verification and OS package inventory. No trusted release signature without an authorized external key.

## Astra Master Wave 15
[WAVE15](WAVE15.md): disposable iOS simulator, strict Ed25519 verification and SBOM coverage report. No production signature or device approval without evidence.

## Astra Master Wave 16
[CPG program format](CPG-INTEGRATION.md) and [WAVE16](WAVE16.md): pack the real Wrapper library, test signature, integrity, installation and ABI verification. Production keys remain external.

## CPG program format
[CPG integration](CPG-INTEGRATION.md): package native or compiled artifacts by platform, sign externally with authorization, verify and install without auto-execution.

Wave 16 follow-up: simulator boot diagnostics, matching-version EGL fallback from existing APT indexes and Studio focus/viewport test. CPG test signatures are not release approval.

## Wave 17
[Wave 17](WAVE17.md): independent CPG acceptance, actual simulator app evidence and bounded APT metadata failure handling.

## Wave 18
[Wave 18](WAVE18.md): three-host CPG runtime, installed iOS runtime selection and matching EGL dependencies. No release approval.
