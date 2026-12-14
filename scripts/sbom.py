"""Cargo lock inventory, checksums when available, and exact dependency edges."""
import json
import pathlib
import tomllib
from urllib.parse import quote
root=pathlib.Path(__file__).resolve().parents[1]
packages=tomllib.loads((root/"Cargo.lock").read_text())["package"]
def ref(p):
    return "pkg:cargo/"+quote(p["name"],safe="")+"@"+quote(p["version"],safe="")
def resolve(dep):
    parts=dep.split(" ",2)
    candidates=[p for p in packages if p["name"]==parts[0] and (len(parts)<2 or p["version"]==parts[1])]
    if len(parts)==3:candidates=[p for p in candidates if p.get("source")==parts[2].strip("()")]
    if len(candidates)!=1:raise ValueError("ambiguous dependency: "+dep)
    return ref(candidates[0])
components=[]
edges=[]
for p in packages:
    item={"type":"library","name":p["name"],"version":p["version"],"purl":ref(p),"bom-ref":ref(p)}
    if "checksum" in p:item["hashes"]=[{"alg":"SHA-256","content":p["checksum"]}]
    components.append(item)
    edges.append({"ref":ref(p),"dependsOn":sorted(resolve(dep) for dep in p.get("dependencies",[]))})
if len({c["bom-ref"] for c in components})!=len(components):raise ValueError("ambiguous package identity")
print(json.dumps({"bomFormat":"CycloneDX","specVersion":"1.5","version":1,"components":components,"dependencies":edges},indent=2))
