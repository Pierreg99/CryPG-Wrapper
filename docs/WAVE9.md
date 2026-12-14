# Master Wave 9 / Master-Welle 9
- Persistent SQLite exact cosine vector store (bounded, no embedding service) and caller-owned parameterized PostgreSQL lookup. PostgreSQL test is a mocked parameter contract, not live database acceptance.
- Studio explicit JSON export/import, schema and cycle validation, no external requests. Browser regression tests pending.
- Combined Cargo/Python/MCP package SBOM, plus npm TypeScript lock archive; full system/browser/NDK/Xcode and fuzz inventory not complete. TypeScript 5.9.3 intentionally pinned, installed into isolated target directory with lifecycle scripts disabled. LuaJIT nil input validation corrected; optional compiler availability remains a blocker.
- Sandbox read-only empty /tmp reduces writable storage; prior OS boundary evidence historical. Extended tests must rerun; not independently certified.
- Existing Android emulator workflow kept manual; no dispatch capability in current host, no KVM or image availability assumed. iOS and macOS remain queued. No administrator policy changes or additional paid runners.
DE: Keine Geräte- oder Produktionsfreigabe. PostgreSQL nur Vertragstest, Vektor-Speicher lokal. Neue Abnahmen erst nach CI.
