# Wave 6 evidence — historical commit only
PR #5 head b86ffaf94356733148089adec7b3f4738a185835; [run 49413376890](https://github.com/Pierreg99/CryPG-Wrapper/actions/runs/49413376890).
Windows job 152094398365 passed. Ubuntu job 152094398923 failed solely at official MCP SDK stdio smoke: ListToolsResult requires cacheScope and ttlMs. Remaining independent steps C# and Kotlin passed. macOS 152094398866 queued. Network, Chromium, previous regression, Android AArch64 native build, debug APK packaging and signature verification (v2 and v3), and negative sandbox test passed. Positive sandbox and libFuzzer not executed.
Archives from GitHub artifact API:
- Android debug APK ZIP ID 16817349282, 207976 bytes, digest sha256:964a1081470193da54130b336cc0da6162bb9facd1abb94351a18dd68d0e4a7b.
- ARM64 libs ZIP ID 16817219405, 196137 bytes, digest sha256:533591973c7416ca21833768a08d99a7dd5bf8ea33d47d97e2466ee698ea07a3.
- Dependency inventories ZIP ID 16818677387, 990 bytes, digest sha256:a07e19521c3ce3da09aa23e384e7293994a9f73ac478e6a16bccc5bf25f7b6c2.
Archives expire Dec 21 2026; digest is ZIP archive digest, not raw APK. Device tests NOT_RUN. Historical phases 025,027 newly accepted (host runtime only). Existing 46 historical scoped checks regressed successfully in their relevant steps. No full green matrix or production approval.
