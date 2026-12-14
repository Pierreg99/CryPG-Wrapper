"""Hash only explicitly supplied build output files, no credentials or environment dump."""
import hashlib
import json
import pathlib
import sys
def sha(p):
    with p.open("rb") as f:return hashlib.file_digest(f,"sha256").hexdigest()
files=[]
for arg in sys.argv[1:]:
    p=pathlib.Path(arg)
    if not p.is_file():raise SystemExit("artifact missing: "+arg)
    files.append({"path":p.as_posix(),"bytes":p.stat().st_size,"sha256":sha(p)})
print(json.dumps({"schema":1,"artifacts":files},indent=2))
