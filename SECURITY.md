# Security / Sicherheit
Prototype; not a sandbox. Only load trusted native libraries. Default policy denies network, paid calls and dynamic native loading. The budget counts abstract units, not currency. In-process adapters are trusted code and can bypass policy outside dispatch. No credential persistence or real external provider calls are implemented.
Report vulnerabilities privately through GitHub if enabled; do not post secrets.
DE: Keine fremden Bibliotheken laden. Keine Produktionsfreigabe ohne Prozessisolation, unabhängige Prüfung und Plattformtests.

Wave 2: local MCP tool allowlist, strict JSON parsing, local manifest and provider fixtures are not a process sandbox. No live provider calls. See docs/THREAT-MODEL.md.

Wave 3: HTTP binds loopback and requires bearer token. OpenAI live mode is off by default; approval is request-specific and in-memory estimate only, not a financial guarantee. No credential persistence. HMAC shared-secret manifests are not public-key signatures. See docs/WAVE3.md.

Wave 4: Ed25519 verification uses a trusted OpenSSL executable and operator-pinned public key. The subprocess adapter is a boundary only, not OS-level isolation. Provider estimates are not enforced billing limits; no live calls in CI. See docs/WAVE4.md.

Wave 5: GraphQL/gRPC/WebSocket loopback only, bearer authorization, bounded request sizes. No public deployment. No automatic provider execution. Integration dependencies and browser are test-only; full sandbox and independent audit remain open.

Wave 6: debug APK has no network permission; ephemeral signing key is not archived. Native sandbox fails closed if required tooling or signature is missing. No full isolation certification; positive execution gate manual. See docs/WAVE6.md.

Wave 7: modern MCP cache scope private, ttlMs zero. Device smoke requires explicit serial and installs debug APK; only disposable authorized device. Extended verification remains fail closed and uncertified.

Wave 7 follow-up: positive signed sandbox roundtrip observed on prior commit; new benign filesystem/network boundary probe pending. Hash lock outputs omit registry URLs; no universal lock or certified sandbox claim. See docs/EVIDENCE-WAVE7.md.

Wave 9: native sandbox /tmp is now an empty read-only mount; no host fallback. Local vector store path and PostgreSQL connection are operator-owned; no external database connection is created. Studio JSON import validates the DAG and never executes it. New security regression pending.

Wave 11: benign signed sandbox probe tests temporary-directory write denial. Graphics probe does not query vendor IDs or make network requests. APK manifest validation checks integrity, not authenticity or release authorization. New tests pending.

Wave 12: desktop archive verification is for trusted CI-built bundles only. Exact members and file hashes are checked before execution; hashes are not signatures. Zig fallback uses pinned official digest; no global installation. New tests pending.

Wave 14: library ownership checks a caller-supplied digest but requires a trusted, stable library path; logical close is not forced unloading. Detached release evidence verification requires an externally trusted key; ephemeral CI test signatures do not establish provenance. No additional privileges or paid calls.

Wave 15: verifier pins system OpenSSL, validates Ed25519 public-key encoding and rejects duplicate JSON keys. Artifact tree and trust anchor must remain operator controlled. Simulator gate only creates/removes its own disposable simulator; no production signing.
