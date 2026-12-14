"""Ed25519 verification via trusted OpenSSL binary; no plugin execution.
Public keys must be provisioned by the operator, not by the plugin.
"""
import base64
import hashlib
import json
import pathlib
import subprocess
import tempfile
from .local import manifest

def payload(value,artifact):
    if not isinstance(artifact,bytes) or len(artifact)>16*1024*1024: raise ValueError("artifact limit")
    return json.dumps({"manifest":manifest(value),"sha256":hashlib.sha256(artifact).hexdigest()},sort_keys=True,separators=(",",":")).encode()

def verify(value,artifact,signature_b64,public_key,*,openssl="/usr/bin/openssl"):
    if not pathlib.Path(openssl).is_absolute(): raise ValueError("trusted absolute OpenSSL path required")
    if not isinstance(signature_b64,str) or len(signature_b64)>100:return False
    if not isinstance(public_key,bytes) or len(public_key)>4096:return False
    try:
        sig=base64.b64decode(signature_b64,validate=True)
        if len(sig)!=64:return False
        data=payload(value,artifact)
        with tempfile.TemporaryDirectory() as d:
            root=pathlib.Path(d)
            for name,content in [("data",data),("sig",sig),("key",public_key)]: (root/name).write_bytes(content)
            r=subprocess.run([openssl,"pkeyutl","-verify","-pubin","-inkey",str(root/"key"),"-rawin","-in",str(root/"data"),"-sigfile",str(root/"sig")],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,timeout=3,check=False)
            return r.returncode==0
    except (ValueError,TypeError,OSError,subprocess.TimeoutExpired):return False
