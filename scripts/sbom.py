"""Generate dependency inventory in CycloneDX JSON from Cargo.lock."""
import json
import pathlib
import tomllib
root=pathlib.Path(__file__).resolve().parents[1]
lock=tomllib.loads((root/"Cargo.lock").read_text())
components=[{"type":"library","name":p["name"],"version":p["version"],"purl":"pkg:cargo/"+p["name"]+"@"+p["version"]} for p in lock["package"]]
print(json.dumps({"bomFormat":"CycloneDX","specVersion":"1.5","version":1,"components":components},indent=2))
