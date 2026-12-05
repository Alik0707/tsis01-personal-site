"""Static checks on the built site (run `python3 build.py` first).

Each test id (T-xx) is referenced in docs/traceability.md.
"""
import json
import re
from html.parser import HTMLParser
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / "dist"
SITE = json.loads((ROOT / "content" / "site.json").read_text(encoding="utf-8"))
LANGS = SITE["languages"]
PAGES = SITE["pages"]
ALL = [(lang, page) for lang in LANGS for page in PAGES]


class Doc(HTMLParser):
    """Tiny DOM summary: enough for the checks below."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.tags = []          # (tag, attrs)
        self.headings = []      # levels in order
        self.title = ""
        self._in_title = False
        self.text = []
        self.labels_for = set()

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        self.tags.append((tag, a))
        if re.fullmatch(r"h[1-6]", tag):
            self.headings.append(int(tag[1]))
        if tag == "title":
            self._in_title = True
        if tag == "label" and "for" in a:
            self.labels_for.add(a["for"])

    def handle_endtag(self, tag):
        if tag == "title":
            self._in_title = False

    def handle_data(self, data):
        if self._in_title:
            self.title += data
        self.text.append(data)

    def find(self, tag, **attrs):
        return [a for t, a in self.tags if t == tag and all(a.get(k) == v for k, v in attrs.items())]


def parse(path: Path) -> Doc:
    d = Doc()
    d.feed(path.read_text(encoding="utf-8"))
    return d


@pytest.fixture(scope="session", autouse=True)
def built():
    assert (DIST / "en" / "index.html").exists(), "run python3 build.py first"


@pytest.mark.parametrize("lang,page", ALL)
def test_T01_language_and_charset_declared(lang, page):
    d = parse(DIST / lang / f"{page}.html")
    assert d.find("html")[0].get("lang") == lang
    assert d.find("meta", charset="utf-8"), "UTF-8 must be declared"


@pytest.mark.parametrize("lang,page", ALL)
def test_T02_title_and_description(lang, page):
    d = parse(DIST / lang / f"{page}.html")
    assert len(d.title.strip()) > 5
    assert d.find("meta", name="description")[0]["content"].strip()


def test_T02b_titles_unique_per_language():
    for lang in LANGS:
        titles = [parse(DIST / lang / f"{p}.html").title for p in PAGES]
        assert len(set(titles)) == len(titles), f"duplicate titles in {lang}"


@pytest.mark.parametrize("lang,page", ALL)
def test_T03_language_switcher_keeps_page(lang, page):
    d = parse(DIST / lang / f"{page}.html")
    targets = {a["href"] for a in d.find("a") if a.get("hreflang") in LANGS}
    assert targets == {f"../{l}/{page}.html" for l in LANGS}
    current = [a for a in d.find("a") if a.get("aria-current") == "true"]
    assert current and current[0]["hreflang"] == lang


@pytest.mark.parametrize("lang,page", ALL)
def test_T04_internal_links_and_assets_resolve(lang, page):
    path = DIST / lang / f"{page}.html"
    d = parse(path)
    refs = [a.get("href") for t, a in d.tags if t in ("a", "link")] + [a.get("src") for t, a in d.tags if t in ("img", "script")]
    for ref in filter(None, refs):
        if re.match(r"^(https?:|mailto:|#|\[\[)", ref):
            continue
        target = (path.parent / ref.split("#")[0].split("?")[0]).resolve()
        assert target.exists(), f"{lang}/{page}: broken link {ref}"


@pytest.mark.parametrize("lang,page", ALL)
def test_T05_images_have_alt(lang, page):
    d = parse(DIST / lang / f"{page}.html")
    for img in d.find("img"):
        assert "alt" in img, f"img without alt: {img}"


@pytest.mark.parametrize("lang,page", ALL)
def test_T06_one_h1_and_no_skipped_heading_levels(lang, page):
    levels = parse(DIST / lang / f"{page}.html").headings
    assert levels.count(1) == 1 and levels[0] == 1
    for a, b in zip(levels, levels[1:]):
        assert b <= a + 1, f"heading jump h{a} -> h{b}"


def test_T07_kazakh_letters_survive_build():
    text = (DIST / "kk" / "index.html").read_text(encoding="utf-8")
    for ch in "әғқңөұүі":
        assert ch in text.lower() or ch in (DIST / "kk" / "education.html").read_text(encoding="utf-8").lower(), ch


@pytest.mark.parametrize("lang,page", ALL)
def test_T08_skip_link_and_landmarks(lang, page):
    d = parse(DIST / lang / f"{page}.html")
    first_link = d.find("a")[0]
    assert first_link["href"] == "#main"
    assert d.find("main", id="main") and d.find("header") and d.find("footer")
    assert any(a.get("aria-current") == "page" for a in d.find("a"))


@pytest.mark.parametrize("lang", LANGS)
def test_T09_form_fields_have_labels_and_messages(lang):
    d = parse(DIST / lang / "contact.html")
    form = d.find("form", id="contact-form")[0]
    for key in ("data-err-name", "data-err-email", "data-err-message", "data-success"):
        assert form[key].strip(), key
    for t, a in d.tags:
        if t in ("input", "textarea"):
            assert a["id"] in d.labels_for, f"no label for {a['id']}"


@pytest.mark.parametrize("lang,page", ALL)
def test_T10_no_third_party_scripts_or_styles(lang, page):
    d = parse(DIST / lang / f"{page}.html")
    for s in d.find("script"):
        assert not s.get("src", "").startswith("http"), s
    for l in d.find("link", rel="stylesheet"):
        assert not l["href"].startswith("http"), l


def test_T11_translations_have_same_structure():
    import build
    langs = {c: json.loads((ROOT / "content" / f"{c}.json").read_text(encoding="utf-8")) for c in LANGS}
    assert build.check_translations(langs) == []


def _lum(hex_color):
    rgb = [int(hex_color[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    lin = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb]
    return 0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2]


def contrast(a, b):
    la, lb = sorted((_lum(a), _lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def test_T12_colour_contrast_meets_wcag_aa():
    css = (ROOT / "static" / "css" / "style.css").read_text(encoding="utf-8")
    light, dark = re.findall(r":root \{(.*?)\}", css, re.S)[:2]
    for block in (light, dark):
        v = dict(re.findall(r"--([\w-]+):\s*(#[0-9a-fA-F]{6})", block))
        assert contrast(v["text"], v["bg"]) >= 4.5
        assert contrast(v["muted"], v["bg"]) >= 4.5
        assert contrast(v["accent"], v["bg"]) >= 4.5
        assert contrast(v["accent-ink"], v["accent"]) >= 4.5
        assert contrast(v["error"], v["surface"]) >= 4.5


def test_T13_release_has_no_placeholders():
    """Fails until every [[FILL: ...]] in content/ is replaced with real information."""
    leftovers = [str(p.relative_to(DIST)) for p in DIST.rglob("*.html") if "[[FILL:" in p.read_text(encoding="utf-8")]
    assert not leftovers, f"placeholders left in: {leftovers}"


def test_T14_deployment_files():
    ht = (DIST / ".htaccess").read_text(encoding="utf-8")
    assert "RewriteRule ^ https://" in ht, "HTTP must redirect to HTTPS"
    assert "ErrorDocument 404 /404.html" in ht
    assert "HASH_PLACEHOLDER" not in ht
    assert (DIST / "404.html").exists() and (DIST / "sitemap.xml").exists()
