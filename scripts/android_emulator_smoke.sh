#!/usr/bin/env bash
# Manual, disposable hosted Linux emulator only. No host configuration changes.
set -euo pipefail
cd "$(dirname "$0")/.."
sdk="${ANDROID_HOME:-${ANDROID_SDK_ROOT:-}}"
: "${sdk:?Android SDK required}"
test -r /dev/kvm && test -w /dev/kvm || { echo "BLOCKED: KVM unavailable"; exit 1; }
image="system-images;android-35;google_apis;x86_64"
test -d "$sdk/system-images/android-35/google_apis/x86_64" || { echo "BLOCKED: installed API 35 x86_64 system image required"; exit 1; }
avdmanager="$sdk/cmdline-tools/latest/bin/avdmanager"
test -x "$avdmanager"
test -x "$sdk/emulator/emulator"
export ANDROID_ABI=x86_64
bash scripts/build_android.sh
bash scripts/package_android_apk.sh
export ANDROID_AVD_HOME="$(mktemp -d)"
export ANDROID_SERIAL=emulator-5556
if adb devices | grep -q "^emulator-5556[[:space:]]"; then
  rm -rf "$ANDROID_AVD_HOME"
  echo "BLOCKED: emulator port already in use"; exit 1
fi
cleanup(){
  if [[ -n "${pid:-}" ]]; then adb -s "$ANDROID_SERIAL" emu kill >/dev/null 2>&1 || true; fi
  if [[ -n "${pid:-}" ]]; then kill "$pid" >/dev/null 2>&1 || true; wait "$pid" 2>/dev/null || true; fi
  rm -rf "$ANDROID_AVD_HOME"
}
trap cleanup EXIT
echo no | "$avdmanager" create avd --name crypg-ci --package "$image"
"$sdk/emulator/emulator" -avd crypg-ci -port 5556 -no-window -no-audio -no-snapshot -wipe-data -gpu swiftshader_indirect >target/emulator.log 2>&1 &
pid=$!
timeout 120 adb -s "$ANDROID_SERIAL" wait-for-device
for i in $(seq 1 60); do
  if [[ "$(timeout 5 adb -s "$ANDROID_SERIAL" shell getprop sys.boot_completed | tr -d '\r')" == 1 ]]; then break; fi
  sleep 2
done
export APK_SHA256="$(cut -d' ' -f1 target/android-apk-x86_64/SHA256SUMS)"
bash scripts/android_device_smoke.sh target/android-apk-x86_64/crypg-debug.apk
