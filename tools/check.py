"""Offline integrity checks. No network or secret required."""

import re
from pathlib import Path
from urllib.parse import unquote, urlsplit

root = Path(__file__).resolve().parents[1]
errors = []
count = 0
for path in root.rglob("*.md"):
    if any(part in {".venv", ".git"} for part in path.parts):
        continue
    body = path.read_text(encoding="utf-8")
    for label, href in re.findall(r"\[([^\]]*)\]\(([^)]+)\)", body):
        count += 1
        link = urlsplit(href)
        if link.scheme:
            if link.scheme != "https" or re.search(
                r"(?i)(?:^|&)(?:token|xsec_token|vd_source|signature|x-amz-signature)=",
                link.query,
            ):
                errors.append((path, href, "check remote URL"))
        elif link.path:
            target = (path.parent / unquote(link.path)).resolve()
            if not target.is_relative_to(root) or not target.exists():
                errors.append((path, href, "missing or external local target"))
works = re.findall(
    r"^\| \[([^]]+)\]", (root / "README.md").read_text(encoding="utf-8"), re.MULTILINE
)
if len(works) != len(set(works)):
    errors.append("Duplicate work")
if errors:
    raise SystemExit(str(errors))
print(f"Checked {count} links and {len(works)} work titles.")
