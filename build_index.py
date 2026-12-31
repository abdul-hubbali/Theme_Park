"""Rebuild index.json from the theme folders."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).parent
ALLOWED = re.compile(r"theme\.(json|css)|[\w-]+\.(woff2|png|jpg)|[\w-]+\.txt")

themes = []
for folder in sorted(ROOT.iterdir()):
    if not (folder / "theme.json").is_file():
        continue
    if not re.fullmatch(r"[a-z][a-z0-9-]{0,30}", folder.name):
        raise SystemExit(f"Bad folder name: {folder.name} (use lower-case letters, digits, hyphens)")
    meta = json.loads((folder / "theme.json").read_text(encoding="utf-8"))
    for key in ("name", "button", "disclaimer"):
        if key not in meta:
            raise SystemExit(f"{folder.name}/theme.json is missing {key!r}")
    if not (folder / "theme.css").is_file():
        raise SystemExit(f"{folder.name} has no theme.css")
    files = sorted(f.name for f in folder.iterdir() if ALLOWED.fullmatch(f.name))
    themes.append({"id": folder.name, "name": meta["name"], "files": files})

(ROOT / "index.json").write_text(json.dumps({"themes": themes}, indent=1) + "\n", encoding="utf-8")
print(f"Listed {len(themes)} themes")
