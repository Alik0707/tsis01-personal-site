#!/usr/bin/env python3
"""Build the static personal website into dist/.

Usage:
    python3 build.py            # development build, placeholders allowed (shown as warnings)
    python3 build.py --release  # release build, fails if any [[FILL: ...]] placeholder remains

Content lives in content/*.json, layout in templates/, styles and scripts in static/.
The output is plain HTML/CSS/JS that can be uploaded to any static host (InfinityFree).
"""
import argparse
import base64
import hashlib
import json
import re
import shutil
import sys
from pathlib import Path

from jinja2 import Environment, FileSystemLoader, StrictUndefined, select_autoescape

ROOT = Path(__file__).resolve().parent
CONTENT = ROOT / "content"
DIST = ROOT / "dist"
PLACEHOLDER = re.compile(r"\[\[FILL:[^\]]*\]\]")
# The only inline script; its hash is allowed in the Content-Security-Policy header.
INLINE_JS = 'document.documentElement.classList.add("js");'


def load_json(path: Path) -> dict:
    with path.open(encoding="utf-8") as fh:
        return json.load(fh)


def shape(value, path=""):
    """Return the set of key paths of a JSON value (used to compare translations)."""
    keys = set()
    if isinstance(value, dict):
        for k, v in value.items():
            keys.add(f"{path}/{k}")
            keys |= shape(v, f"{path}/{k}")
    elif isinstance(value, list):
        for i, v in enumerate(value):
            if isinstance(v, (dict, list)):
                keys |= shape(v, f"{path}[{i}]")
    return keys


def check_translations(langs: dict) -> list:
    """Every language file must have exactly the same structure as the default one."""
    errors = []
    base_lang = next(iter(langs))
    base = shape(langs[base_lang])
    for code, data in langs.items():
        other = shape(data)
        for missing in sorted(base - other):
            errors.append(f"{code}.json is missing {missing}")
        for extra in sorted(other - base):
            errors.append(f"{code}.json has extra key {extra}")
    return errors


def find_placeholders() -> list:
    found = []
    for path in sorted(CONTENT.glob("*.json")):
        for n, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            for m in PLACEHOLDER.findall(line):
                found.append(f"{path.name}:{n}: {m}")
    return found


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--release", action="store_true", help="fail on placeholders")
    args = ap.parse_args()

    site = load_json(CONTENT / "site.json")
    langs = {code: load_json(CONTENT / f"{code}.json") for code in site["languages"]}

    errors = check_translations(langs)
    if errors:
        print("Translation structure errors:\n  " + "\n  ".join(errors), file=sys.stderr)
        return 1

    placeholders = find_placeholders()
    if placeholders:
        label = "ERROR" if args.release else "WARNING"
        print(f"{label}: {len(placeholders)} content placeholder(s) left:", file=sys.stderr)
        for p in placeholders:
            print("  " + p, file=sys.stderr)
        if args.release:
            return 1

    # Cache-busting version = hash of static assets
    digest = hashlib.sha1()
    for f in sorted((ROOT / "static").rglob("*")):
        if f.is_file():
            digest.update(f.read_bytes())
    version = digest.hexdigest()[:8]

    env = Environment(
        loader=FileSystemLoader(ROOT / "templates"),
        autoescape=select_autoescape(["html"]),
        undefined=StrictUndefined,
        trim_blocks=False,
        lstrip_blocks=False,
        keep_trailing_newline=True,
    )
    languages = [{"lang": d["lang"], "name": d["name"], "short": d["short"]} for d in langs.values()]

    if DIST.exists():
        shutil.rmtree(DIST)
    DIST.mkdir()
    shutil.copytree(ROOT / "static", DIST / "static")

    count = 0
    for code, t in langs.items():
        out_dir = DIST / code
        out_dir.mkdir()
        for page in site["pages"]:
            template = page if page in ("index", "contact") else "section"
            html = env.get_template(f"{template}.html").render(
                site=site, t=t, p=t["pages"][page], page=page,
                pages=site["pages"], languages=languages, version=version, inline_js=INLINE_JS,
            )
            (out_dir / f"{page}.html").write_text(html, encoding="utf-8")
            count += 1

    root_tpl = env.get_template("root.html")
    choose = {"kk": "Тілді таңдаңыз", "ru": "Выберите язык", "en": "Choose a language"}
    (DIST / "index.html").write_text(root_tpl.render(
        site=site, languages=languages, version=version, canonical=True, target="index",
        title=f"{langs['en']['person']} — Тілді таңдаңыз / Выберите язык / Choose a language",
        description=langs["en"]["pages"]["index"]["description"], heading=choose,
    ), encoding="utf-8")
    not_found = {code: f"{t['ui']['notFoundTitle']}. {t['ui']['notFoundText']}" for code, t in langs.items()}
    (DIST / "404.html").write_text(root_tpl.render(
        site=site, languages=languages, version=version, canonical=False, target="index",
        title="404 — " + " / ".join(t["ui"]["notFoundTitle"] for t in langs.values()),
        description=langs["en"]["ui"]["notFoundText"], heading=not_found,
    ), encoding="utf-8")

    csp_hash = base64.b64encode(hashlib.sha256(INLINE_JS.encode()).digest()).decode()
    htaccess = (ROOT / "deploy" / ".htaccess").read_text(encoding="utf-8")
    (DIST / ".htaccess").write_text(htaccess.replace("HASH_PLACEHOLDER", csp_hash), encoding="utf-8")
    (DIST / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {site['baseUrl']}/sitemap.xml\n", encoding="utf-8")
    urls = "\n".join(
        f"  <url><loc>{site['baseUrl']}/{code}/{page}.html</loc><lastmod>{site['lastUpdated']}</lastmod></url>"
        for code in langs for page in site["pages"]
    )
    (DIST / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + urls + "\n</urlset>\n",
        encoding="utf-8",
    )

    print(f"Built {count} pages in {len(langs)} languages + root, 404, sitemap -> {DIST.relative_to(ROOT)}/ (assets v{version})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
