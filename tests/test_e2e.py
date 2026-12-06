"""Browser tests with Playwright (Chromium / Google Chrome).

Local:     python3 -m pytest tests/test_e2e.py            (serves dist/ on a free port)
Deployed:  BASE_URL=https://alikhan-z.free.nf python3 -m pytest tests/test_e2e.py
Set SHOTS=1 to save screenshots to evidence/screenshots/.
"""
import functools
import http.server
import json
import os
import threading
from pathlib import Path

import pytest
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / "dist"
SITE = json.loads((ROOT / "content" / "site.json").read_text(encoding="utf-8"))
LANGS, PAGES = SITE["languages"], SITE["pages"]
TEXT = {l: json.loads((ROOT / "content" / f"{l}.json").read_text(encoding="utf-8")) for l in LANGS}
SHOTS = ROOT / "evidence" / "screenshots"
CHROME = os.environ.get("CHROME", "/usr/bin/google-chrome")


@pytest.fixture(scope="session")
def base_url():
    if os.environ.get("BASE_URL"):
        yield os.environ["BASE_URL"].rstrip("/")
        return
    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(DIST))
    handler.log_message = lambda *a, **k: None
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    yield f"http://127.0.0.1:{srv.server_address[1]}"
    srv.shutdown()


@pytest.fixture(scope="session")
def browser():
    with sync_playwright() as p:
        kwargs = {"executable_path": CHROME} if Path(CHROME).exists() else {}
        b = p.chromium.launch(**kwargs)
        yield b
        b.close()


def new_page(browser, width=1280, height=900, **kw):
    ctx = browser.new_context(viewport={"width": width, "height": height}, **kw)
    page = ctx.new_page()
    page.errors = []
    page.on("pageerror", lambda e: page.errors.append(str(e)))
    page.on("console", lambda m: m.type == "error" and page.errors.append(m.text))
    return page


@pytest.mark.parametrize("width", [320, 390, 768, 1280])
def test_E01_no_horizontal_scroll(browser, base_url, width):
    page = new_page(browser, width=width)
    for lang in LANGS:
        for name in PAGES:
            page.goto(f"{base_url}/{lang}/{name}.html")
            overflow = page.evaluate("document.documentElement.scrollWidth - document.documentElement.clientWidth")
            assert overflow <= 0, f"{lang}/{name} overflows by {overflow}px at {width}px"
    assert not page.errors, page.errors


def test_E02_language_switch_keeps_current_page(browser, base_url):
    page = new_page(browser)
    page.goto(f"{base_url}/en/projects.html")
    page.click(".lang-switch a[hreflang=kk]")
    assert page.url.endswith("/kk/projects.html")
    assert page.locator("html").get_attribute("lang") == "kk"
    assert page.locator("h1").inner_text() == TEXT["kk"]["pages"]["projects"]["h1"]
    page.click(".lang-switch a[hreflang=ru]")
    assert page.url.endswith("/ru/projects.html")
    page.click(".lang-switch a[hreflang=en]")
    assert page.url.endswith("/en/projects.html")


def test_E03_root_language_chooser(browser, base_url):
    page = new_page(browser)
    page.goto(f"{base_url}/")
    for lang in LANGS:
        assert page.locator(f".root-langs a[hreflang={lang}]").count() == 1
    page.click(".root-langs a[hreflang=kk]")
    assert page.url.endswith("/kk/index.html")


def test_E04_navigation_reaches_every_page(browser, base_url):
    page = new_page(browser)
    page.goto(f"{base_url}/en/index.html")
    for name in PAGES:
        page.click(f"#main-nav a[href='{name}.html']")
        assert page.url.endswith(f"/en/{name}.html")
        assert page.locator("#main-nav a[aria-current=page]").get_attribute("href") == f"{name}.html"


def test_E05_mobile_menu_toggle(browser, base_url):
    page = new_page(browser, width=390, height=844, has_touch=True, is_mobile=True)
    page.goto(f"{base_url}/ru/index.html")
    toggle = page.locator(".menu-toggle")
    assert toggle.is_visible()
    assert not page.locator("#main-nav").is_visible()
    toggle.click()
    assert toggle.get_attribute("aria-expanded") == "true"
    assert page.locator("#main-nav a[href='contact.html']").is_visible()
    page.keyboard.press("Escape")
    assert toggle.get_attribute("aria-expanded") == "false"
    assert not page.locator("#main-nav").is_visible()


def test_E06_desktop_has_no_menu_button(browser, base_url):
    page = new_page(browser)
    page.goto(f"{base_url}/en/index.html")
    assert not page.locator(".menu-toggle").is_visible()
    assert page.locator("#main-nav").is_visible()


