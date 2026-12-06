# Review task: personal website (TSIS #01)

You are an independent code reviewer. This is a READ-ONLY task: do not create, modify or delete any file, and do not run commands that write files.

## Context
A student built a static personal website (HTML, CSS, vanilla JavaScript, no build step, no backend) in Kazakh, Russian and English. It will be hosted on free InfinityFree hosting over HTTPS and its GitHub repository is public. The site content currently contains `TODO` placeholders on purpose; ignore the placeholders themselves and review the code and structure.

## Repository map (root: /home/claude/tsis01-24B031767)
- `src/index.html` : single page, 8 sections with `data-section`, language buttons with `data-testid`
- `src/css/style.css` : design tokens, responsive layout, mobile menu
- `src/js/app.js` : language switching, list rendering, mobile menu, ?lang= parameter, localStorage
- `src/js/lang/en.js`, `ru.js`, `kk.js` : translation dictionaries
- `tests/` : Playwright and pytest checks
- `docs/requirements.csv` : requirements, user stories and acceptance criteria (AC-01..AC-16)

## Requirements to check against (summary of docs/requirements.csv)
- Language buttons on every main page; switching changes all visible text and `<html lang>` (kk, ru, en), keeps the visitor on the same section, and translates title and meta description.
- Language is remembered; `?lang=en` works; an unsupported value falls back to the default without errors.
- 375 px wide screen: no horizontal scrolling; a mobile menu that opens and navigates.
- Keyboard operation with visible focus; every image has alt text; text contrast at least 4.5:1.
- External links use HTTPS and open in a new tab with `rel="noopener noreferrer"`.
- Privacy: no phone number, address, grades, documents, tracking or analytics; no secrets; HTTPS only; translations are inserted as text, never as HTML.
- Performance: at most 500 KB on first load; no render-blocking third-party resources.
- Maintainability: content separated from presentation; code understandable by a student who must explain it.

## What to review
1. Requirements compliance (AC-01..AC-16): where does the code fail or only partly meet them?
2. Security: injection risks, unsafe URL schemes, `target="_blank"` handling, storage use, missing hardening that is realistic for a static site on shared hosting.
3. Accessibility (WCAG 2.2 AA): landmarks, headings, names and roles, focus handling, language of parts, menu pattern, contrast, reduced motion.
4. Maintainability: duplication, fragile code, naming, comments, anything a student would struggle to explain.

## Method
Read the files listed above (use Read, Grep, Glob; Bash only for read-only commands such as `cat` or `wc`). Base every finding on code you actually read.

## Output format
A numbered table with columns: ID (F-01...), severity (high, medium or low), category (requirements, security, accessibility, maintainability), file and line, evidence (quote the code), why it matters, suggested fix. At most 15 findings, most important first. Do not pad the list: if you are unsure about a finding, say so. After the table, list briefly what you checked and found fine.
