#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p target
if ! command -v pkg-config >/dev/null || ! pkg-config --exists egl glesv2; then
  echo 'BLOCKED: EGL/GLES development prerequisites missing'
  exit 0
fi
read -r -a flags <<< "$(pkg-config --cflags --libs egl glesv2)"
cc -std=c99 -Wall -Wextra tests/native_graphics.c -o target/native-graphics "${flags[@]}"
set +e
EGL_PLATFORM=surfaceless timeout 15 target/native-graphics | tee target/native-graphics.log
rc=${PIPESTATUS[0]}
set -e
if [[ "$rc" == 77 ]]; then exit 0; fi
exit "$rc"
