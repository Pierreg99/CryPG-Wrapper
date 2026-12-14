# Security / Sicherheit
Prototype; not a sandbox. Only load trusted native libraries. Default policy denies network, paid calls and dynamic native loading. The budget counts abstract units, not currency. In-process adapters are trusted code and can bypass policy outside dispatch. No credential persistence or real external provider calls are implemented.
Report vulnerabilities privately through GitHub if enabled; do not post secrets.
DE: Keine fremden Bibliotheken laden. Keine Produktionsfreigabe ohne Prozessisolation, unabhängige Prüfung und Plattformtests.

Wave 2: local MCP tool allowlist, strict JSON parsing, local manifest and provider fixtures are not a process sandbox. No live provider calls. See docs/THREAT-MODEL.md.
