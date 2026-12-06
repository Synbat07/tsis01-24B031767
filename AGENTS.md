# Agent instructions

## Scope

Static personal website of Synbat (KBTU student) in Kazakh, Russian and English: one page with eight blocks (intro, education, subjects, activities, projects, plans, contact, privacy). No back end, no login, no analytics. Site files live in `src/` and are uploaded unchanged to the `htdocs` folder of InfinityFree. Tests are in `tests/`, helper scripts in `tools/`, engineering documents in `docs/`.

## Commands

- Serve the site locally: `python -m http.server 8000 --directory src`, then open http://localhost:8000
- After editing `src/js/lang/en.js`, regenerate the static English markup: `node tools/sync-static.js` (check only: `node tools/sync-static.js --check`)
- Install test tools once: `pip install pytest playwright`, then `python -m playwright install chromium`
- Run all tests: `python -m pytest -v`

## Conventions

- All visible text lives in `src/js/lang/en.js`, `ru.js` and `kk.js` with identical key trees. Do not hard-code text in `app.js`.
- Put text into the page with `textContent` only, never `innerHTML`. Links are `https:` or `mailto:` only; external links use `target="_blank" rel="noopener noreferrer"`.
- Keep the markers required by the automated checks: `data-testid="lang-kk|lang-ru|lang-en"` and `data-testid="menu"`, and `data-section` values `intro, education, subjects, activities, projects, plans, contact, privacy`.
- Colours come from the CSS variables in `:root`; text contrast stays at 4.5:1 or better.
- No external fonts, scripts, images or analytics. Everything is loaded from the same origin over HTTPS.
- All files are UTF-8. Commit small changes with meaningful messages that name the requirement or finding they address.
- Never commit passwords, tokens, hosting credentials, test logins, phone numbers, addresses, grades, documents or private photos.

## Acceptance criteria

The full list is in `docs/requirements.csv` (AC-01 to AC-16). In short:

- Switching between KK, RU and EN changes all text, `<html lang>`, the title and the description, and keeps the visitor on the same section; the language is remembered after a click and `?lang=` works.
- Education, subjects, contact and privacy content is present in all three languages; there is no phone number or address.
- No horizontal scrolling at 375 px; the mobile menu opens and navigates; everything works with a keyboard with a visible focus indicator; every image has alt text.
- External links use HTTPS and open safely; the public site has no broken links or `http://` resources.

- Public repository: no secrets or private data.
- All hosting platforms, URLs and assets use HTTPS.
