# Master Wave 11 / Master-Welle 11
- Three.js Object3D scene-graph bridge (version 0.180.0 deliberately pinned for the smoke test). Uses compiled WASM; tests local and world coordinate, overflow leaves state unchanged. Not a complete game engine or rendering integration.
- WebGL2 bounded 1-pixel clear/readback and explicit CPU reference fallback. Hardware acceleration UNKNOWN, no GPU vendor/device identifiers. Browser reports actual backend; fallback is not GPU acceptance.
- Signed Linux probe additionally tries to create a benign file in the read-only temporary mount. No new sandbox certification or broader permissions.
- APK integrity verification compares actual embedded ARM64 library bytes with build manifest and APK SHA-256. No signed provenance, store release or physical device claim.
- Keep existing PostgreSQL, emulator, iOS and language gates; no extra runner provisioning. Missing KVM, image, compiler, macOS or database tools are reported separately. Complete system SBOM, independent review, license and release approval remain open.
DE: Echte Three.js-Szenengraph-Abnahme und WebGL-Readback sind neue CI-Gates; ein CPU-Fallback gilt nicht als GPU-Abnahme. Kein ungeprüfter Merge.

Historical baseline: PostgreSQL 18.7 and LuaJIT actually passed at d5edb7b. Android emulator explicitly BLOCKED, Dart/Zig NOT_RUN, macOS queued. New tests do not alter runner policy. See EVIDENCE-WAVE11.md.
