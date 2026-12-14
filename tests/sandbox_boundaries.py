"""Positive and negative observations for a benign signed probe only."""
import base64
import pathlib
import socket
import subprocess
import tempfile
from adapters.plugin_verify import payload
from adapters.native_sandbox import run_signed_add
value={"name":"local_add","version":1,"capability":"local"}
with tempfile.TemporaryDirectory() as d,socket.socket() as listener:
    p=pathlib.Path(d)
    marker=p/"host-only.txt"
    marker.write_text("benign test marker")
    listener.bind(("127.0.0.1",0));listener.listen(1)
    port=listener.getsockname()[1]
    binary=p/"probe"
    subprocess.run(["cc","-O2","-DHOST_MARKER="+chr(34)+str(marker)+chr(34),"-DHOST_PORT="+str(port),"tests/sandbox_boundary.c","-o",str(binary)],check=True)
    artifact=binary.read_bytes()
    # Host control must see the marker (exit 2); otherwise the probe is invalid.
    assert subprocess.run([str(binary),"add","20","22"],check=False).returncode==2
    subprocess.run(["openssl","genpkey","-algorithm","ED25519","-out",str(p/"key")],check=True)
    public=subprocess.check_output(["openssl","pkey","-in",str(p/"key"),"-pubout"])
    (p/"payload").write_bytes(payload(value,artifact))
    sig=base64.b64encode(subprocess.check_output(["openssl","pkeyutl","-sign","-inkey",str(p/"key"),"-rawin","-in",str(p/"payload")])).decode()
    assert run_signed_add(value,artifact,sig,public,20,22)==42
    try:run_signed_add(value,artifact+b"x",sig,public,20,22)
    except PermissionError:pass
    else:raise AssertionError("tampered artifact accepted")
print("Signed sandbox: host marker hidden, host loopback inaccessible, tmp write denied, tampering rejected")
