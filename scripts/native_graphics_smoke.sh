#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p target
if ! command -v pkg-config >/dev/null || ! pkg-config --exists egl glesv2; then
  echo 'EGL/GLES development prerequisites missing; trying runtime libraries'
  set +e
  EGL_PLATFORM=surfaceless timeout 15 python3 tests/native_graphics_runtime.py | tee target/native-graphics.log
  rc=${PIPESTATUS[0]}
  set -e
  if [[ "$rc" == 77 ]]; then bash scripts/egl_local_fallback.sh; exit $?; fi
  exit "$rc"
fi
read -r -a flags <<< "$(pkg-config --cflags --libs egl glesv2)"
cc -std=c99 -Wall -Wextra tests/native_graphics.c -o target/native-graphics "${flags[@]}"
set +e
EGL_PLATFORM=surfaceless timeout 15 target/native-graphics | tee target/native-graphics.log
rc=${PIPESTATUS[0]}
set -e
if [[ "$rc" == 77 ]]; then exit 0; fi
exit "$rc"
