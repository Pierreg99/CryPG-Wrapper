# Wave 7 historical evidence
Verified head: 0b3b1867909d3c7454a7f0bef0a395f2605ca64a, PR #5.
Initial Wave 6 failure: run 49413376890, Ubuntu job 152094398923: SDK ListToolsResult lacked cacheScope and ttlMs. The existing follow-up commit added private cache scope and zero TTL. Run [49413962419](https://github.com/Pierreg99/CryPG-Wrapper/actions/runs/49413962419), Ubuntu job 152096462204 and Windows 152096461686 both successful. macOS 152096462344 queued at inspection. Official SDK modern stdio smoke, C# P/Invoke, Kotlin JNI and both host ABI checks passed. Prior Linux regression, Chromium, loopback protocols, APK and artifact upload all passed. No device or iOS build evidence.
Archived ZIPs (not raw binary sizes/hashes), expire 2026-12-21:
- APK 16818918585, 207970 bytes, SHA-256 40a97b1ea42f78a2d06e8c979e0920ff02f1269371057a71feb6583f34211dfb
- ARM64 libraries 16819850776, 196137 bytes, SHA-256 45d0dc0012b083a2cdf15f119544222d3d39bf09e5a11120450d2424042dce7a
- Dependency inventory 16819442087; MCP inventory 16817774743.
Extended run [49413962524](https://github.com/Pierreg99/CryPG-Wrapper/actions/runs/49413962524), job 152096454121 success: signed Linux sandbox roundtrip and instrumented libFuzzer packed ABI. 8158781 executions in 21 seconds, cov 26, ft 27, final RSS 496 MB, no failure in that run. Fuzz log artifact 16820175222.
Scoped historical acceptance added: 050 MCP transport (official stdio plus prior HTTP subset, not full compliance), 060 tool authorization (allowlist and authenticated HTTP subset), 086 instrumented fuzz harness. 082 remains partial until negative OS-boundary checks and independent review, 072/073 device acceptance remains open, 020/087 macOS ABI absent. No release approval. No new tests claimed for the next commit.
