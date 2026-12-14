"""Verify detached Ed25519 signature against an explicitly trusted public key.
No key generation, signing, network, automatic release or authority escalation.
"""
import hashlib
import json
import pathlib
import re
import subprocess
import sys
import tempfile

def strict_object(pairs):
    out={}
    for key,value in pairs:
        if key in out:raise ValueError('duplicate JSON key')
        out[key]=value
    return out

def bounded(path,limit):
    with path.open('rb') as stream:data=stream.read(limit+1)
    if len(data)>limit:raise ValueError('signature input limits')
    return data

def verify(document,signature,key,root,expected_sha):
    root=pathlib.Path(root).resolve(strict=True)
    document=pathlib.Path(document).resolve(strict=True)
    signature=pathlib.Path(signature).resolve(strict=True)
    key=pathlib.Path(key).resolve(strict=True)
    raw=bounded(document,1048576)
    sig=bounded(signature,64)
    pub=bounded(key,4096)
    if len(sig)!=64:raise ValueError("signature length")
    # Pin trusted system OpenSSL; private copies prevent input replacement races.
    openssl="/usr/bin/openssl"
    with tempfile.TemporaryDirectory() as d:
        folder=pathlib.Path(d)
        p=folder/"evidence.json";p.write_bytes(raw)
        s=folder/"signature";s.write_bytes(sig)
        k=folder/"public.pem";k.write_bytes(pub)
        der=subprocess.run([openssl,"pkey","-pubin","-in",str(k),"-outform","DER"],capture_output=True,timeout=5)
        # RFC 8410 SubjectPublicKeyInfo for Ed25519 (OID 1.3.101.112).
        if der.returncode or len(der.stdout)!=44 or not der.stdout.startswith(bytes.fromhex("302a300506032b6570032100")):
            raise ValueError("Ed25519 public key required")
        proc=subprocess.run([openssl,"pkeyutl","-verify","-pubin","-inkey",str(k),"-rawin","-in",str(p),"-sigfile",str(s)],capture_output=True,timeout=5)
        if proc.returncode:raise ValueError("signature invalid")
    data=json.loads(raw,object_pairs_hook=strict_object)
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
        if rel.is_absolute() or ".." in rel.parts or "\\" in name or ":" in name or name!=rel.as_posix() or name in seen:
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
