"""Opt-in positive runtime gate. Requires Linux bwrap/user namespaces."""
import base64
import pathlib
import subprocess
import tempfile
from adapters.plugin_verify import payload
from adapters.native_sandbox import run_signed_add
artifact=pathlib.Path("target/debug/crypg-wrap").read_bytes()
value={"name":"local_add","version":1,"capability":"local"}
with tempfile.TemporaryDirectory() as d:
    p=pathlib.Path(d)
    subprocess.run(["openssl","genpkey","-algorithm","ED25519","-out",str(p/"key")],check=True)
    public=subprocess.check_output(["openssl","pkey","-in",str(p/"key"),"-pubout"])
    (p/"payload").write_bytes(payload(value,artifact))
    signature=base64.b64encode(subprocess.check_output(["openssl","pkeyutl","-sign","-inkey",str(p/"key"),"-rawin","-in",str(p/"payload")])).decode()
    assert run_signed_add(value,artifact,signature,public,20,22)==42
print("Signed Linux sandbox roundtrip passed")
