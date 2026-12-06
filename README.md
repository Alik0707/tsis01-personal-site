# Alikhan Zhanybekov — personal website (TSIS #01, Software Engineering, KBTU)

Static personal website in **Kazakh, Russian and English**, generated from content files and hosted on InfinityFree.

- Public URL: see `04_Demo.txt` (InfinityFree subdomain, HTTPS)
- Pages (per language): Home, Education, Subjects, Activities, Projects, Plans, Contact (+ privacy statement)
- No framework, no cookies, no analytics, no third-party requests

## Structure

```
content/        site.json (pages, links, base URL) + kk.json, ru.json, en.json (all texts)
templates/      Jinja2 layouts: base, index, section, contact, root (language chooser / 404)
static/         css/style.css, js/main.js, img/*.svg (original, made for this site)
deploy/         .htaccess for InfinityFree (HTTPS redirect, 404, security headers)
build.py        checks translations + placeholders, renders everything into dist/
tests/          test_static.py (pytest) and test_e2e.py (Playwright)
docs/           requirements, design, diagrams (Mermaid sources + PNG), wireframes, traceability
evidence/       test output, review regression notes, screenshots
```

## Commands

```bash
pip install jinja2 pytest playwright          # build + test dependencies (not needed on the server)
python3 build.py                              # dev build into dist/ (warns about [[FILL: ...]] placeholders)
python3 build.py --release                    # release build: fails if a placeholder or translation gap remains
python3 -m pytest tests -q                    # all tests against dist/
BASE_URL=https://alikhan-z.free.nf python3 -m pytest tests/test_e2e.py -q   # same browser tests on the live site
SHOTS=1 python3 -m pytest tests/test_e2e.py -k screenshots                 # save screenshots to evidence/
python3 -m http.server -d dist 8000           # preview locally
```

## Editing content

All text is in `content/<lang>.json`. Every language file must have exactly the same keys —
`build.py` stops with a list of missing keys otherwise. Replace every `[[FILL: ...]]` before a release.

## Deployment (InfinityFree)

1. `python3 build.py --release`
2. Upload the **contents** of `dist/` (including the hidden `.htaccess`) into `htdocs/` via File Manager or FTP.
3. Enable the free SSL certificate for the subdomain in the InfinityFree control panel.
4. Run the browser tests against the public URL (command above).

## License

Code: MIT (see `LICENSE`). Text content and the SVG avatar/favicon: © 2026 Alikhan Zhanybekov, all rights reserved.
Third-party components: none are shipped to the browser. Build/test tools: Jinja2 (BSD-3-Clause), pytest (MIT),
Playwright (Apache-2.0), Mermaid CLI for diagrams (MIT).
