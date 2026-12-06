# Software Engineering — TSIS #01: Vibe-Coded Personal Website

**Student:** Alikhan Zhanybekov (Жаныбеков Алихан) · KBTU, School of Information Technology and Engineering, Computing Systems and Software (ВТиПО), 3rd year
**Public URL:** https://alikhan-z.free.nf · **Repository:** https://github.com/Alik0707/tsis01-personal-site · **Release tag:** `v1.0`
**AI tool / vibe-coding platform:** Claude (Anthropic) app, model *Claude Opus 5.5*, with code execution · **Dates:** 5–6 December 2026

> Launched 6 December 2026. Items not done before the deadline are marked “not run” instead of being filled with invented results.

---

## T1. Requirements baseline and Agile plan

### 1.1 Audience, goals, scope

| Item | Definition |
|---|---|
| Target audience | (1) Teacher and TAs of the Software Engineering course; (2) recruiters and engineers at local and international companies; (3) KBTU students and program coordinators. Visitors read Kazakh, Russian or English, on phones and laptops. |
| User goals | Understand quickly who I am; check education, completed subjects and skills; see evidence of real work; contact me without effort; read everything in their language. |
| Scope | 7 pages × 3 languages (Home, Education, Subjects, Activities, Projects, Plans, Contact + privacy statement), root language chooser, trilingual 404 page, contact form that opens the visitor's email app, build script, automated tests, InfinityFree deployment. |
| Constraints | Free InfinityFree hosting and free subdomain only, no purchases; static files + Apache `.htaccess`; PHP `mail()` is not available on free hosting; deadline 6 Dec 2026 23:59; individual work; free AI tokens only. |
| Exclusions | Login / authentication (optional, not implemented — no private content exists, so no access control is needed), blog/CMS, database, analytics, comments, photos of other people, grades and documents. |

### 1.2 Risks

| ID | Risk | Likelihood / impact | Mitigation |
|---|---|---|---|
| R-1 | AI invents facts about me (fake achievements, wrong subjects) | High / High | Unknown facts are `[[FILL: …]]` placeholders; release build fails while any remain (test T13). |
| R-2 | Translations incomplete or misleading | Medium / High | One JSON per language with identical keys, checked by `build.py` and test T11; I reviewed kk/ru texts myself. |
| R-3 | Oversharing personal or employer information | Medium / High | Privacy classification (§2.2); work projects described in anonymized form, no internal code or links. |
| R-4 | InfinityFree limitations (no mail, anti-bot JS check, account suspension for inactivity) | Medium / Medium | Static site, `mailto:` form, source and release archived in Git. |
| R-5 | Deadline | Medium / High | Small static architecture, automation for build and tests, two short iterations. |

### 1.3 Functional requirements

| ID | Requirement |
|---|---|
| FR-01 | The root URL shows a language chooser (Қазақша / Русский / English). |
| FR-02 | Every content page has a language switcher that opens the **same page** in the selected language. |
| FR-03 | Main navigation links all 7 pages and marks the current page. |
| FR-04 | Home page shows name, short introduction and links (cards) to all sections. |
| FR-05 | Education page shows KBTU, major, year of study and previous high school. |
| FR-06 | Subjects page shows completed and current subjects with accurate short descriptions. |
| FR-07 | Activities page shows hobbies, achievements and extracurricular activities. |
| FR-08 | Projects page shows projects and skills; links only where safe to publish. |
| FR-09 | Plans page shows study and career plans. |
| FR-10 | Contact page shows email and professional links, a contact form with localized validation messages, and a privacy statement. |
| FR-11 | Unknown URLs show a trilingual 404 page with a way back. |

### 1.4 Non-functional requirements

