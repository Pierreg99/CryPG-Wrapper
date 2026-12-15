# Astra Wave 17 / Welle 17
- Separate independent macOS CPG test from simulator readiness by ordering CPG before simulator. Existing CPG public pinned source and ephemeral signatures unchanged.
- Simulator: known booted-state data migration timeout permits one bounded real install/launch attempt on the same disposable simulator. No bypass of app result: PASS requires the exact native ABI sentinel. Other timeouts still fail. No runtime download or existing device change.
- EGL: guard APT metadata query failures, avoid early awk exit in pipefail, preserve exact package digest check. One existing-index matching-version alternative only. Missing metadata is BLOCKED, integrity failures remain FAIL. No global installation.
- Preserve Studio responsive checks, desktop ABI, strict Ed25519 and SBOM. Full SBOM, Linux GUI, Android runtime, independent review and trusted production signing remain open.
DE: Neue Reparaturen sind noch nicht abgenommen. Keine Veröffentlichung privater Inhalte oder Produktionssignatur.
