"""Package-lock inventory, not a complete runtime or toolchain SBOM."""
import json
import pathlib
import sys
from urllib.parse import quote
data=json.loads(pathlib.Path(sys.argv[1]).read_text())
components=[]
for path,package in sorted(data["packages"].items()):
    if not path:continue
    name=path.rsplit("node_modules/",1)[-1]
    version=package["version"]
    ref="pkg:npm/"+quote(name,safe="/")+"@"+quote(version,safe="")
    components.append({"type":"library","name":name,"version":version,"purl":ref,"bom-ref":ref})
print(json.dumps({"bomFormat":"CycloneDX","specVersion":"1.5","version":1,"components":components},indent=2))
