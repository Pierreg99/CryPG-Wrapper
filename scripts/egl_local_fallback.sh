#!/usr/bin/env bash
# Existing authenticated APT metadata only; no sudo, no global installation.
# On disposable Linux CI only. No driver installation or physical GPU claim.
set -euo pipefail
cd "$(dirname "$0")/.."
if [[ "$(uname -m)" != x86_64 ]] || ! command -v apt-get >/dev/null || ! command -v dpkg-deb >/dev/null; then
  echo "BLOCKED: EGL package fallback unavailable"; exit 0
fi
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
# Bound download and workspace size; package signatures/hashes checked by APT.
# Do not install or extract arbitrary packages or invoke maintainer scripts.
if ! (cd "$tmp" && ulimit -f 65536 && timeout 60 apt-get download libegl1 libgles2 libegl-mesa0 libgl1-mesa-dri); then
  echo "BLOCKED: EGL packages not available within download budget"; exit 0
fi
mkdir "$tmp/root"
for deb in "$tmp/"*.deb; do
  dpkg-deb -f "$deb" Package Version
  dpkg-deb -x "$deb" "$tmp/root"
done
mkdir -p target
(cd "$tmp" && sha256sum ./*.deb) > target/egl-package-hashes.txt
export LD_LIBRARY_PATH="$tmp/root/usr/lib/x86_64-linux-gnu${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"
export LIBGL_DRIVERS_PATH="$tmp/root/usr/lib/x86_64-linux-gnu/dri"
if [[ -f "$tmp/root/usr/share/glvnd/egl_vendor.d/50_mesa.json" ]]; then
  export __EGL_VENDOR_LIBRARY_FILENAMES="$tmp/root/usr/share/glvnd/egl_vendor.d/50_mesa.json"
fi
set +e
EGL_PLATFORM=surfaceless LIBGL_ALWAYS_SOFTWARE=1 timeout 15 python3 tests/native_graphics_runtime.py | tee target/native-graphics.log
rc=${PIPESTATUS[0]}
set -e
if [[ "$rc" == 77 ]]; then echo "BLOCKED: provisioned runtime still incomplete"; exit 0; fi
exit "$rc"
