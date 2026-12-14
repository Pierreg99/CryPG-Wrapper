# Wave 4 — integration & supply chain
## Scope
Provider request builders: OpenAI, Anthropic, Gemini, Grok and Ollama. Fixed HTTPS routes for first four, default deny; Ollama request builder only until offline daemon is verified. CI injects fake transport. Ledger is estimate only, not a financial guarantee.
MCP modern subset: `python3 -m adapters.mcp_modern_stdio`. Version 2026-07-28, server/discover, ping, tools/list and tools/call; no full interoperability/conformance claim. Legacy endpoint remains separate.
GraphQL SDL, gRPC proto and WebSocket JSON schema with transport-neutral handlers; no actual servers for these protocols yet.
Plugin artifact SHA-256 bound to Ed25519 signature with operator-provisioned public key. OpenSSL verification; no installation. Trusted CLI subprocess timeout is not OS sandboxing.
SBOM: Cargo lock inventory only. Deterministic random test, not coverage-guided fuzzing. Benchmark five samples, no external baseline. Graph editor validates DAG and does not execute.
Mobile: existing scripts retain SDK/Xcode requirement; no device builds in this wave.
## Sources
- https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning
- https://modelcontextprotocol.io/specification/2026-07-28/server/discover
- https://platform.claude.com/docs/en/api/messages
- https://ai.google.dev/api/generate-content
- https://docs.x.ai/developers/rest-api-reference/inference/chat
- https://docs.ollama.com/api/chat
