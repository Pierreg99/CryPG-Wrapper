"""Process boundary for trusted CLI only; not an OS sandbox."""
import pathlib
import subprocess
from .local import add
def isolated_add(binary,a,b):
    expected=add({"a":a,"b":b})
    path=pathlib.Path(binary)
    if not path.is_absolute() or not path.is_file():raise ValueError("trusted absolute CLI path")
    r=subprocess.run([str(path),"add",str(a),str(b)],capture_output=True,timeout=2,check=True,env={})
    if r.stdout!=str(expected).encode()+b"\n" and r.stdout!=str(expected).encode()+b"\r\n":raise ValueError("unexpected child response")
    return expected
