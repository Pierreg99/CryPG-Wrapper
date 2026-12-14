"""Merge observed package inventories; refuse dangling graph references."""
import json
import pathlib
import sys
components={}
edges={}
for name in sys.argv[1:]:
    bom=json.loads(pathlib.Path(name).read_text())
    if bom.get("bomFormat")!="CycloneDX":raise ValueError("unexpected BOM")
    aliases={}
    for c in bom["components"]:
        ref=c.get("purl")
        if not ref:raise ValueError("missing package URL")
        aliases[c.get("bom-ref",ref)]=ref
        clean=dict(c,**{"bom-ref":ref})
        if ref in components and components[ref].get("version")!=clean.get("version"):raise ValueError("conflicting package")
        components[ref]=clean
        edges.setdefault(ref,set())
    for dep in bom.get("dependencies",[]):
        if dep["ref"] not in aliases or any(d not in aliases for d in dep["dependsOn"]):raise ValueError("dangling dependency")
        edges[aliases[dep["ref"]]].update(aliases[d] for d in dep["dependsOn"])
print(json.dumps({"bomFormat":"CycloneDX","specVersion":"1.5","version":1,"components":[components[k] for k in sorted(components)],"dependencies":[{"ref":k,"dependsOn":sorted(edges[k])} for k in sorted(edges)]},indent=2))
