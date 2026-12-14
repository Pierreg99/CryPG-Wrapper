# Wave 6 / Welle 6
- Android debug APK built from local ARM64 JNI libraries using installed API 35 and build tools, ephemeral debug key, no internet permission. CI archive only, not a store release or device test. Existing iOS XCFramework gate retained, separate archive on success.
- Integration dependency versions frozen from Wave 5 install log; no package hashes or full platform lock. CI checks installed dependencies, captures freeze and Cargo/Python CycloneDX inventories. SDK v2.3.0 uses separate venv and actual stdio client; its transitive lock is pending.
- Signed native plugin Linux prototype requires bwrap and prlimit, isolated namespaces, read-only library mounts, no network namespace sharing, bounded memory/CPU/file output and timeout. No fallback. Requires independent review; not a certified sandbox. Positive sandbox and coverage-guided Rust libFuzzer checks are manual to bound runner use; no run claimed.
- CI artifacts: Android shared libraries and debug APK, local SBOM/lock snapshot, file checksums; iOS archive on successful macOS build. No credentials or private data in archive. Checksums are integrity records, not signed provenance.
- Remaining: full platform matrix, device/emulator tests, SDK/lock verification, signed provenance, independent security audit and release approval.
DE: Keine Live-KI-Aufrufe, keine Store-Veröffentlichung, keine Produktionsfreigabe. Historische Abnahmen nur für den dokumentierten Commit.

Additional language gates: C# .NET 8, Kotlin host JVM (explicit NOT_RUN if compiler missing), Swift macOS. No acceptance until logs exist. Fuzz/sandbox workflow is manual, and a newly added workflow may require default-branch registration before GitHub permits dispatch. No merge requested or performed.
