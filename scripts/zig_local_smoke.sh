#!/usr/bin/env bash
# Pinned official Linux x86_64 Zig distribution, no system installation.
set -euo pipefail
cd "$(dirname "$0")/.."
if [[ "$(uname -m)" != x86_64 ]]; then echo "BLOCKED: Zig fallback supports x86_64 only"; exit 0; fi
if command -v zig >/dev/null; then compiler="$(command -v zig)"
else
  tmp="$(mktemp -d)"
  trap 'rm -rf "$tmp"' EXIT
  file=zig-x86_64-linux-0.15.2.tar.xz
  url="https://ziglang.org/download/0.15.2/$file"
  digest=02aa270f183da276e5b5920b1dac44a63f1a49e55050ebde3aecc9eb82f93239
  if ! curl --fail --silent --show-error --location --proto '=https' --proto-redir '=https' --connect-timeout 10 --max-time 100 --max-filesize 53733924 -o "$tmp/$file" "$url"; then
    echo "BLOCKED: pinned Zig archive unavailable"; exit 0
  fi
  test "$(wc -c < "$tmp/$file")" -eq 53733924
  (cd "$tmp" && printf '%s  %s\n' "$digest" "$file" | sha256sum -c -)
  tar -xJf "$tmp/$file" -C "$tmp" --no-same-owner --no-same-permissions
  compiler="$tmp/zig-x86_64-linux-0.15.2/zig"
  test "$("$compiler" version)" = 0.15.2
  mkdir -p target
  printf '%s  %s\n' "$digest" "$file" > target/zig-archive-sha256.txt
fi
"$compiler" version
export LD_LIBRARY_PATH="$PWD/target/debug${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"
timeout 90 "$compiler" test -lc -Ltarget/debug -lwrapper_core --dep wrapper -Mroot=tests/zig_smoke.zig -Mwrapper=bindings/zig/wrapper.zig
echo 'Zig native ABI smoke passed'
