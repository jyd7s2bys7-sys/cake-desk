"""Zet de site om naar gewone HTML-bestanden in de map dist/.

Die map kun je gratis hosten (GitHub Pages of Cloudflare Pages), met je eigen domein.
Gebruik:  python build_static.py
"""
import shutil
from pathlib import Path

from jinja2 import Environment, FileSystemLoader, select_autoescape

from site_config import PAGES, SITE

BASE = Path(__file__).parent
OUT = BASE / "dist"

env = Environment(loader=FileSystemLoader(BASE / "templates"), autoescape=select_autoescape())

if OUT.exists():
    shutil.rmtree(OUT)
shutil.copytree(BASE / "static", OUT / "static")

for page in PAGES:
    target = OUT / page["file"]
    target.parent.mkdir(parents=True, exist_ok=True)
    html = env.get_template(page["template"]).render(site=SITE, page=page, nav=PAGES)
    target.write_text(html, encoding="utf-8")

(OUT / "CNAME").write_text(SITE["domain"], encoding="utf-8")  # voor GitHub Pages
(OUT / ".nojekyll").write_text("", encoding="utf-8")

print(f"Klaar: {len(PAGES)} pagina's in {OUT}")
