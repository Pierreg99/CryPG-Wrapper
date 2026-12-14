#!/usr/bin/env bash
# Build one selected ABI; default ARM64, optional x86_64 emulator.
set -euo pipefail
export ANDROID_NDK_HOME="${ANDROID_NDK_HOME:-${ANDROID_NDK_LATEST_HOME:-${ANDROID_NDK_ROOT:-}}}"
: "${ANDROID_NDK_HOME:?Set ANDROID_NDK_HOME to an installed NDK}"
root="$(cd "$(dirname "$0")/.." && pwd)"
cd "$root"
case "${ANDROID_ABI:-arm64-v8a}" in
  arm64-v8a) target=aarch64-linux-android; clang=aarch64-linux-android24-clang; linker=CARGO_TARGET_AARCH64_LINUX_ANDROID_LINKER;;
  x86_64) target=x86_64-linux-android; clang=x86_64-linux-android24-clang; linker=CARGO_TARGET_X86_64_LINUX_ANDROID_LINKER;;
  *) echo "Unsupported ABI" >&2; exit 2;;
esac
abi="${ANDROID_ABI:-arm64-v8a}"
tool="$ANDROID_NDK_HOME/toolchains/llvm/prebuilt/linux-x86_64/bin/$clang"
test -x "$tool"
rustup target add "$target" --toolchain stable
export "$linker=$tool"
cargo +stable build --locked -p wrapper-core --target "$target" --release
out="target/android-jni/$abi"
mkdir -p "$out"
cp "target/$target/release/libwrapper_core.so" "$out/"
"$tool" -shared -fPIC -Iinclude bindings/java/jni.c -L"$out" -lwrapper_core -o "$out/libcrypg_jni.so"
test -s "$out/libwrapper_core.so"
test -s "$out/libcrypg_jni.so"
"$ANDROID_NDK_HOME/toolchains/llvm/prebuilt/linux-x86_64/bin/llvm-readelf" -h "$out/libwrapper_core.so" "$out/libcrypg_jni.so"
sha256sum "$out/"*.so
