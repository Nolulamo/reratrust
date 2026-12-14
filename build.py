"""Build index.html from index.src.html.

Replaces {{LOGO}} with logo.png and {{SPONSOR:name}} with sponsors/web/name.jpg,
both as base64 data URIs, so index.html is one self-contained file.
Run:  python build.py
"""
import base64
import pathlib
import re

root = pathlib.Path(__file__).parent


def data_uri(path, mime):
    return f"data:{mime};base64," + base64.b64encode(path.read_bytes()).decode()


html = (root / "index.src.html").read_text(encoding="utf-8")
html = html.replace("{{LOGO}}", data_uri(root / "logo.png", "image/png"))
html = re.sub(
    r"\{\{SPONSOR:([a-z0-9-]+)\}\}",
    lambda m: data_uri(root / "sponsors" / "web" / f"{m.group(1)}.jpg", "image/jpeg"),
    html,
)
left = re.findall(r"\{\{[^}]*\}\}", html)
if left:
    raise SystemExit(f"Unreplaced placeholders: {left}")
(root / "index.html").write_text(html, encoding="utf-8", newline="\n")
print(f"index.html written ({len(html) // 1024} KB)")