| ID | Category | Requirement (measurable) |
|---|---|---|
| NFR-01 | Responsiveness | No horizontal scrolling at 320, 390, 768 and 1280 px on all 21 pages. |
| NFR-02 | Usability | Any page is reachable from any page in ≤ 2 clicks; language switch in 1 click and keeps the page. |
| NFR-03 | Accessibility | WCAG 2.2 AA basics: `lang` declared, one `h1`, no skipped headings, alt text, labelled fields, skip link, visible focus, text contrast ≥ 4.5:1 in light and dark mode, reduced-motion respected. |
| NFR-04 | Privacy | No cookies set by the site, no analytics, no third-party requests; no phone, address, grades or documents published. |
| NFR-05 | Security | HTTPS only (HTTP → HTTPS redirect), security headers incl. CSP, input validated, no secrets in repository, user input never inserted as HTML. |
| NFR-06 | Performance | No framework or web font; total page weight < 50 KB; no render-blocking third-party resources. |
| NFR-07 | Maintainability | Content separated from presentation (JSON + templates); one command to build, one to test; README and AGENTS.md. |
| NFR-08 | Dependability | Site is usable with JavaScript disabled or if `main.js` fails to load; no console errors. |
| NFR-09 | Internationalization | UTF-8 everywhere; Kazakh letters (ә ғ қ ң ө ұ ү һ і) render correctly on the deployed site. |

### 1.5 User stories and acceptance criteria

| Story | Acceptance criteria (Given / When / Then) |
|---|---|
| **US-01** As a Kazakh-speaking visitor I want to read the site in Kazakh so that I understand it fully. (FR-01, FR-02, NFR-09) | **AC-01** Given I open `/`, when I choose “Қазақша”, then `/kk/index.html` opens with `lang="kk"`. **AC-02** Given I am on any page in any language, when I click another language, then the same page opens in that language. |
| **US-02** As a recruiter I want to see education and subjects so that I can judge my background. (FR-05, FR-06) | **AC-03** Given I open Education, when the page loads, then KBTU, major, year and high school are shown. **AC-04** Given I open Subjects, then completed and current subjects each have a description. |
| **US-03** As a visitor on a phone I want readable pages and a compact menu so that I can browse comfortably. (NFR-01, FR-03) | **AC-05** Given a 320–390 px screen, when any page loads, then there is no horizontal scroll. **AC-06** Given a phone, when I tap “Menu”, then all 7 links appear, and Escape closes the menu. |
| **US-04** As a keyboard or screen-reader user I want an accessible site so that I can use it without a mouse. (NFR-03) | **AC-07** Given any page, when I press Tab once, then “Skip to main content” is focused and Enter moves focus to `main`. **AC-08** Given any page, then headings, alt text, labels and contrast pass the automated checks. |
| **US-05** As an employer I want to contact Alikhan easily so that I can offer an interview. (FR-10) | **AC-09** Given the contact form, when I submit invalid data, then errors appear in the page language next to the fields and focus moves to the first error. **AC-10** Given valid data, when I submit, then my email app opens with the message and nothing is sent to a server. |
| **US-06** As the site owner I want privacy and security by default so that my data and visitors are safe. (NFR-04, NFR-05, NFR-08) | **AC-11** Given the deployed site, when I open `http://`, then I am redirected to `https://`, and no third-party requests or site cookies appear. **AC-12** Given JavaScript is disabled or `main.js` fails, when a page loads, then all content is visible and the form is hidden with an email alternative. |
| **US-07** As a visitor I want to see projects and plans so that I know what Alikhan can do next. (FR-08, FR-09, FR-11) | **AC-13** Given Projects, then each project has stack, description and only safe links. **AC-14** Given an unknown URL, then the trilingual 404 page is shown. |

### 1.6 Prioritized backlog and iterations

| # | Backlog item | Priority (MoSCoW) | Iteration | Status |
|---|---|---|---|---|
| B-1 | Requirements, stories, privacy classification | Must | 1 | Done |
| B-2 | Content model (3 JSON files) + build script with translation/placeholder checks | Must | 1 | Done |
| B-3 | Templates, navigation, language switcher, root chooser, 404 | Must | 1 | Done |
| B-4 | Responsive CSS, dark mode, animation with reduced-motion | Must / Could | 1 | Done |
| B-5 | Real personal content in kk / ru / en | Must | 2 | Done |
| B-6 | Contact form with validation + privacy statement | Must | 1–2 | Done |
| B-7 | Static + browser test suites, traceability | Must | 2 | Done |
| B-8 | Agentic review and fixes | Must | 2 | Done |
| B-9 | Deployment to InfinityFree, HTTPS, live tests | Must | 3 | Deployed 06.12.2026; part of live tests not run |
| B-10 | Japanese/Turkish version, authenticated photo area | Won't (this release) | — | Excluded |

