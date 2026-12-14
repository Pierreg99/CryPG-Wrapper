"""Integrity and runtime smoke for the locally built trusted ZIP, not arbitrary uploads."""
import hashlib
import json
import pathlib
import subprocess
import sys
import tempfile
import zipfile

def verify(path,run_ui=False):
    with tempfile.TemporaryDirectory() as tmp,zipfile.ZipFile(path) as z:
        root=pathlib.Path(tmp)
        names=[i.filename for i in z.infolist() if not i.is_dir()]
        if len(names)!=len(set(names)) or len(names)!=6:raise ValueError("unexpected archive members")
        if any(i.file_size>32*1024*1024 for i in z.infolist()):raise ValueError("archive size limit")
        manifest=json.loads(z.read("MANIFEST.json"))
        lib=manifest["library"]
        if manifest["schema"]!=1 or lib not in {"libwrapper_core.so","libwrapper_core.dylib","wrapper_core.dll"}:raise ValueError("manifest")
        expected={"desktop/app.py","bindings/python/crypg.py","docs/BINDINGS.md","START.txt",lib}
        if set(names)!=expected|{"MANIFEST.json"} or set(manifest["files"])!=expected:raise ValueError("unexpected archive paths")
        for name in expected:
            data=z.read(name)
            if manifest["files"][name]!={"bytes":len(data),"sha256":hashlib.sha256(data).hexdigest()}:raise ValueError("hash mismatch")
            dest=root/name;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(data)
        cmd=[sys.executable,str(root/"desktop/app.py"),str(root/lib)]
        subprocess.run(cmd+["--self-test"],cwd=root,check=True,timeout=10)
        if run_ui:subprocess.run(cmd+["--ui-smoke"],cwd=root,check=True,timeout=15)
    print("Desktop ZIP membership and content hashes verified")
if __name__=="__main__":verify(sys.argv[1],len(sys.argv)==3 and sys.argv[2]=="--ui")
