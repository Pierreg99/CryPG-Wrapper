"""Observed installed Debian packages only, no full dependency or file graph."""
import json
import subprocess
from urllib.parse import quote
raw=subprocess.check_output(["dpkg-query","-W","-f=${db:Status-Status}\t${Package}\t${Version}\t${Architecture}\n"],text=True,timeout=15)
components=[]
for line in raw.splitlines():
    status,name,version,arch=line.split("\t")
    if status!="installed":continue
    ref="pkg:deb/"+quote(name,safe="")+"@"+quote(version,safe="")+"?arch="+quote(arch,safe="")
    components.append({"type":"library","name":name,"version":version,"purl":ref,"bom-ref":ref})
print(json.dumps({"bomFormat":"CycloneDX","specVersion":"1.5","version":1,"components":sorted(components,key=lambda x:x["bom-ref"])},indent=2))
