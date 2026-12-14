#!/usr/bin/env bash
# Debug-only APK; no network permission, no release key, no publishing.
set -euo pipefail
cd "$(dirname "$0")/.."
sdk="${ANDROID_HOME:-${ANDROID_SDK_ROOT:-}}"
: "${sdk:?Android SDK required}"
jar="$sdk/platforms/android-35/android.jar"
test -f "$jar"
bt="$(find "$sdk/build-tools" -mindepth 1 -maxdepth 1 -type d | sort -V | tail -n 1)"
test -x "$bt/aapt2"
test -x "$bt/d8"
test -x "$bt/apksigner"
test -x "$bt/zipalign"
echo "Android SDK API 35; build tools: $(basename "$bt")"
abi="${ANDROID_ABI:-arm64-v8a}"
case "$abi" in arm64-v8a|x86_64) ;; *) exit 2;; esac
out="$PWD/target/android-apk"
if [[ "$abi" == x86_64 ]]; then out="$PWD/target/android-apk-x86_64"; fi
mkdir -p "$out"
stage="$(mktemp -d)"
trap 'rm -rf "$stage"' EXIT
mkdir -p "$stage/classes" "$stage/dex" "$stage/apk/lib/$abi"
javac -source 8 -target 8 -classpath "$jar" -d "$stage/classes" bindings/java/crypg/Wrapper.java mobile/android/app/MainActivity.java
mapfile -t classes < <(find "$stage/classes" -name '*.class' | sort)
"$bt/d8" --min-api 24 --lib "$jar" --output "$stage/dex" "${classes[@]}"
"$bt/aapt2" link -I "$jar" --manifest mobile/android/app/AndroidManifest.xml -o "$stage/apk/unsigned.apk"
cp "$stage/dex/classes.dex" "$stage/apk/"
cp target/android-jni/$abi/libwrapper_core.so target/android-jni/$abi/libcrypg_jni.so "$stage/apk/lib/$abi/"
(cd "$stage/apk" && zip -q -0 unsigned.apk classes.dex lib/$abi/*.so)
"$bt/zipalign" -f 4 "$stage/apk/unsigned.apk" "$stage/aligned.apk"
# Ephemeral debug key never leaves the temporary directory.
keytool -genkeypair -keystore "$stage/debug.p12" -storetype PKCS12 -storepass android -keypass android -alias debug -keyalg RSA -keysize 2048 -validity 30 -dname "CN=CryPG CI Debug" -noprompt
"$bt/apksigner" sign --ks "$stage/debug.p12" --ks-pass pass:android --key-pass pass:android --out "$out/crypg-debug.apk" "$stage/aligned.apk"
"$bt/apksigner" verify --verbose "$out/crypg-debug.apk"
"$bt/aapt2" dump badging "$out/crypg-debug.apk"
(cd "$out" && sha256sum crypg-debug.apk > SHA256SUMS)
