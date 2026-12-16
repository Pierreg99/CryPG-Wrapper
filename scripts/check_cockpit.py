#!/usr/bin/env python3
"""Read-only validation of the managed documentation cockpit."""
from pathlib import Path
import re
import subprocess
import sys
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
def main():
    tracked = set(subprocess.check_output(["git", "ls-files", "-z"], cwd=ROOT).decode("utf-8").split("\0")) - {""}
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    block = readme.split("<!-- crypg-cockpit:start -->", 1)[1].split("<!-- crypg-cockpit:end -->", 1)[0]
    docs = [ROOT / "docs/cockpit" / (name + ".md") for name in ("ROADMAP","PROGRESS","PLAN","HANDOFF","HANDOVER","SCRIPTS")]
    errors = []
    for path, content in [(ROOT / "README.md", block)] + [(p, p.read_text(encoding="utf-8")) for p in docs]:
        for link in re.findall(r"\]\(([^)]+)\)", content):
            if "://" in link or link.startswith("#"):
                continue
            target = (path.parent / link.split("#", 1)[0]).resolve()
            if not target.is_relative_to(ROOT) or not target.exists():
                errors.append(f"{path.name}: missing/unsafe target {link}")
    for path in (ROOT / "assets/cockpit").glob("*.svg"):
        tree = ET.parse(path)
        for node in tree.iter():
            if node.tag.rsplit("}",1)[-1] not in {"svg","title","desc","rect","path","text","g","circle"}:
                errors.append(f"{path.name}: unexpected SVG element")
            if any(k.rsplit("}",1)[-1].lower().startswith("on") or k.rsplit("}",1)[-1].lower() in {"href","style"} for k in node.attrib):
                errors.append(f"{path.name}: unsafe attribute")
    catalog = (ROOT / "docs/cockpit/SCRIPTS.md").read_text(encoding="utf-8")
    for p in tracked:
        if is_script(p) and f"]({ '../../' + p })" not in catalog:
            errors.append(f"Unlisted script/build entry: {p}")
    print("\n".join(errors) if errors else "Cockpit link, SVG and script inventory checks passed")
    return int(bool(errors))

def is_script(p):
    return p.startswith(("scripts/","tools/",".github/workflows/")) or bool(re.search(r"\.(py|sh|ps1|bat|cmd|js|mjs|cjs|ts|mts|rb|lua|php|pl|zsh|fish)$",p,re.I)) or p.rsplit("/",1)[-1] in {"Makefile","package.json","Cargo.toml","pyproject.toml","CMakeLists.txt","build.gradle","build.gradle.kts","Gemfile"}
if __name__ == "__main__":
    sys.exit(main())
