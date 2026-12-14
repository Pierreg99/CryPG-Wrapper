"""Unsigned build evidence; never a signature, attestation or release approval."""
import hashlib
import json
import os
import pathlib
import re
import subprocess
import sys
def sha(p):
    with p.open("rb") as f:return hashlib.file_digest(f,"sha256").hexdigest()
def evidence(paths,checkout,run,attempt):
    if not re.fullmatch(r"[a-f0-9]{40}",checkout):raise ValueError("checkout SHA")
    if not run.isdigit() or not attempt.isdigit():raise ValueError("run identity")
    items=[]
    root=pathlib.Path.cwd().resolve()
    for arg in paths:
        p=pathlib.Path(arg).resolve(strict=True)
        if not p.is_file():raise ValueError("file required")
        rel=p.relative_to(root).as_posix()
        items.append({"path":rel,"bytes":p.stat().st_size,"sha256":sha(p)})
    if len({x["path"] for x in items})!=len(items):raise ValueError("duplicate paths")
    return {"schema":1,"kind":"unsigned-build-evidence","checkout_sha":checkout,
            "run_id":run,"run_attempt":attempt,"artifacts":sorted(items,key=lambda x:x["path"]),
            "release_approved":False}
if __name__=="__main__":
    checkout=subprocess.check_output(["git","rev-parse","HEAD"],text=True).strip()
    if checkout!=os.environ["GITHUB_SHA"]:raise SystemExit("checkout mismatch")
    print(json.dumps(evidence(sys.argv[1:],checkout,os.environ["GITHUB_RUN_ID"],os.environ["GITHUB_RUN_ATTEMPT"]),indent=2))
