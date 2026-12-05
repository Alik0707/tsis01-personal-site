# TSIS #01 — AI Evidence (03_AI_Evidence)

**Student:** Alikhan Zhanybekov · **Tool / platform:** Claude app (Anthropic) · **Model:** Claude Opus 5.5 (shown in the app) with a code-execution workspace · **Date:** 5 December 2026 (Asia/Almaty)

**How to read this file.** Exchanges 1–2 are my own messages to the AI and its replies, copied exactly. In exchanges 3–6 the agent worked autonomously inside the same session (planning → coding → running tools); for these the “prompt” is the task the agent set itself from my request and the “response” is its complete output, identified by the Git commit that contains it. Full outputs (all files) are in the repository at the listed commits.

---

## Exchange 1 — Planning (requirements, scope, what is unknown)

**Prompt (exact):** attached file `Lesson_14_-_Software_Engineering_-_TSIS_01.pdf` (assignment, 55 slides) and the text:

> Сделай задание по всем условиям

**Response (exact, first message from the AI):**

> Начинаю делать TSIS #01 целиком: сайт на трёх языках (kk/ru/en), исходники с README/AGENTS.md и UML, а также 01_Report.pdf, 03_AI_Evidence.pdf и 04_Demo.txt.
>
> Задание прямо запрещает выдуманные факты, поэтому для части контента мне нужны твои реальные данные. Пока сайт собирается, напиши в ответ:
>
> 1. Специальность (major) в KBTU и курс
> 2. Школа, которую окончил (название, город, год)
> 3. 4–6 пройденных предметов, которые хочешь показать
> 4. Хобби, достижения, внеучебная активность
> 5. Планы на учёбу и карьеру (1–2 предложения)
> 6. Публичный email для связи, GitHub и LinkedIn, если есть
> 7. Какую платформу для vibe coding указать (например, Bolt.new) и какой у тебя ID студента для поддомена
>
> Всё, чего я не знаю, будет помечено в одном файле контента. Сборка не пропустит релиз, пока в нём остаются такие пометки.

**First usable output (initial version):** commits `04819d2`, `598e3dd`, `7b7c4a8` — content files with `[[FILL: …]]` placeholders, Jinja2 templates, `build.py` with translation-structure and placeholder checks, CSS and JS. First build output (exact):

```
WARNING: <n> content placeholder(s) left:   (one line per unknown fact)
Built 21 pages in 3 languages + root, 404, sitemap -> dist/ (assets v01f68908)
```

**My evaluation.** Good: the AI did not invent my biography and asked for exactly the facts the brief requires. It also picked a static architecture that fits free hosting. Problem: my prompt had no context, so the first plan relied on the AI reading the PDF; next time I would give the requirements and constraints directly.

---

## Exchange 2 — Implementation (real content)

**Prompt (exact, my reply):**

> 1)ВТИПО 2) школа инфо технолоогии и инженририи 3 год обучения 3)web-dev, operatiin system ,OOP,calculus,4) баскетбол школьные годы волейбол игра на гитаре и укулеле. Достижение алтын белги школы выпускник программы tech orda 2025-2026 выпускник каспи лаб 2026 уже работаю полгода Java Backend dev in tele2 карьера и планы поработать теперь в международной компании на позиции софт инденера или ии инженера  пока это скажи теперь что делать надо

**Response (exact):**

> Принял, внёс всё на сайт на трёх языках: ВТиПО, 3 курс; Web Dev, OS, ООП, Calculus; баскетбол, волейбол, гитара и укулеле; Алтын белгі, Tech Orda, Kaspi Lab, Tele2; планы. Все 31 браузерный и статический тест проходят.
>
> Чтобы закрыть контент, осталось 5 вещей:
>
> 1. Название школы, город и год выпуска
> 2. Публичный email для сайта
> 3. Ссылка на GitHub (или скажи, что репозиторий будет на платформе вроде Bolt)
> 4. ID студента для поддомена InfinityFree
> 5. Какую vibe-coding платформу и модель указать
>
> Пока ты отвечаешь, я пишу отчёт, UML-диаграммы и AI-evidence. В конце дам короткий список того, что можно сделать только тебе: деплой, тест с другим человеком, скриншоты и отправка письма.

**Code produced:** commit `ac1100d` — Education, Subjects, Activities and Plans filled in kk/ru/en; placeholders reduced to 10 (school name/city/year, email, GitHub, repository, subdomain).

**My evaluation.** I checked every line against what I said. Accepted: translation of “ВТиПО” as *Computing Systems and Software*. Corrected by me / to check: “31 tests” in the reply is inaccurate: the suite has 30 test functions (one only saves screenshots) that expand to 197 test cases; Kazakh wording reviewed by me. Tech Orda and Kaspi Lab are described only as “graduate”, without invented details — correct.

---

