#!/usr/bin/env bash
# macOS/Xcode required; static device and simulator libraries only.
set -euo pipefail
cd "$(dirname "$0")/.."
for target in aarch64-apple-ios aarch64-apple-ios-sim; do
  rustup target add "$target"
  cargo build --locked -p wrapper-core --target "$target" --release
done
mkdir -p target/ios-headers
cp include/crypg_wrapper.h target/ios-headers/
xcodebuild -create-xcframework -library target/aarch64-apple-ios/release/libwrapper_core.a -headers target/ios-headers -library target/aarch64-apple-ios-sim/release/libwrapper_core.a -headers target/ios-headers -output target/CryPGNative.xcframework
