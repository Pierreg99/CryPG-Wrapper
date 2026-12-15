#!/usr/bin/env bash
# Existing authenticated APT metadata only; no sudo, no global installation.
# On disposable Linux CI only. No driver installation or physical GPU claim.
set -euo pipefail
cd "$(dirname "$0")/.."
if [[ "$(uname -m)" != x86_64 ]] || ! command -v apt-get >/dev/null || ! command -v dpkg-deb >/dev/null || ! command -v apt-cache >/dev/null; then
  echo "BLOCKED: EGL package fallback unavailable"; exit 0
fi
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
# Bound download and workspace size; package signatures/hashes checked by APT.
# Do not install or extract arbitrary packages or invoke maintainer scripts.
download(){ (cd "$tmp" && ulimit -f 65536 && timeout 30 apt-get -o Acquire::Retries=0 download "$@"); }
if ! download libegl1 libgles2 libegl-mesa0 libgl1-mesa-dri; then
  # A stale mirror candidate may return HTTP 404. One other matching indexed
  # Mesa version is allowed; never mix driver versions or bypass authentication.
  if ! policy="$(apt-cache policy libegl-mesa0 2>&1)"; then
    echo "BLOCKED: APT candidate metadata unavailable"; exit 0
  fi
  candidate="$(printf '%s\n' "$policy" | awk '/Candidate:/ && !found {print $2;found=1}')"
  alternative=""
  if ! versions="$(apt-cache madison libegl-mesa0 2>&1)"; then
    echo "BLOCKED: alternative APT metadata unavailable"; exit 0
  fi
  while IFS= read -r version; do
    if [[ -n "$version" && "$version" != "$candidate" ]] && apt-cache show "libgl1-mesa-dri=$version" >/dev/null 2>&1; then
      alternative="$version"; break
    fi
  done < <(printf '%s\n' "$versions" | awk -F"|" '{gsub(/^[ \t]+|[ \t]+$/,"",$2);print $2}')
  if [[ -z "$alternative" ]]; then echo "BLOCKED: no alternative indexed matching Mesa version"; exit 0; fi
  rm -f "$tmp/"*.deb
  echo "Trying one matching Mesa version from existing indexes: $alternative"
  if ! download libegl1 libgles2 "libegl-mesa0=$alternative" "libgl1-mesa-dri=$alternative"; then
    echo "BLOCKED: alternate EGL packages unavailable"; exit 0
  fi
fi
mkdir "$tmp/root"
for deb in "$tmp/"*.deb; do
  name="$(dpkg-deb -f "$deb" Package)"
  version="$(dpkg-deb -f "$deb" Version)"
  arch="$(dpkg-deb -f "$deb" Architecture)"
  digest="$(sha256sum "$deb" | cut -d" " -f1)"
  metadata="$(apt-cache show "$name:$arch=$version")"
  if ! grep -Fx "SHA256: $digest" <<<"$metadata" >/dev/null; then
    echo "FAIL: indexed package digest mismatch" >&2; exit 1
  fi
  printf "%s %s %s %s\n" "$name" "$version" "$arch" "$digest"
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
