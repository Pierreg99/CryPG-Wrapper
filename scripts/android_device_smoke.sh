#!/usr/bin/env bash
# Authorized disposable test device only; installs debug APK.
set -euo pipefail
: "${ANDROID_SERIAL:?Select an authorized disposable ARM64 test device}"
apk="${1:-target/android-apk/crypg-debug.apk}"
test -f "$apk"
command -v adb >/dev/null
command -v timeout >/dev/null
if [[ -n "${APK_SHA256:-}" ]]; then
  [[ "$APK_SHA256" =~ ^[a-fA-F0-9]{64}$ ]]
  printf '%s  %s\n' "$APK_SHA256" "$apk" | sha256sum -c -
fi
device(){ timeout 30 adb -s "$ANDROID_SERIAL" "$@"; }
device wait-for-device
[[ "$(device shell getprop sys.boot_completed | tr -d '\r')" == 1 ]]
abi="${ANDROID_ABI:-arm64-v8a}"
case "$abi" in arm64-v8a|x86_64) ;; *) exit 2;; esac
device shell getprop ro.product.cpu.abilist | tr -d '\r' | tr ',' '\n' | grep -Fx "$abi"
device shell getprop ro.build.version.sdk
dump="/data/local/tmp/crypg-smoke-$$.xml"
cleanup(){ device shell rm -f "$dump" >/dev/null 2>&1 || true; device shell am force-stop crypg.demo >/dev/null 2>&1 || true; }
trap cleanup EXIT
device install -r "$apk"
device shell am start -W -n crypg.demo/.MainActivity
for i in 1 2 3 4 5; do
  device shell uiautomator dump "$dump" >/dev/null
  xml="$(device shell cat "$dump")"
  if grep -Fq 'CryPG Wrapper ABI: 42 | overflow rejected' <<<"$xml"; then
    echo "Android ABI and overflow device smoke passed"
    exit 0
  fi
  sleep 1
done
echo "Expected ABI and overflow result not found" >&2
exit 1
