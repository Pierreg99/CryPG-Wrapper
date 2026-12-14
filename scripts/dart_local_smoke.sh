#!/usr/bin/env bash
# Bounded pinned SDK fallback; no global installation or pub network.
set -euo pipefail
cd "$(dirname "$0")/.."
if command -v dart >/dev/null; then compiler="$(command -v dart)"
else
  if [[ "$(uname -m)" != x86_64 ]]; then echo "BLOCKED: Dart fallback is Linux x86_64 only"; exit 0; fi
  tmp="$(mktemp -d)"
  trap 'rm -rf "$tmp"' EXIT
  file=dartsdk-linux-x64-release.zip
  digest=6712007d16203f8928b402800ded0e92357426b83b02417d1573db9cc88b75c4
  url="https://storage.googleapis.com/dart-archive/channels/stable/release/3.10.8/sdk/$file"
  if ! curl --fail --silent --show-error --location --proto '=https' --proto-redir '=https' --connect-timeout 10 --max-time 100 --max-filesize 300000000 -o "$tmp/$file" "$url"; then
    echo "BLOCKED: pinned Dart SDK archive unavailable"; exit 0
  fi
  (cd "$tmp" && printf '%s  %s\n' "$digest" "$file" | sha256sum -c -)
  unzip -q "$tmp/$file" -d "$tmp"
  compiler="$tmp/dart-sdk/bin/dart"
  "$compiler" --version 2>&1 | grep -F '3.10.8'
  mkdir -p target
  printf '%s  %s\n' "$digest" "$file" > target/dart-archive-sha256.txt
fi
"$compiler" --version
timeout 30 "$compiler" tests/dart_smoke.dart "$PWD/target/debug/libwrapper_core.so"
