#!/usr/bin/env bash
# Explicitly select a disposable ARM64 test device/emulator. Installs debug APK.
set -euo pipefail
: "${ANDROID_SERIAL:?Select an authorized ARM64 test device with ANDROID_SERIAL}"
apk="${1:-target/android-apk/crypg-debug.apk}"
test -f "$apk"
adb -s "$ANDROID_SERIAL" wait-for-device
adb -s "$ANDROID_SERIAL" shell getprop ro.product.cpu.abilist | grep -q arm64-v8a
adb -s "$ANDROID_SERIAL" shell getprop ro.build.version.sdk
adb -s "$ANDROID_SERIAL" install -r "$apk"
adb -s "$ANDROID_SERIAL" shell am start -W -n crypg.demo/.MainActivity
trap 'adb -s "$ANDROID_SERIAL" shell am force-stop crypg.demo >/dev/null 2>&1 || true' EXIT
for i in 1 2 3 4 5; do
  adb -s "$ANDROID_SERIAL" shell uiautomator dump /data/local/tmp/crypg-smoke.xml >/dev/null
  xml="$(adb -s "$ANDROID_SERIAL" shell cat /data/local/tmp/crypg-smoke.xml)"
  if grep -Fq 'CryPG Wrapper ABI: 42' <<<"$xml"; then
    echo "Android ABI device smoke passed"
    exit 0
  fi
  sleep 1
done
echo "Expected ABI result not found" >&2
exit 1
