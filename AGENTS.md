# Instructions for AI coding agents

## Scope
Trilingual (kk, ru, en) static personal website for TSIS #01. Only change what the task asks.
Out of scope: backend, database, login, analytics, cookies, third-party scripts/fonts, paid services.

## Repository map
- `content/*.json` — the ONLY place for visible text. Same keys in all three languages.
- `templates/*.html` — Jinja2 markup. Semantic HTML: one `<h1>`, no skipped heading levels, landmarks, labels.
- `static/css/style.css` — single stylesheet, CSS variables, mobile-first rules under 640 px.
- `static/js/main.js` — progressive enhancement only. The site must work with JavaScript disabled.
- `build.py` — renders `dist/`. `tests/` — pytest + Playwright.

## Commands
- Build: `python3 build.py` (release: `--release`)
- Test: `python3 -m pytest tests -q` (needs a fresh build)

## Conventions
- Never invent facts about the owner. Unknown facts stay as `[[FILL: ...]]` and block the release build.
- Never publish phone number, home address, grades, documents or IDs (see docs/requirements.md, privacy table).
- Every new text key must be added to kk.json, ru.json and en.json in the same change.
- New UI strings (errors, buttons, labels) must be translated too — no English fallback in kk/ru pages.
- Colours must keep WCAG AA contrast (test T12). Respect `prefers-reduced-motion`.
- No inline scripts except the one whose hash is in the CSP (`INLINE_JS` in build.py).
- Commit messages: imperative, one logical change per commit.

## Acceptance criteria
A change is done when `python3 build.py --release` succeeds and `python3 -m pytest tests -q` is green,
and the acceptance criteria AC-01…AC-12 in docs/requirements.md still hold.