## Exchange 3 — Debugging (layout defects found on screenshots)

**Prompt (agent task):** “Render the built site at 1280 px and 390 px in Chrome, look at the screenshots and fix layout defects.”

**Response (complete):** the agent took screenshots (`/en/index.html` desktop, `/kk/education.html` mobile, `/ru/contact.html`) and reported three defects, then fixed them:

1. *“Menu” button visible on desktop* — cause: `main.js` set `toggle.hidden = false` on every screen size. Fix: `.menu-toggle { display: none; }` and show it only in the mobile media query when JS runs; removed the `hidden` attribute and the JS line.
2. *Navigation not aligned with content* — cause: `.main-nav ul { margin: 0; padding: 0 }` overrode `.wrap`. Fix: `.main-nav ul.wrap { margin: 0 auto; padding: 0 1.25rem 0.7rem; }`.
3. *No space above the page title* — cause: `.wrap { padding: 0 1.25rem }` overrode `main { padding-top }`. Fix: selector changed to `main.wrap`.

Second screenshots confirmed the fixes (in commit `7b7c4a8`).

**My evaluation.** All three defects were real and visible in the screenshots; I accepted the fixes. I asked for a test so it cannot come back → test E06 (no menu button on desktop).

---

## Exchange 4 — Testing

**Prompt (agent task):** “Write automated tests that cover every acceptance criterion AC-01…AC-14: static checks on the built HTML and browser tests with Playwright, at least 12 tests, include navigation, language switching, responsive layout, links, forms, accessibility, error handling.”

**Response (complete):** commit `089ab84` — `tests/test_static.py` (T01–T14) and `tests/test_e2e.py` (E01–E13). Exact result of the first run:

```
FAILED tests/test_static.py::test_T13_release_has_no_placeholders - Assertion...
1 failed, 176 passed in 0.38s        (static)
18 passed, 1 skipped in 13.37s       (browser)
```

