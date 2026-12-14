# Historical Wave 11 evidence
PR #8 head 2f05609524b2c10e830c3682be0b27aa231819a4.
[Wrapper CI 49419879783](https://github.com/Pierreg99/CryPG-Wrapper/actions/runs/49419879783): Ubuntu 152117210851 and Windows 152117211372 completed successfully; macOS 152117211251 queued. Linux log explicitly confirms Three.js Object3D scene graph and WASM ABI smoke, Graphics probe backend: WEBGL2 · PASS · hardware UNKNOWN, Android APK manifest and embedded ARM64 library hashes verified, LuaJIT and PostgreSQL private-socket permission smoke. Dart/Zig NOT_RUN; Android emulator BLOCKED: preinstalled emulator image or KVM unavailable. No iOS or physical-device execution. Combined package inventory archive passed. Artifact API snapshot (ZIPs, not raw binaries):
- crypg-android-arm64-libs: 16825195450; head 2f05609524b2c10e830c3682be0b27aa231819a4; expired false
- crypg-android-debug-apk: 16824415545; head 2f05609524b2c10e830c3682be0b27aa231819a4; expired false
- crypg-combined-package-inventory: 16824141011; head 2f05609524b2c10e830c3682be0b27aa231819a4; expired false
- crypg-dependency-inventories: 16823975599; head 2f05609524b2c10e830c3682be0b27aa231819a4; expired false
- crypg-mcp-dependency-inventory: 16822717037; head 2f05609524b2c10e830c3682be0b27aa231819a4; expired false
[Extended verification 49419879694](https://github.com/Pierreg99/CryPG-Wrapper/actions/runs/49419879694), job 152117203968 success: signed Linux sandbox roundtrip; host marker hidden, host loopback inaccessible, tmp write denied, tampering rejected. 8931301 ABI fuzz executions in 21s, cov 26, ft 27, final RSS 275 MB; no failure in this run.
Scoped new acceptance: 078 Three.js scene-graph binding (not all engines). 080 stays partial because hardware acceleration is unknown; 079 basic capability contract remains partial; 082 independent sandbox review open; 096 hashes are not signed provenance. New Wave 12 regression pending. No release approval.
