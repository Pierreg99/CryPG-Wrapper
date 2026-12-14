"""Check XCFramework declared slices, library files, headers and module maps."""
import pathlib
import plistlib
import subprocess
import sys
root=pathlib.Path(sys.argv[1]).resolve(strict=True)
data=plistlib.loads((root/"Info.plist").read_bytes())
seen=set()
for lib in data["AvailableLibraries"]:
    platform=lib["SupportedPlatform"]
    variant=lib.get("SupportedPlatformVariant","device")
    assert platform=="ios" and variant in ("device","simulator")
    assert lib["SupportedArchitectures"]==["arm64"]
    folder=root/lib["LibraryIdentifier"]
    binary=folder/lib["LibraryPath"]
    headers=folder/lib["HeadersPath"]
    assert binary.is_file() and (headers/"crypg_wrapper.h").is_file()
    assert (headers/"module.modulemap").is_file()
    arch=subprocess.check_output(["lipo","-archs",str(binary)],text=True).split()
    assert arch==["arm64"],arch
    seen.add(variant)
assert seen=={"device","simulator"} and len(data["AvailableLibraries"])==2
print("XCFramework device/simulator slice inspection passed")