**Iteration 1 (5 Dec, morning):** baseline, architecture, skeleton site with placeholders for every unknown fact.
**Iteration 2 (5 Dec, afternoon):** real content from me, tests, layout defect fixes, agentic review fixes.
**Iteration 3 (6 Dec):** deployment, live checks, manual test with another person, release tag.

**Teacher supervision checkpoints — what changed**

| Checkpoint | Date | Feedback received | Change made |
|---|---|---|---|
| #01 Requirements approval | — | No written feedback recorded | — |
| #02 Design approval | — | No written feedback recorded | — |
| #03 Prototype review | — | No written feedback recorded | — |
| #04 Quality review | — | No written feedback recorded | — |
| #05 Launch review | — | No written feedback recorded | — |

---

## T2. Content, privacy and ethics

### 2.1 Content inventory (all items exist in kk, ru and en)

| Item | Pages | Source | Owner |
|---|---|---|---|
| Name, introduction | Home, all headers | Written by me | Alikhan Zhanybekov |
| KBTU, school, major, year | Education | Me (facts), wording with AI assistance, reviewed by me | Alikhan Zhanybekov |
| High school name, Altyn Belgi | Education, Activities | Me | Alikhan Zhanybekov |
| Subjects (Software Engineering, FEE I, Web Development, Operating Systems, OOP, Calculus) | Subjects | Me; descriptions are general course topics | Alikhan Zhanybekov |
| Hobbies (basketball, volleyball, guitar, ukulele) | Activities | Me | Alikhan Zhanybekov |
| Tech Orda 2025–2026, Kaspi Lab 2026, Java backend at Tele2 | Activities, Projects | Me | Alikhan Zhanybekov |
| Work projects (anonymized descriptions) | Projects | Me; no internal code, names of systems generalized | Alikhan Zhanybekov (text); systems belong to the employer |
| Avatar “AZ” monogram and favicon (SVG) | All | Created for this site (generated code) | Alikhan Zhanybekov |
| Icons, photos, certificates from other people | — | **None used** | — |
| Fonts | — | System fonts of the visitor's device, nothing downloaded | — |
| Hosting logo / third-party widgets | — | None | — |

### 2.2 Classification of personal details

| Detail | Class | Reason |
|---|---|---|
| Full name, university, school, major, year | Public | Required by the brief, low risk |
| Completed subjects (names only) | Public | Required; **grades omitted** |
| Employer (Tele2) and role | Public | Professional information I am comfortable sharing |
| Internal project names, code, architecture details, colleagues | Omitted | Employer confidentiality; projects are described generically |
| Hobbies, Altyn Belgi, Tech Orda, Kaspi Lab | Public | Achievements I want to show |
| Public email, GitHub | Public | Contact channel created for professional use |
| Phone, home address, IIN/ID, date of birth, grades, documents, certificates' scans | Omitted | Required by the brief; risk of identity theft and spam |
| Photos of me or other people | Omitted | Not needed; no permission from other people required because none are shown |

### 2.3 Privacy and ethical risk assessment

- **Oversharing.** The biggest risk is publishing information that helps identity theft or social engineering (phone, address, ID, exact birthday) or employer-confidential details. Mitigation: the table above, anonymized work projects, and a rule in `AGENTS.md` that forbids agents from adding such data.
- **Copyright.** All code and images were created for this site; no stock photos, icons or fonts are used. Build/test tools are open source (licenses in README). Course logos and the KBTU logo are not used.
- **False claims.** AI tools tend to “improve” a profile with invented skills or awards. Every fact on the site was given by me; the AI was only allowed to phrase it. Placeholders blocked the release until real data existed, and I re-read all three languages.
- **Bias in generated text.** Generated text can sound exaggerated or stereotyped (“passionate rockstar developer”). I kept wording neutral and factual and removed superlatives; kk and ru texts were checked by me as a native speaker, not just machine-translated.
- **Account security.** Hosting, GitHub and email accounts use unique passwords and two-factor authentication where available; no passwords or FTP credentials are stored in the repository or in `04_Demo.txt`; the site has no login, so there are no user credentials to leak.
- **Contact method.** A dedicated public email address and GitHub link; the form opens the visitor's email client (`mailto:`) and stores nothing, so no personal data of visitors is processed by the site.

---

## T3. Software design and UML

### 3.1 Sitemap and wireframes

![Sitemap](diagrams/sitemap.png){width=70%}

