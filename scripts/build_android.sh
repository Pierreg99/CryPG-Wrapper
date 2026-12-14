#!/usr/bin/env bash
# Build arm64 Android JNI libraries; no APK or signing.
set -euo pipefail
export ANDROID_NDK_HOME="${ANDROID_NDK_HOME:-${ANDROID_NDK_LATEST_HOME:-${ANDROID_NDK_ROOT:-}}}"
: "${ANDROID_NDK_HOME:?Set ANDROID_NDK_HOME to an installed NDK}"
root="$(cd "$(dirname "$0")/.." && pwd)"
cd "$root"
tool="$ANDROID_NDK_HOME/toolchains/llvm/prebuilt/linux-x86_64/bin/aarch64-linux-android24-clang"
test -x "$tool"
rustup target add aarch64-linux-android --toolchain stable
export CARGO_TARGET_AARCH64_LINUX_ANDROID_LINKER="$tool"
cargo +stable build --locked -p wrapper-core --target aarch64-linux-android --release
out=target/android-jni/arm64-v8a
mkdir -p "$out"
cp target/aarch64-linux-android/release/libwrapper_core.so "$out/"
"$tool" -shared -fPIC -Iinclude bindings/java/jni.c -L"$out" -lwrapper_core -o "$out/libcrypg_jni.so"
test -s "$out/libwrapper_core.so"
test -s "$out/libcrypg_jni.so"
"$ANDROID_NDK_HOME/toolchains/llvm/prebuilt/linux-x86_64/bin/llvm-readelf" -h "$out/libwrapper_core.so" "$out/libcrypg_jni.so"
sha256sum "$out/"*.so
