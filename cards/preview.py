"""Checks the cards and wraps README.md in a GitHub-dark page: preview.html (not committed)."""
import base64, pathlib, re, xml.dom.minidom
ROOT = pathlib.Path(__file__).parent.parent
for f in sorted((ROOT / "img").glob("*.svg")):
    xml.dom.minidom.parse(str(f))
    print(f.name, f.stat().st_size // 1024, "KB")
readme = (ROOT / "README.md").read_text(encoding="utf-8")
missing = [s for s in re.findall(r'src="([^"]+)"', readme) if not (ROOT / s).exists()]
print("missing images:", missing or "none")
readme = re.sub(r'src="(img/[^"]+)"', lambda m: 'src="data:image/svg+xml;base64,' + base64.b64encode((ROOT / m[1]).read_bytes()).decode() + '"', readme)
(ROOT / "preview.html").write_text(
    "<!doctype html><meta charset=utf-8><title>Profile preview</title><style>body{background:#0d1117;color:#8b949e;"
    "font:16px system-ui;margin:0;padding:24px}main{max-width:846px;margin:auto}img{max-width:100%}a{color:#4493f8}p{margin:0 0 16px}</style><main>"
    + readme + "</main>", encoding="utf-8")