![Low-fidelity wireframes: desktop and mobile](wireframes.png)

### 3.2 UML — sequence diagram (visitor flows)

Source: `docs/diagrams/use-case-sequence.mmd` (Mermaid).

![Sequence diagram](diagrams/use-case-sequence.png){width=88%}

### 3.3 UML — component diagram

Source: `docs/diagrams/components.mmd` (Mermaid).

![Component diagram](diagrams/components.png)

### 3.4 Architecture

- **Architecture style:** static-site generation. `build.py` reads `content/*.json`, renders Jinja2 templates and writes plain HTML/CSS/JS to `dist/`. The server (InfinityFree Apache) only serves files; there is no server-side code at run time.
- **Page/component structure:** `base.html` (head metadata, skip link, header with brand + language switcher + menu button, main navigation, footer) is extended by `index.html` (hero + cards), `section.html` (generic sections with timeline items or tag lists — used by 5 pages) and `contact.html` (links, form, privacy). `root.html` renders both the language chooser and the 404 page.
- **Navigation:** the same 7-item navigation on every page with `aria-current="page"`; on screens ≤ 640 px it collapses behind an accessible “Menu” button (`aria-expanded`, Escape to close). Without JavaScript the full list stays visible.
- **Language switching:** one folder per language (`/kk/`, `/ru/`, `/en/`) with identical file names, so the switcher simply links to `../<lang>/<same page>.html`. Each page declares `<html lang>`, `hreflang` alternates and a canonical URL. Nothing is stored in the browser; the URL is the single source of truth for the language.
- **Storage approach:** no database. Content is versioned in Git as JSON; the release is the generated `dist/` folder archived per tag. The contact form keeps data only in the browser until the visitor sends the email.

### 3.5 Design decisions and trade-offs

| ID | Decision | Alternatives | Trade-off |
|---|---|---|---|
| DD-1 | Pre-rendered page per language instead of client-side JavaScript translation | JS i18n library with one HTML file | + correct `lang`, titles and metadata per language, works without JS, good for search engines; − 21 generated files and a build step. |
| DD-2 | No CSS framework, no web font | Bootstrap / Tailwind, Google Fonts | + tiny pages (< 50 KB), no third-party requests (privacy), system fonts always contain Kazakh letters; − more hand-written CSS. |
| DD-3 | `mailto:` contact form | PHP `mail()`, form service (Formspree) | + works on free hosting (mail() disabled), no visitor data stored, no third party; − needs an email client on the visitor's device. |
| DD-4 | Placeholders + release gate for unknown facts | Let the AI fill in plausible text | + no fabricated claims can ship; − release blocked until the owner answers. |
| DD-5 | No authentication | Login area for private photos | + no attack surface, no cosmetic login (would earn no credit); − no private section (none is needed). |

**Reuse and licenses.** Reused components: Jinja2 (BSD-3-Clause) at build time; pytest (MIT) and Playwright (Apache-2.0) for testing; Mermaid CLI (MIT) for diagrams. None of them is shipped to visitors. Site code is MIT; personal content © the author.

---

## T4. Vibe-coded implementation

- **Initial prompt and first output:** the exact initial prompt (the assignment PDF + “Сделай задание по всем условиям”) and the first usable output are saved in `03_AI_Evidence.pdf`, exchange 1–3.
- **Code:** semantic HTML5 landmarks (`header`, `nav`, `main`, `section`, `footer`), one stylesheet with CSS custom properties, one progressive-enhancement script (menu, reveal animation, form validation). Content is fully separated from presentation (JSON vs templates).
- **Repository:** Git with one commit per logical change (`git log` in the repository), `README.md` (structure, commands, deployment, licenses) and `AGENTS.md` (scope, map, commands, conventions, acceptance criteria).
- **Inspection and clean-up of generated code:** no npm/pip packages are shipped; removed a dead variable in `build.py`; removed the `hidden`-attribute toggle logic that caused the desktop menu bug; every placeholder is tracked by the build; no secrets in the repository (checked with `git grep -i -E "password|secret|token"` — no results besides this sentence); no fabricated claims (all facts provided by me).

## T5. Three-language experience

