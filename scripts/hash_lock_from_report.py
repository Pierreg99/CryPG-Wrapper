"""Derive a wheel-specific hash lock from a successful pip install report.
Do not archive report URLs (they can contain private registry data).
"""
import argparse
import json
import pathlib
import re
def normalize(name):
    return re.sub(r"[-_.]+","-",name).lower()
def lock_lines(report, expected):
    pinned={}
    for line in expected.splitlines():
        line=line.strip()
        if not line or line.startswith("#"):continue
        match=re.fullmatch(r"([A-Za-z0-9_.-]+)==([A-Za-z0-9_.+!-]+)",line)
        if not match:raise ValueError("expected exact pins")
        name=normalize(match[1])
        if name in pinned:raise ValueError("duplicate expected package")
        pinned[name]=match[2]
    observed={}
    for item in report["install"]:
        name=normalize(item["metadata"]["name"])
        version=item["metadata"]["version"]
        info=item.get("download_info",{})
        if item.get("is_direct") or info.get("dir_info") or info.get("vcs_info"):raise ValueError("direct source not supported")
        digest=info.get("archive_info",{}).get("hashes",{}).get("sha256","")
        if not re.fullmatch(r"[a-fA-F0-9]{64}",digest):raise ValueError("missing SHA-256")
        if name in observed:raise ValueError("duplicate installed package")
        observed[name]=(version,digest.lower())
    if {n:v for n,(v,_) in observed.items()}!=pinned:raise ValueError("resolved packages differ from exact pins")
    return [f"{n}=={v} --hash=sha256:{h}" for n,(v,h) in sorted(observed.items())]
def main():
    p=argparse.ArgumentParser()
    p.add_argument("report",type=pathlib.Path)
    p.add_argument("expected",type=pathlib.Path)
    args=p.parse_args()
    print("# Wheel-specific hashes from pip install report; platform-specific.")
    print("\n".join(lock_lines(json.loads(args.report.read_text()),args.expected.read_text())))
if __name__=="__main__":main()
