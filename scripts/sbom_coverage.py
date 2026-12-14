"""Record actual inventory coverage. Missing ecosystems are not silently complete."""
import json
import pathlib
import sys
root=pathlib.Path(sys.argv[1])
sources={"cargo":"sbom.cdx.json","python":"python-sbom.cdx.json","mcp":"mcp-sbom.cdx.json","npm":"npm-sbom.cdx.json","postgres":"postgres-sbom.cdx.json","debian":"os-packages.cdx.json"}
out={}
for name,file in sources.items():
    p=root/file
    if not p.is_file():out[name]={"status":"NOT_RUN"};continue
    data=json.loads(p.read_text())
    refs=[c.get("bom-ref",c.get("purl")) for c in data["components"]]
    if data["bomFormat"]!="CycloneDX" or not all(refs) or len(set(refs))!=len(refs):raise ValueError("invalid inventory: "+name)
    out[name]={"status":"OBSERVED","components":len(refs),"dependency_edges_present":"dependencies" in data}
for name in ("android_ndk","xcode","browser_runtime","fuzz_toolchain","os_file_graph"):
    out[name]={"status":"INCOMPLETE"}
print(json.dumps({"schema":1,"complete":False,"sources":out},indent=2))
