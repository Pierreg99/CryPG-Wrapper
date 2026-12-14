# Master Wave 10 / Master-Welle 10
- Existing PostgreSQL server binaries only; disposable unprivileged cluster with private 0700 Unix socket, no TCP listener, temporary local trust authentication, separate read-only role, parameter binding and injection/permission tests. No production credentials, no global database changes. Psycopg 3.3.9 pinned for this test; version inventory, not hash-locked.
- Vector delete and capacity/update tests; generic framework-neutral game counter using real WASM ABI with overflow rollback. No Unity/Unreal/Godot integration claim. Hardware capability schema reports CPU/OS/architecture; GPU explicitly NOT_PROBED.
- Add npm package inventory and optional PostgreSQL inventory to combined CycloneDX output; allowlisted toolchain version observations separately. Full OS/NDK/Xcode/browser/fuzz dependency graph and signed provenance remain open.
- Android emulator attempt in existing Linux job only if KVM and preinstalled API35 image available; otherwise explicit BLOCKED; no privilege changes, no new runner, no SDK image installation. Existing manual workflow retained. iOS still requires macOS runner. Physical device separate.
- LuaJIT, Dart, Zig remain dependent on installed compiler; do not infer acceptance from green job. Existing TypeScript and Swift evidence retained.
DE: Keine produktive Datenbank, kein externer Dienst, keine Veröffentlichung oder automatische Zusammenführung. Neue Tests noch nicht abgenommen.

LuaJIT fallback: on the disposable Linux runner only, use existing APT metadata to download/extract packages without sudo or system installation, bounded to 60 seconds; record package versions and hashes. If metadata/packages are unavailable, explicitly BLOCKED. Dart/Zig remain installed-tool-only in this wave.
