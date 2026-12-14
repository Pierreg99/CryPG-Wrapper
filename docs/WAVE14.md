# Astra Master Wave 14 / Welle 14
- Native EGL/GLES runtime fallback via explicit Linux sonames when headers absent; real framebuffer readback if available; no software/hardware acceleration claim. Missing runtime libraries/context are BLOCKED; incorrect pixels fail.
- OwnedWrapper: trusted absolute local library, expected SHA-256, serialized calls, idempotent logical close and rejection after close. No dlclose guarantee, file replacement protection or sandbox. Native tests on existing host runners.
- Detached Ed25519 evidence verification against externally trusted public key; verify exact document, checkout and file hashes. CI ephemeral test key only, tamper negative tests, no key archived, no trusted release signature/attestation claimed. No new permissions.
- Debian installed package inventory extends package SBOM; not a full system dependency/file graph. Existing inventories retained.
- Existing GUI smoke retained; add optional Windows Tk GUI attempt when Tk is present. No runner privilege changes or emulator provisioning. iOS XCFramework built historically, device execution untested.
DE: Wave-13-Abnahmen sind historisch dokumentiert. Neue Tests noch nicht abgenommen. Keine Veröffentlichung, kein ungeprüfter Merge.
