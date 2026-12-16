# Masterclass DE – Grundlagen
1. Rust installieren; `cargo test --workspace --locked` ausführen.
2. `cargo run -p wrapper-cli -- add 20 22`: geprüfte i32-Arithmetik.
3. `cargo build --workspace --locked`: Rust-Bibliothek und CLI.
4. `cargo run -p wrapper-cli -- generate c`: C-Header; C++ benötigt zusätzlich den C-Header.
5. Python: vertrauenswürdige absolute Bibliothek mit Wrapper laden; Linux: `python3 tests/python_smoke.py`.
6. `cargo run -p wrapper-cli -- benchmark`: Laufzeitmessung, kein Vergleichswert.
7. Registry und Policy: Netzwerk/Kosten standardmäßig verweigert; Einheiten sind kein Geldbudget.
Weitere Lektionen: siehe Roadmap; keine Behauptung vollständiger Plattformunterstützung.

## Vertiefung Wave 2
- Scalar-ABI: oberes Wort Status, unteres Wort int32. Siehe BINDINGS.md.
- Lokale Adapter: `python3 -m unittest discover -s tests -p test_adapters.py`.
- MCP-Subset: `python3 -m adapters.mcp_stdio`; keine externen Provider.
- WASM: `rustup target add wasm32-unknown-unknown`, `cargo build -p wrapper-core --target wasm32-unknown-unknown`, `node tests/wasm_smoke.mjs`.

## Welle 3: Sicherheit und Plattformen
Lokale HTTP-Authentifizierung, einmalige Provider-Freigabe, HMAC-Manifeste, Desktop-ZIP und mobile Build-Skripte: siehe [WAVE3](WAVE3.md). Tests verwenden ausschließlich Fake-Transport.

## Welle 4: Lieferkette und Protokolle
Starte `python3 -m adapters.mcp_modern_stdio` für den modernen MCP-Subset. Teste mit `python3 -m unittest discover -s tests -p test_wave4.py` nach dem Cargo-Build. Erzeuge eine Cargo-Inventarliste mit `python3 scripts/sbom.py` und einen lokalen Benchmark mit `python3 scripts/benchmark.py target/debug/crypg-wrap`. Keine Live-Freigabe ohne Kostenentscheidung. [Details](WAVE4.md).

## Welle 5: echte lokale Transporte
[WAVE5](WAVE5.md): GraphQL, gRPC und WebSocket auf Loopback, Browser-Smoke und NDK/Xcode-Builds. CI-Ergebnisse getrennt von Geräteabnahmen bewerten.

## Welle 6: Artefakte und reproduzierbare Prüfungen
[WAVE6](WAVE6.md): Android-Debug-APK, CI-Archive, Versionssnapshot und SDK-Smoke. Signierte Linux-Runtime und instrumentiertes Fuzzing nur mit manueller, begrenzter CI. Keine Geräte- oder Release-Freigabe.

## Welle 7: Abnahme statt Annahmen
[WAVE7](WAVE7.md): MCP-Cache-Pflichtfelder, echte APK-Archive, autorisierte ARM64-Geräteprüfung, SDK-Versionssnapshot und Host-ABI-Matrix. Fuzzing und Sandbox laufen nur bei relevanten Änderungen oder manuell.

## Welle 7: bestätigte SDK- und Fuzzing-Abnahme
[EVIDENCE-WAVE7](EVIDENCE-WAVE7.md) dokumentiert echte Ergebnisse. [Nachprüfung](WAVE7-FOLLOWUP.md): Hash-Lock je Runner, Sandbox-Negativtest und expliziter Android-Gerätetest. Keine vollständige Plattform- oder Release-Freigabe.

## Master-Welle 8
[Plattform- und Lieferkettenabnahme](WAVE8.md): XCFramework-Slices, optionaler x86_64-Emulator, Hash-Lock-Replay, zusätzliche Sprachprüfungen und Tastaturtests. [Federation-Handoff](FEDERATION-WAVE8.json). Keine Gerätefreigabe ohne Logs.

## Master-Welle 9
[WAVE9](WAVE9.md): Persistente lokale Vektorsuche, parametrisierte PostgreSQL-Schnittstelle, JSON-Projektimport/-export und kombinierte Paket-SBOM. Keine externe Embedding-API oder Gerätefreigabe.

## Master-Welle 10
[WAVE10](WAVE10.md): lokaler PostgreSQL-Cluster ohne TCP, Vektorkapazität, Game-State-WASM, Hardware-Vertrag und Toolchain-Inventar. Keine Geräte- oder Produktionsfreigabe ohne Nachweise.

## Master-Welle 11
[WAVE11](WAVE11.md): Three.js-Szenengraph, lokaler WebGL2-Readback, CPU-Referenz-Fallback, APK-Integrität und Sandbox-Schreibschutz. Keine Hardware- oder Gerätefreigabe ohne Nachweis.

## Master-Welle 12
[WAVE12](WAVE12.md): Desktop-ZIP-Integrität, native Selbsttests, optionaler Tk-GUI-Test, Zig mit festem Archivhash, Cargo-Abhängigkeitsgraph und Hardware-ABI-Vertrag.

## Astra Master-Welle 13
[WAVE13](WAVE13.md): nativer EGL/GLES-Readback, Dart-SDK-Prüfung mit festem Hash und unsignierte Build-Nachweise. Hardwarebeschleunigung bleibt unbekannt.

## Astra Master-Welle 14
[WAVE14](WAVE14.md): EGL-Runtime ohne Header, explizite Library Ownership, Ed25519-Signaturprüfung und OS-Paketinventar. Keine vertrauenswürdige Release-Signatur ohne extern autorisierten Schlüssel.

## Astra Master-Welle 15
[WAVE15](WAVE15.md): isolierter iOS-Simulator, strikte Ed25519-Verifikation und SBOM-Abdeckungsbericht. Keine Produktionssignatur oder Gerätefreigabe ohne Nachweis.

## Astra Master-Welle 16
[CPG-Programmformat](CPG-INTEGRATION.md) und [WAVE16](WAVE16.md): echte Wrapper-Bibliothek paketieren, Testsignatur, Integrität, Installation und ABI-Abnahme. Produktive Schlüssel bleiben extern.

## CPG-Programmformat
[CPG-Integration](CPG-INTEGRATION.md): kompiliertes Programm oder Bibliothek als Zielplattform-Variante verpacken, extern autorisiert signieren, prüfen und ohne Auto-Start installieren.

Wave 16 Nachtrag: iOS-Bootdiagnostik, versionsgleicher EGL-Paket-Fallback aus vorhandenen APT-Indizes und Studio-Fokus-/Viewport-Test. CPG-Testsignaturen sind keine Produktionsfreigabe.

## Welle 17
[Wave 17](WAVE17.md): unabhängige CPG-Abnahme, tatsächlicher Simulator-App-Nachweis und begrenzte APT-Metadatenfehlerbehandlung.

## Welle 18
[Wave 18](WAVE18.md): CPG-Runtime auf drei Desktop-Systemen, Auswahl installierter iOS-Runtimes und versionsgleiche EGL-Abhängigkeiten. Keine Produktionsfreigabe.
