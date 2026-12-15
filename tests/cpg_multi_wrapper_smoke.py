"""Real trusted native build -> multi-target CPG -> install -> ABI matrix.
Ephemeral test-only key; public contract only; no release signatures.
"""
import importlib.util
import json
import pathlib
import shutil
import subprocess
import sys
import tempfile
root=pathlib.Path.cwd()
tool=pathlib.Path(sys.argv[1]).resolve(strict=True)
spec=importlib.util.spec_from_file_location("cpg_multi",tool)
cpg=importlib.util.module_from_spec(spec);spec.loader.exec_module(cpg)
openssl=shutil.which("openssl")
if not openssl:raise RuntimeError("OpenSSL prerequisite")
host=cpg.host()
name={"linux":"libwrapper_core.so","windows":"wrapper_core.dll","macos":"libwrapper_core.dylib"}[host.split("-")[0]]
built=root/"target/debug"/name
with tempfile.TemporaryDirectory() as d:
    p=pathlib.Path(d);payload=p/"native";payload.mkdir()
    shutil.copy2(built,payload/name)
    portable=p/"portable";portable.mkdir();(portable/"README.txt").write_text("Portable fixture")
    cfg=p/"package.json";cfg.write_text(json.dumps({"id":"crypg.wrapper","version":"0.1.0","variants":{host:{"source":"native","kind":"library","entry":None},"any-any":{"source":"portable","kind":"data","entry":None}}}))
    key=p/"test-private";pub=p/"test-public";unsigned=p/"wrapper.unsigned";final=p/"wrapper.cpg"
    cpg.openssl(openssl,"genpkey","-algorithm","ED25519","-out",key)
    cpg.openssl(openssl,"pkey","-in",key,"-pubout","-out",pub)
    cpg.pack(cfg,unsigned,openssl,pub)
    _,raw,_,_=cpg.read_package(unsigned,False)
    msg=p/"manifest";msg.write_bytes(raw);sig=p/"sig"
    cpg.openssl(openssl,"pkeyutl","-sign","-inkey",key,"-rawin","-in",msg,"-out",sig)
    cpg.seal(unsigned,final,sig.read_bytes(),openssl,pub)
    receipt=cpg.install(final,p/"installed",openssl,pub)
    assert receipt["target"]==host and not receipt["executed"]
    installed=p/"installed"/name
    assert installed.read_bytes()==built.read_bytes()
    subprocess.run([sys.executable,str(root/"tests/abi_matrix.py"),str(installed)],check=True,timeout=15)
    print("CPG v2 real native Wrapper library roundtrip passed:",host)
