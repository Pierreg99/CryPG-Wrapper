"""CycloneDX 1.5 inventory and resolved dependency edges for the current Python venv."""
import importlib.metadata as m
import json
import re
from urllib.parse import quote
def normalize(name):return re.sub(r"[-_.]+","-",name).lower()
components={}
for d in m.distributions():
    name=d.metadata.get("Name")
    if not name:continue
    key=normalize(name)
    ref="pkg:pypi/"+quote(key)+"@"+quote(d.version)
    components[key]=(d,{"type":"library","name":name,"version":d.version,"purl":ref,"bom-ref":ref})
edges=[]
for key,(d,c) in sorted(components.items()):
    deps=set()
    # Inventory all installed declared dependency targets, including optional
    # extras that are installed. This is not a marker-evaluated graph.
    for req in d.requires or []:
        match=re.match(r"^([A-Za-z0-9_.-]+)",req)
        if match and normalize(match[1]) in components:
            deps.add(components[normalize(match[1])][1]["bom-ref"])
    edges.append({"ref":c["bom-ref"],"dependsOn":sorted(deps)})
print(json.dumps({"bomFormat":"CycloneDX","specVersion":"1.5","version":1,"components":[c for _,c in sorted(components.values(),key=lambda x:x[1]["bom-ref"])],"dependencies":edges},indent=2))
