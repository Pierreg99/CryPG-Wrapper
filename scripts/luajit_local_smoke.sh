#!/usr/bin/env bash
# Bounded, unprivileged compiler provisioning from existing APT metadata.
set -euo pipefail
cd "$(dirname "$0")/.."
if command -v luajit >/dev/null; then
  luajit tests/lua_smoke.lua "$PWD/target/debug/libwrapper_core.so"
  exit
fi
if ! command -v apt-get >/dev/null || ! command -v dpkg-deb >/dev/null; then
  echo 'BLOCKED: APT tooling missing'; exit 0
fi
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
if ! (cd "$tmp" && timeout 60 apt-get download luajit libluajit-5.1-2 libluajit-5.1-common); then
  echo 'BLOCKED: LuaJIT packages not available from existing APT metadata'; exit 0
fi
mkdir "$tmp/root"
for deb in "$tmp/"*.deb; do
  dpkg-deb -x "$deb" "$tmp/root"
  dpkg-deb -f "$deb" Package Version
done
mkdir -p target
(cd "$tmp" && sha256sum ./*.deb) > target/luajit-package-hashes.txt
libdir="$(find "$tmp/root/usr/lib" -type f -name 'libluajit-5.1.so.*' -printf '%h\n' | sort -u | head -n 1)"
test -n "$libdir"
export LD_LIBRARY_PATH="$libdir${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"
"$tmp/root/usr/bin/luajit" -v
"$tmp/root/usr/bin/luajit" tests/lua_smoke.lua "$PWD/target/debug/libwrapper_core.so"
