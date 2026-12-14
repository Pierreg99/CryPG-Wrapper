from pathlib import Path
import re
text = Path("docs/ROADMAP.md").read_text(encoding="utf-8")
ids = re.findall(r"^\| (\d{3}) \|", text, re.M)
assert ids == [f"{i:03d}" for i in range(1, 101)], ids
print("100 unique ordered roadmap phases")
