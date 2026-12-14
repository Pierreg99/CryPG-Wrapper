# Architecture / Architektur
CLI and Studio prototype -> typed core -> registry and policy -> trusted adapters.
The ABI v1 exports a version and checked signed 32-bit addition; result is two int32 fields. Status 0 = success, 1 = overflow; no pointer ownership. Breaking changes require ABI version change.
The packed scalar extension enables more FFI targets without changing existing exports. See BINDINGS.md for primary source and verification gates. CRYPG remains unsupported.
REST, GraphQL, gRPC, WebSocket, MCP, AI, database, hardware and engine adapters need concrete versioned contracts and isolation before use. Local Echo is not a provider. The Python offline contracts include REST handler, SQLite lookup, MCP stdio subset and provider fixtures; no outbound transport or live provider.
Studio is a static offline planner; it does not invoke the native runtime.
Desktop/mobile/WASM: no packaging or runtime verification yet. CI covers host Rust builds and Linux native smoke only.
