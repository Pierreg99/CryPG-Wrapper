"""Roundtrip real trusted Wrapper build through the public CPG contract.
Ephemeral local test key only; private release signer is not checked out.
"""
import ctypes
import os
import pathlib
import shutil
import subprocess
import sys
import tempfile
root=pathlib.Path.cwd()
tool=pathlib.Path(sys.argv[1]).resolve(strict=True)
openssl=shutil.which("openssl")
if not openssl:raise RuntimeError("OpenSSL prerequisite")
with tempfile.TemporaryDirectory() as d:
    p=pathlib.Path(d);payload=p/"payload";payload.mkdir()
    built=root/"target/debug/libwrapper_core.so"
    shutil.copy2(built,payload/built.name)
    def cpg(*args):subprocess.run([sys.executable,str(tool),*map(str,args)],check=True,timeout=60)
    cpg("pack",payload,p/"wrapper.unsigned","--package","crypg-wrapper","--version","0.1.0","--target","linux-x86_64")
    cpg("manifest",p/"wrapper.unsigned",p/"manifest")
    subprocess.run([openssl,"genpkey","-algorithm","ED25519","-out",str(p/"test-private")],check=True)
    subprocess.run([openssl,"pkey","-in",str(p/"test-private"),"-pubout","-out",str(p/"test-public")],check=True)
    subprocess.run([openssl,"pkeyutl","-sign","-inkey",str(p/"test-private"),"-rawin","-in",str(p/"manifest"),"-out",str(p/"sig")],check=True)
    cpg("seal",p/"wrapper.unsigned",p/"wrapper.cpg","--signature",p/"sig","--public-key",p/"test-public","--openssl",openssl)
    cpg("install",p/"wrapper.cpg",p/"installed","--public-key",p/"test-public","--openssl",openssl)
    installed=p/"installed"/built.name
    assert installed.read_bytes()==built.read_bytes()
    subprocess.run([sys.executable,str(root/"tests/abi_matrix.py"),str(installed)],check=True)
    print("CPG real Wrapper native library pack/sign/verify/install/ABI smoke passed")
