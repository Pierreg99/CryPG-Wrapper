# Wave 3 / Welle 3
- Loopback HTTP: use a random 32+ character token in CRYPG_LOCAL_TOKEN, then python -m adapters.http_server. Local-only; no internet deployment, TLS termination or concurrency claim.
- OpenAI Responses request gate: explicit Request, Approval, Ledger, live=True and credential supplied by operator. Approval binds the exact request fingerprint and expires within five minutes. Estimated microcurrency units are operator-provided; NOT an enforceable billing ceiling. One attempt, no fallback, reservation retained on failure. CI uses injected fake transport only. Other providers remain fixtures.
- Registry HMAC protects local manifests against tampering with a shared secret; public-key signatures and key rotation remain open.
- Android script builds two arm64 libraries with installed Linux NDK. iOS script builds an unsigned XCFramework using Xcode. Neither is device acceptance. Desktop script creates host ZIP only, no signed installer.
- MCP: legacy version 2025-03-26 subset; not current full conformance.
- Tests: python3 -m unittest discover -s tests -p 'test_*.py'. Native/mobile scripts not automatically run, require SDK and explicit build environment.
DE: Keine Live-Kosten ohne konkrete Freigabe. Schätzung ist keine harte Abrechnungsgrenze. Keine Release-Freigabe; keine Signierung oder Geräteabnahme.
References: https://developers.openai.com/api/reference/resources/responses/methods/create ; https://ruby.sdk.modelcontextprotocol.io/protocol-versions/
