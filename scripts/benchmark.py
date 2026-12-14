"""Bounded local benchmark; output actual samples, no invented baselines."""
import json
import pathlib
import statistics
import subprocess
import sys
binary=pathlib.Path(sys.argv[1]).resolve(strict=True)
samples=[]
for _ in range(5):
    raw=subprocess.check_output([str(binary),"benchmark"],timeout=5,text=True)
    values=dict(x.split("=",1) for x in raw.split())
    if int(values["checksum"])!=5000050000 or int(values["iterations"])!=100000:raise ValueError("benchmark integrity")
    samples.append(int(values["elapsed_ns"]))
print(json.dumps({"iterations":100000,"samples_ns":samples,"median_ns":statistics.median(samples)}))
