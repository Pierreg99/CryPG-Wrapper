"""CycloneDX inventory of installed Python packages in integration venv."""
import importlib.metadata as m
import json
from urllib.parse import quote
components=[]
for d in sorted(m.distributions(),key=lambda d:(d.metadata.get("Name") or "").lower()):
    name=d.metadata.get("Name")
    if name:components.append({"type":"library","name":name,"version":d.version,"purl":"pkg:pypi/"+quote(name.lower())+"@"+quote(d.version)})
print(json.dumps({"bomFormat":"CycloneDX","specVersion":"1.5","version":1,"components":components},indent=2))