**My evaluation.** T13 failing is correct behaviour: it is the release gate for placeholders. I verified the contrast test by hand for one pair (text #1c1d21 on #fbfaf7 ≈ 16:1). Missing coverage: real browsers other than Chrome and the deployed URL — added as live tests L-01…L-04 in the report.

---

## Exchange 5 — Agentic code review

**Prompt (agent task):** “Review the repository against the requirements (FR/NFR), security, accessibility and maintainability. For each finding give the evidence, and say whether it should be accepted.”

**Response (complete list of findings):**

| # | Finding | Agent's proposal |
|---|---|---|
| R-01 | `og:locale` is `kk`/`ru`/`en`, Open Graph expects `kk_KZ` etc. | Add `locale` to content files |
| R-02 | `.htaccess` uses only Apache 2.4 `Require all denied` | Add 2.2 fallback in `IfModule` |
| R-03 | Privacy text says “no cookies”, but InfinityFree's anti-bot system can set one | Reword in all languages |
| R-04 | Without JS the form submits by GET → message in URL and server logs | Hide the form unless JS runs |
| R-05 | Inline script adds `js` class; if `main.js` fails, `.reveal` sections stay at opacity 0 | Remove the inline script |
| R-06 | Remember language in `localStorage`, auto-redirect from `/` | Optional improvement |
| R-07 | Use a Google web font for typography | Optional improvement |

**My evaluation and decisions:** accepted R-01, R-02, R-03, R-04; **corrected** R-05 (the blank-page bug is real, but the inline script is not the cause and is CSP-whitelisted by hash; only the hiding moved into `main.js`); **rejected** R-06 (stores data and breaks the privacy statement; URL already carries the language) and R-07 (third-party request, slower, Kazakh glyph risk). Evidence for R-04 and R-05: new tests E11/E14 **failed on the old commit `089ab84`** and pass after the fix (`evidence/review-regression.txt`).

---

## Exchange 6 — Refactoring (applying the review)

**Prompt (agent task):** “Apply the accepted and corrected review items with minimal changes and keep all tests green.”

**Response (complete diff, commit `013159e`, source files):**

```diff
commit 013159e8cfeac6761ba061d1c72f2ce9625fae32
Author: Alikhan Zhanybekov <alikhan@users.noreply.github.com>
Date:   Sat Dec 5 16:29:02 2026 +0500

    Apply agentic review: hide no-JS form, reveal only after script runs, og:locale, Apache 2.2/2.4 deny rules

diff --git a/deploy/.htaccess b/deploy/.htaccess
index 0323c11..207ef72 100644
--- a/deploy/.htaccess
+++ b/deploy/.htaccess
@@ -24,5 +24,11 @@ Options -Indexes
 
 # Do not serve source or dot files if they are uploaded by mistake
 <FilesMatch "\.(json|py|md|mmd|puml|lock)$">
-  Require all denied
+  <IfModule mod_authz_core.c>
+    Require all denied
+  </IfModule>
+  <IfModule !mod_authz_core.c>
+    Order allow,deny
+    Deny from all
+  </IfModule>
 </FilesMatch>
diff --git a/static/css/style.css b/static/css/style.css
index b10aaaa..448438a 100644
--- a/static/css/style.css
+++ b/static/css/style.css
@@ -127,8 +127,9 @@ p { margin: 0 0 0.75rem; }
 .contact-links li { margin-bottom: 0.4rem; overflow-wrap: anywhere; }
 .contact-links span { color: var(--muted); }
 
-/* Form */
-.contact-form { display: grid; gap: 1rem; max-width: 34rem; }
+/* Form: shown only when JavaScript runs, otherwise a no-JS browser would put the message into a GET URL */
+.contact-form { display: none; }
+.js .contact-form { display: grid; gap: 1rem; max-width: 34rem; }
 .field label { display: block; font-weight: 600; margin-bottom: 0.3rem; }
 .field input, .field textarea {
   width: 100%; font: inherit; color: var(--text); background: var(--surface);
@@ -161,10 +162,10 @@ p { margin: 0 0 0.75rem; }
 .footer-row p { margin: 0.2rem 0; }
 
 /* Animation: content fades in once. Disabled for users who ask for less motion. */
-.js .reveal { opacity: 0; transform: translateY(8px); transition: opacity 0.5s ease, transform 0.5s ease; }
-.js .reveal.is-visible { opacity: 1; transform: none; }
+.motion .reveal { opacity: 0; transform: translateY(8px); transition: opacity 0.5s ease, transform 0.5s ease; }
+.motion .reveal.is-visible { opacity: 1; transform: none; }
 @media (prefers-reduced-motion: reduce) {
-  .js .reveal { opacity: 1; transform: none; transition: none; }
+  .motion .reveal { opacity: 1; transform: none; transition: none; }
   .card a { transition: none; }
 }
 
@@ -182,5 +183,5 @@ p { margin: 0 0 0.75rem; }
 
 @media print {
   .site-header, .skip-link, .contact-form, .site-footer a { display: none; }
-  .js .reveal { opacity: 1; transform: none; }
+  .motion .reveal { opacity: 1; transform: none; }
 }
diff --git a/static/js/main.js b/static/js/main.js
index 5d3b5c4..7597da2 100644
--- a/static/js/main.js
+++ b/static/js/main.js
@@ -22,8 +22,10 @@
     });
   }
 
-  // 2. Reveal animation
+  // 2. Reveal animation. Content is hidden only after this script has run,
+  //    so a failed script load can never leave the page blank.
   var items = document.querySelectorAll(".reveal");
+  document.documentElement.classList.add("motion");
   if ("IntersectionObserver" in window) {
     var io = new IntersectionObserver(function (entries) {
       entries.forEach(function (entry) {
diff --git a/templates/base.html b/templates/base.html
index 75a0474..933521d 100644
--- a/templates/base.html
+++ b/templates/base.html
@@ -13,7 +13,7 @@
   <link rel="alternate" hreflang="x-default" href="{{ site.baseUrl }}/">
   <meta property="og:title" content="{{ p.title }}">
   <meta property="og:description" content="{{ p.description }}">
-  <meta property="og:locale" content="{{ t.lang }}">
+  <meta property="og:locale" content="{{ t.locale }}">
   <link rel="icon" href="../static/img/favicon.svg" type="image/svg+xml">
   <link rel="stylesheet" href="../static/css/style.css?v={{ version }}">
   <script>{{ inline_js | safe }}</script>
```

Test result after refactoring (exact): `1 failed, 195 passed, 1 skipped` — the only failure is the placeholder gate T13.

**My evaluation.** The diff is small and limited to the findings; behaviour is protected by tests E11 and E14. I checked that the CSP hash in `.htaccess` still matches the inline script (test T14).

---

## Summary of AI use (AI-use record)

| Tool / date | Prompt summary | Output used | Problems found | Changes made by me | Verification |
|---|---|---|---|---|---|
| Claude Opus 5.5, 05.12.2026 | Do TSIS #01 by all conditions (PDF) | Plan, architecture, skeleton site | Unknown personal facts | Gave real data; placeholders kept | Release gate T13 |
| same | My real profile data | Content in kk/ru/en | Test count in reply misleading; kk wording | Reviewed kk/ru texts | Screenshots, T11 |
| same | Screenshot debugging | 3 CSS/JS fixes | — | Asked for a regression test | E06 |
| same | Write tests for AC-01…AC-14 | 30 test functions / 197 cases | No live/browser-matrix tests | Added L-01…L-04 to plan | pytest output |
| same | Code review | 7 findings | R-05 diagnosis wrong | 4 accepted, 1 corrected, 2 rejected | E11, E14 before/after |
| same | Apply review | Diff `013159e` | — | — | Full test run |