@pytest.mark.parametrize("lang", LANGS)
def test_E07_form_validation_messages(browser, base_url, lang):
    form_text = TEXT[lang]["pages"]["contact"]["form"]
    page = new_page(browser)
    page.goto(f"{base_url}/{lang}/contact.html")
    page.click("#contact-form button[type=submit]")
    assert page.locator("#f-name-err").inner_text() == form_text["errName"]
    assert page.locator("#f-email-err").inner_text() == form_text["errEmail"]
    assert page.locator("#f-message-err").inner_text() == form_text["errMessage"]
    assert page.locator(".form-status").inner_text() == form_text["errSummary"]
    assert page.evaluate("document.activeElement.id") == "f-name"
    page.fill("#f-email", "not-an-email")
    page.locator("#f-email").blur()
    assert page.locator("#f-email").get_attribute("aria-invalid") == "true"


def test_E08_valid_form_passes_validation(browser, base_url):
    page = new_page(browser)
    page.goto(f"{base_url}/en/contact.html")
    page.fill("#f-name", "Test User")
    page.fill("#f-email", "test@example.com")
    page.fill("#f-message", "Hello! This is a test message & it has symbols <b>.")
    page.click("#contact-form button[type=submit]")
    assert page.locator(".form-status").inner_text() == TEXT["en"]["pages"]["contact"]["form"]["success"]
    for f in ("#f-name", "#f-email", "#f-message"):
        assert page.locator(f).get_attribute("aria-invalid") is None
    # user input is never written into the page as HTML
    assert page.locator("#main b").count() == 0


def test_E09_skip_link_moves_focus_to_main(browser, base_url):
    page = new_page(browser)
    page.goto(f"{base_url}/kk/education.html")
    page.keyboard.press("Tab")
    assert page.evaluate("document.activeElement.className") == "skip-link"
    assert page.locator(".skip-link").is_visible()
    page.keyboard.press("Enter")
    assert page.evaluate("document.activeElement.id") == "main"


def test_E10_reduced_motion_shows_content_immediately(browser, base_url):
    page = new_page(browser, reduced_motion="reduce")
    page.goto(f"{base_url}/en/projects.html")
    opacity = page.evaluate("getComputedStyle(document.querySelectorAll('.reveal')[1]).opacity")
    assert opacity == "1"


def test_E11_works_without_javascript(browser, base_url):
    page = new_page(browser, width=390, height=844, java_script_enabled=False)
    page.goto(f"{base_url}/kk/projects.html")
    assert page.locator("#main-nav").is_visible()
    assert not page.locator(".menu-toggle").is_visible()
    assert page.evaluate("getComputedStyle(document.querySelector('.reveal')).opacity") == "1"
    page.goto(f"{base_url}/kk/contact.html")
    assert not page.locator("#contact-form").is_visible(), "no-JS form would leak the message into a GET URL"


def test_E14_content_visible_if_script_fails_to_load(browser, base_url):
    page = new_page(browser)
    page.route("**/main.js*", lambda route: route.abort())
    page.goto(f"{base_url}/ru/education.html")
    page.wait_for_timeout(300)
    opacities = page.evaluate("[...document.querySelectorAll('.reveal')].map(e => getComputedStyle(e).opacity)")
    assert opacities and all(o == "1" for o in opacities)


def test_E12_unknown_url_shows_404_page(browser, base_url):
    page = new_page(browser)
    if os.environ.get("BASE_URL"):
        resp = page.goto(f"{base_url}/does-not-exist.html")
        assert resp.status == 404
    else:  # the local test server has no ErrorDocument, so open the page directly
        page.goto(f"{base_url}/404.html")
    for lang in LANGS:
        assert TEXT[lang]["ui"]["notFoundTitle"] in page.content()


def test_E13_no_console_errors_on_any_page(browser, base_url):
    page = new_page(browser)
    for lang in LANGS:
        for name in PAGES:
            page.goto(f"{base_url}/{lang}/{name}.html")
    assert not page.errors, page.errors


@pytest.mark.skipif(not os.environ.get("SHOTS"), reason="set SHOTS=1 to save screenshots")
def test_Z_screenshots(browser, base_url):
    SHOTS.mkdir(parents=True, exist_ok=True)
    for label, w, h in (("desktop", 1280, 900), ("mobile", 390, 844)):
        page = new_page(browser, width=w, height=h)
        for lang in LANGS:
            for name in PAGES:
                page.goto(f"{base_url}/{lang}/{name}.html")
                page.evaluate("document.querySelectorAll('.reveal').forEach(e => e.classList.add('is-visible'))")
                page.wait_for_timeout(600)
                page.screenshot(path=str(SHOTS / f"{label}-{lang}-{name}.png"), full_page=True)
