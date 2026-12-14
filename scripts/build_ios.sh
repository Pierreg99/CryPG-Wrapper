#!/usr/bin/env bash
# macOS/Xcode required; static device and simulator libraries only.
set -euo pipefail
cd "$(dirname "$0")/.."
for target in aarch64-apple-ios aarch64-apple-ios-sim; do
  rustup target add "$target" --toolchain stable
  cargo +stable build --locked -p wrapper-core --target "$target" --release
done
mkdir -p target/ios-headers
cp include/crypg_wrapper.h target/ios-headers/
cat > target/ios-headers/module.modulemap <<'EOF'
module CryPGNative { header "crypg_wrapper.h" export * }
EOF
xcodebuild -create-xcframework -library target/aarch64-apple-ios/release/libwrapper_core.a -headers target/ios-headers -library target/aarch64-apple-ios-sim/release/libwrapper_core.a -headers target/ios-headers -output target/CryPGNative.xcframework
test -s target/CryPGNative.xcframework/Info.plist
find target/CryPGNative.xcframework -type f -name '*.a' -exec shasum -a 256 {} \;
python3 scripts/verify_xcframework.py target/CryPGNative.xcframework
