"""Linux-only signed native plugin prototype; no fallback to host execution.
Trusted operator supplies public key and Linux sandbox tools. No security certification.
"""
import os
import pathlib
import subprocess
import tempfile
from .plugin_verify import verify
from .local import add

def run_signed_add(value,artifact,signature,key,a,b):
    expected=add({"a":a,"b":b})
    if not verify(value,artifact,signature,key):raise PermissionError("plugin signature rejected")
    bwrap=pathlib.Path("/usr/bin/bwrap")
    prlimit=pathlib.Path("/usr/bin/prlimit")
    if os.name!="posix" or not bwrap.is_file() or not prlimit.is_file():
        raise PermissionError("required Linux sandbox unavailable")
    with tempfile.TemporaryDirectory() as d:
        root=pathlib.Path(d)
        empty=root/"empty"
        empty.mkdir(mode=0o500)
        binary=root/"plugin"
        binary.write_bytes(artifact);binary.chmod(0o500)
        cmd=[str(prlimit),"--as=268435456","--cpu=2","--fsize=8192","--nofile=64","--core=0","--",str(bwrap),
             "--unshare-all","--die-with-parent","--new-session","--cap-drop","ALL","--clearenv","--ro-bind",str(empty),"/tmp","--dev","/dev","--proc","/proc","--dir","/usr"]
        for lib in ("/lib","/lib64","/usr/lib","/usr/lib64"):
            if pathlib.Path(lib).is_dir():cmd.extend(["--ro-bind",lib,lib])
        cmd.extend(["--ro-bind",str(binary),"/plugin","--chdir","/tmp","--","/plugin","add",str(a),str(b)])
        with (root/"stdout").open("w+b") as out,(root/"stderr").open("w+b") as err:
            try:result=subprocess.run(cmd,stdout=out,stderr=err,stdin=subprocess.DEVNULL,timeout=4,env={},check=False)
            except (OSError,subprocess.TimeoutExpired) as exc:raise PermissionError("sandbox execution failed") from exc
            if result.returncode!=0:raise PermissionError("sandbox rejected execution")
            out.seek(0)
            if out.read(8193)!=str(expected).encode()+b"\n":raise ValueError("unexpected plugin output")
        return expected
