"""Allowlisted version observations only; no environment dump or host IDs."""
import json
import shutil
import subprocess
commands={"rustc":["rustc","--version"],"cargo":["cargo","--version"],"node":["node","--version"],
          "npm":["npm","--version"],"python":["python3","--version"],"java":["java","-version"],
          "postgres":["pg_config","--version"],"luajit":["luajit","-v"],"swift":["swiftc","--version"],
          "dart":["dart","--version"],"zig":["zig","version"],"xcode":["xcodebuild","-version"]}
out={}
for name,cmd in commands.items():
    if not shutil.which(cmd[0]):out[name]={"status":"NOT_FOUND"};continue
    try:
        p=subprocess.run(cmd,capture_output=True,text=True,timeout=5,check=False)
        out[name]={"status":"OBSERVED","version":(p.stdout or p.stderr).splitlines()[0][:256]} if p.returncode==0 and (p.stdout or p.stderr) else {"status":"FAILED"}
    except (OSError,subprocess.TimeoutExpired):out[name]={"status":"FAILED"}
print(json.dumps({"schema":1,"tools":out},indent=2))
