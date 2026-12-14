"""Verify detached Ed25519 signature against an explicitly trusted public key.
No key generation, signing, network, automatic release or authority escalation.
"""
import hashlib
import json
import pathlib
import re
import subprocess
import sys

def verify(document,signature,key,root,expected_sha):
    root=pathlib.Path(root).resolve(strict=True)
    document=pathlib.Path(document).resolve(strict=True)
    signature=pathlib.Path(signature).resolve(strict=True)
    key=pathlib.Path(key).resolve(strict=True)
    if document.stat().st_size>1048576 or signature.stat().st_size!=64 or key.stat().st_size>4096:
        raise ValueError("signature input limits")
    raw=document.read_bytes()
    # Verify a private copy of the exact bytes parsed below; no document race.
    import tempfile
    with tempfile.TemporaryDirectory() as d:
        p=pathlib.Path(d)/"evidence.json";p.write_bytes(raw)
        proc=subprocess.run(["openssl","pkeyutl","-verify","-pubin","-inkey",str(key),"-rawin","-in",str(p),"-sigfile",str(signature)],capture_output=True,timeout=5)
        if proc.returncode:raise ValueError("signature invalid")
    data=json.loads(raw)
    if data["schema"]!=1 or data["kind"]!="unsigned-build-evidence" or data["release_approved"] is not False:
        raise ValueError("evidence schema")
    if not re.fullmatch(r"[a-f0-9]{40}",expected_sha) or data["checkout_sha"]!=expected_sha:
        raise ValueError("checkout mismatch")
    entries=data["artifacts"]
    if not isinstance(entries,list) or not 1<=len(entries)<=128:raise ValueError("artifact count")
    seen=set()
    for entry in entries:
        name=entry["path"]
        rel=pathlib.PurePosixPath(name)
        if rel.is_absolute() or ".." in rel.parts or "\\" in name or name in seen:
            raise ValueError("artifact path")
        seen.add(name)
        p=(root/rel).resolve(strict=True)
        p.relative_to(root)
        if not p.is_file() or p.stat().st_size!=entry["bytes"]:raise ValueError("artifact size mismatch")
        with p.open("rb") as stream:digest=hashlib.file_digest(stream,"sha256").hexdigest()
        if digest!=entry["sha256"]:raise ValueError("artifact hash mismatch")
    return len(entries)
if __name__=="__main__":
    if len(sys.argv)!=6:raise SystemExit("usage: verify_release_evidence.py evidence.json signature trusted-public.pem root expected-checkout")
    print("Detached evidence signature and hashes verified:",verify(*sys.argv[1:]))