- All essential content, navigation labels, buttons, form labels, validation messages, success message, 404 text, `<title>` and `meta description` exist in kk, ru and en (`content/*.json`). `build.py` refuses to build if any key is missing in one language (test T11).
- Switching is possible from every page (FR-02, tests T03, E02); the switcher keeps the current page, so the visitor never gets lost.
- Terminology is consistent: one term per concept in each language (e.g., “Пәндер / Предметы / Subjects”).
- `<meta charset="utf-8">`, `AddDefaultCharset UTF-8` in `.htaccess`, `lang` on every page and on each language link (T01, T07). Kazakh letters are checked locally (T07) and must be re-checked on the deployed site (live test L-02).
- Translations were drafted with AI assistance and reviewed by me; course names that are taught in English (Software Engineering, Web Development, Operating Systems, Calculus) are intentionally kept in English.

---

## T6. Testing, security and quality

### 6.1 Executed tests

Automated: `python3 -m pytest tests -q` → **196 passed, 0 failed, 1 skipped (screenshot helper, run separately)**, 6 Dec 2026 (release build). Full output: `evidence/test-summary.txt`. Screenshots of all 42 page/viewport combinations: `evidence/screenshots/`.

| Test | What it checks | Type | Result |
|---|---|---|---|
| T01 | `lang` attribute and UTF-8 on 21 pages | Static | Pass |
| T02 / T02b | title + description present and unique | Static | Pass |
| T03 | language switcher links to the same page, current language marked | Static | Pass |
| T04 | all internal links and assets resolve (21 pages) | Static | Pass |
| T05 | every image has `alt` | Static | Pass |
| T06 | one `h1`, no skipped heading levels | Static | Pass |
| T07 | Kazakh letters present after build | Static | Pass |
| T08 | skip link first, landmarks, `aria-current` | Static | Pass |
| T09 | form fields labelled, localized messages exist | Static | Pass |
| T10 | no third-party scripts or styles | Static | Pass |
| T11 | identical translation structure kk/ru/en | Static | Pass |
| T12 | colour contrast ≥ 4.5:1 (light + dark) | Static | Pass |
| T13 | no `[[FILL]]` placeholders in release | Release gate | Pass (failed until all facts were provided) |
| T14 | `.htaccess` HTTPS redirect, 404, CSP hash; sitemap | Static | Pass |
| E01 | no horizontal scroll at 320/390/768/1280 px, 21 pages each | Browser | Pass |
| E02 | switch en → kk → ru → en keeps Projects page | Browser | Pass |
| E03 | root language chooser | Browser | Pass |
| E04 | main navigation reaches all 7 pages | Browser | Pass |
| E05 / E06 | mobile menu open/Escape; no menu button on desktop | Browser | Pass |
| E07 | form validation messages in kk/ru/en + focus | Browser | Pass |
| E08 | valid form passes, input not rendered as HTML | Browser | Pass |
| E09 | skip link moves focus to `main` | Browser | Pass |
| E10 | reduced motion shows content immediately | Browser | Pass |
| E11 | works with JS disabled; form hidden | Browser | Pass |
| E12 | 404 page (live: status 404) | Browser | Pass (local) |
| E13 | no console errors on all pages | Browser | Pass |
| E14 | content visible if `main.js` fails to load | Browser | Pass |

**Live and manual tests (after deployment):**

