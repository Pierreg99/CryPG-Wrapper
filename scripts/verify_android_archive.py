"""Check debug APK membership and raw hashes against the locally generated manifest."""
import hashlib
import json
import pathlib
import sys
import zipfile
root=pathlib.Path(sys.argv[1]).resolve(strict=True)
manifest=json.loads((root/"build-manifest.json").read_text())
entries={pathlib.Path(e["path"]).name:e for e in manifest["artifacts"]}
assert set(entries)=={"crypg-debug.apk","libwrapper_core.so","libcrypg_jni.so"}
apk=root/"crypg-debug.apk"
assert apk.stat().st_size==entries[apk.name]["bytes"]
assert hashlib.sha256(apk.read_bytes()).hexdigest()==entries[apk.name]["sha256"]
with zipfile.ZipFile(apk) as z:
    names=z.namelist()
    assert len(set(names))==len(names)
    assert "classes.dex" in names and "AndroidManifest.xml" in names
    for name in ("libwrapper_core.so","libcrypg_jni.so"):
        data=z.read("lib/arm64-v8a/"+name)
        assert len(data)==entries[name]["bytes"]
        assert hashlib.sha256(data).hexdigest()==entries[name]["sha256"]
print("Android APK manifest and embedded ARM64 library hashes verified")
