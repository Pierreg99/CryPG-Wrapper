"""Build a local host bundle (zip, not installer)."""
import pathlib
import shutil
import sys
import tempfile
root=pathlib.Path(__file__).resolve().parents[1]
if len(sys.argv)!=2: raise SystemExit("usage: package_desktop.py <built trusted shared library>")
lib=pathlib.Path(sys.argv[1]).resolve(strict=True)
if lib.name not in {"libwrapper_core.so","libwrapper_core.dylib","wrapper_core.dll"}: raise SystemExit("unexpected library")
with tempfile.TemporaryDirectory() as d:
    p=pathlib.Path(d)
    for rel in ["desktop/app.py","bindings/python/crypg.py","docs/BINDINGS.md"]:
        dest=p/rel;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(root/rel,dest)
    shutil.copy2(lib,p/lib.name)
    (p/"START.txt").write_text("Run python desktop/app.py with the absolute path to the bundled library. Tkinter required. Trusted local bundle only.\n")
    (root/"target").mkdir(exist_ok=True)
    print(shutil.make_archive(str(root/"target/crypg-desktop"),"zip",d))