| Test | Check | Result |
|---|---|---|
| L-01 | `BASE_URL=https://alikhan-z.free.nf pytest tests/test_e2e.py` on the public site | Not run (host's anti-bot check blocks automated browsers without its cookie) |
| L-02 | Site opens; language chooser and pages work on the deployed site | Pass (checked by me, 06.12.2026) |
| L-03 | Site served over HTTPS with a valid certificate | Pass (system certificate of the host) |
| L-04 | Browser compatibility: Firefox, Safari (iOS), Edge | Not run before the deadline (automated tests cover Chrome) |
| M-01 | Manual user test with another person | Not run before the deadline |

### 6.2 Requirements traceability

| AC | Requirement | Test(s) | Result |
|---|---|---|---|
| AC-01 | FR-01, NFR-09 | E03, T01 | Pass |
| AC-02 | FR-02 | T03, E02 | Pass |
| AC-03 | FR-05 | T13 (facts), manual review, screenshots | Pass |
| AC-04 | FR-06 | manual review, screenshots | Pass |
| AC-05 | NFR-01 | E01 | Pass |
| AC-06 | FR-03 | E04, E05, E06, T08 | Pass |
| AC-07 | NFR-03 | E09, T08 | Pass |
| AC-08 | NFR-03 | T05, T06, T09, T12 | Pass |
| AC-09 | FR-10 | E07, T09 | Pass |
| AC-10 | FR-10, NFR-04 | E08 | Pass |
| AC-11 | NFR-04, NFR-05 | T10, T14, L-03 | Pass locally; L-03 at launch |
| AC-12 | NFR-08 | E11, E14 | Pass |
| AC-13 | FR-08 | T04, manual review | Pass |
| AC-14 | FR-11 | E12, T14 | Pass |

### 6.3 Defects found and corrected

| ID | Defect | Found by | Correction | Verified by |
|---|---|---|---|---|
| DEF-1 | “Menu” button visible on desktop (JS removed `hidden` on all screens) | Screenshot review | Button hidden by CSS, shown only ≤ 640 px when JS runs | E06 |
| DEF-2 | Desktop navigation not aligned with content (`.wrap` margin overridden) | Screenshot review | Specific rule `.main-nav ul.wrap` | Screenshots |
| DEF-3 | No top spacing in `main` (`.wrap` padding overrode `main` padding) | Screenshot review | Rule moved to `main.wrap` | Screenshots |
| DEF-4 | Without JS the form could submit by GET and put the message into the URL/server logs | Agentic review | Form shown only when JS runs; email link remains | E11 (failed before, passes after) |
| DEF-5 | If `main.js` failed to load, animated sections stayed invisible | Agentic review | Content hidden only after the script itself starts | E14 (failed before, passes after) |

### 6.4 Security and dependability review

- **HTTPS:** `.htaccess` redirects HTTP → HTTPS (301); InfinityFree free SSL certificate for the subdomain.
- **Headers:** CSP `default-src 'self'` with the hash of the only inline script, `form-action 'none'`, `frame-ancestors 'none'`, `X-Content-Type-Options`, `Referrer-Policy`, `Permissions-Policy`.
- **Input validation:** client-side length and format checks; values are only URL-encoded into `mailto:`, never inserted into the DOM as HTML (E08). No server-side input exists.
- **Secrets:** none needed; hosting/FTP passwords never committed; `.htaccess` denies access to `.json/.py/.md` if uploaded by mistake.
- **Authentication:** not used (DD-5).
- **Graceful failure:** trilingual 404; site fully readable without JavaScript (E11, E14); no console errors (E13).
- **Backup:** Git repository (remote GitHub) + tagged release archive `release-v1.0.zip`.

---

## T7. AI workflow and agentic review

- **Exchanges:** six meaningful exchanges (planning, implementation, debugging, testing, review, refactoring) with exact prompts and complete responses are in `03_AI_Evidence.pdf`. Tool: Claude app (Anthropic), model Claude Opus 5.5, with a code-execution workspace.
- **Context engineering:** the agent received the full assignment PDF, my real profile facts, the repository map (`AGENTS.md`), explicit constraints (InfinityFree, no purchases, no fabricated claims, three languages) and the acceptance criteria — not a vague “make me a website”.

**Agentic review** — the agent was asked to review the code against requirements, security, accessibility and maintainability. I checked every important finding myself (tests or reading the code).

| # | Suggestion | Decision | Reason / evidence |
|---|---|---|---|
| R-01 | Use full Open Graph locales (`kk_KZ`, `ru_RU`, `en_US`) instead of `kk` | **Accepted** | OG spec uses `language_TERRITORY`; changed `og:locale`. |
| R-02 | `.htaccess` uses Apache 2.4 `Require all denied` only; add a 2.2-compatible fallback | **Accepted** | Hosting server version is not guaranteed; both blocks wrapped in `IfModule`. |
| R-03 | “No cookies” is not fully true: InfinityFree may set an anti-bot cookie | **Accepted** | Privacy statement and footer now say the site sets no cookies and the host may set a technical one. |
| R-04 | Without JS the form submits via GET and leaks the message into the URL | **Accepted** | Reproduced by test E11 (failed before fix); form now shown only with JS (DEF-4). |
| R-05 | Remove the inline script that adds the `js` class (the agent said it is a CSP risk and causes blank pages when JS fails) | **Corrected** | The blank-page problem was real (E14 failed), but the inline script was not the cause and is allowed by a CSP hash. I kept it for the menu/form and moved only the *hiding* of animated content into `main.js` (`motion` class). |
| R-06 | Remember the visitor's language in `localStorage` and auto-redirect from `/` | **Rejected** | Conflicts with the privacy statement (nothing stored) and makes it hard to reach other languages; the URL already carries the language. |
| R-07 | Add a Google web font for nicer typography | **Rejected** | Third-party request (privacy, NFR-04), slower load (NFR-06), and some fonts lack Kazakh glyphs. |

---

## T8. Deployment, launch evidence and reflection

### 8.1 Deployment steps

1. Created a free InfinityFree account and subdomain alikhan-z.free.nf (no purchases).
2. `python3 build.py --release` → `dist/`.
3. Uploaded `htdocs-upload.zip` (contents of `dist/`, incl. `.htaccess`) with File Manager → *Upload & Unzip* into `htdocs/`; checked that `index.html`, `.htaccess`, `kk/`, `ru/`, `en/`, `static/` are at the top level.
4. HTTPS: InfinityFree no longer issues custom certificates for free subdomains; `*.free.nf` is covered by the host's system-wide certificate. The site opened over `https://` after upload.
5. Ran the browser tests against the public URL and checked every language, page, asset, form and mobile layout by hand (L-01…L-04).

### 8.2 Launch record

| Item | Value |
|---|---|
| Public URL | https://alikhan-z.free.nf |
| Release tag / final commit | `v1.0` / `ac7f673` |
| Launch date | 6 December 2026 |
| Screenshots | `evidence/screenshots/` (release build, 42 files: 21 pages × desktop/mobile) |
| Hosting limitations | No PHP `mail()` on free plan (hence `mailto:`); InfinityFree anti-bot JavaScript check can block non-browser clients such as `curl`; daily hit limits; account may be suspended for inactivity; SSL must be issued manually; free subdomain only. |

### 8.3 Reflection

*Word count: 518.*

My first prompt was almost the opposite of good context engineering: I gave the AI agent the assignment PDF and one sentence, "do the task according to all conditions". The agent did not start by generating a pretty page. It first listed what it could not know about me — my major, my school, my subjects, hobbies and plans — and built the site around placeholders instead of inventing them. This was the most important change between the first prompt and the launch: the project moved from "generate a website" to "build a small system that can only be released when every fact is real". The release build refuses to run while any `[[FILL: …]]` marker is left, and test T13 fails for the same reason. Because of this, nothing on the site was invented by the AI; it only helped me phrase facts I gave it.

The second change was in architecture. A single HTML page with a JavaScript translation library would have been faster to generate, but it would have had one `<title>`, one `lang` value and would not work without JavaScript. We chose a small build script that renders a separate page for every language from three JSON files. This made the language switcher trivial — it always links to the same file name in another folder — and let the build check that Kazakh, Russian and English have exactly the same keys. I reviewed the Kazakh and Russian texts myself, because automated translation of words like "major" or "extracurricular" was often too literal.

What I verified: 196 automated checks on the built site, covering language attributes, UTF-8, broken links, headings, alt text, labels, colour contrast, the HTTPS redirect, and browser tests for navigation, language switching, the mobile menu, the contact form in three languages, keyboard use, reduced motion and the 404 page. Screenshots exposed three layout bugs that the tests did not catch at first — a "Menu" button on desktop, a misaligned navigation bar and missing top spacing — so I added tests for them. The agentic review found two real dependability problems: without JavaScript the form could leak a message into the URL, and if `main.js` failed to load, the animated sections stayed invisible. I wrote tests that failed on the old code before accepting the fixes. I also rejected suggestions that conflicted with my own requirements, such as storing the language in localStorage or loading a Google font.

Remaining limitations: the contact form depends on the visitor's email app, because free InfinityFree hosting does not allow PHP mail; the host's anti-bot check may set a cookie and blocks non-browser clients; the site has no private area, by design; and descriptions of my work projects are deliberately general, so they show less detail than a recruiter might want.

The next improvement is a portfolio section with one or two public projects on GitHub, with screenshots and a short technical write-up each, so that the Projects page shows real code instead of only internal work. After that I would like to add a Turkish or Japanese version, which the content model already supports by adding one more JSON file.

