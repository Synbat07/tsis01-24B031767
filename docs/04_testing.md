# Testing, security and quality

## Automated checks

30 Playwright/pytest test functions (42 runs with language variants) cover AC-01 to AC-15, required markers, console errors, insecure URLs and secrets, page weight, contrast, placeholders and the regression tests for the review findings. Results per test: [`tests.csv`](tests.csv). Last run: 42 passed, Chromium only (WebKit and Firefox not tested). Command: `python -m pytest -v`.

## Manual user testing

Not yet done. One person other than the author must open the hosted site on a phone and a computer, complete the tasks (switch language, find education, open the contact link, use the menu) and report problems. Name, date and results must be written here after the real session; none is invented.

## Defects and corrections

Defects found by the agentic review and fixed: see [`05_ai_review.md`](05_ai_review.md) (R-01, R-03, R-12 and others) and [`evidence/review_verification.txt`](evidence/review_verification.txt).

## HTTPS, input validation, secrets, authentication, failure handling, backup

- HTTPS: the hosted site must be opened over HTTPS; a test fails if any `http://` resource appears in the source.
- Input validation: the site has no forms; the only inputs are `?lang=` (whitelisted to kk, ru, en) and link URLs (only `https:` and `mailto:`).
- Secrets: a test scans the source for key and password patterns; none are committed.
- Authentication: none, by design (D-03).
- Failure handling: English markup is present without JavaScript; a `noscript` message names all three languages; a missing translation falls back to English.
- Backup: the public Git repository plus the copy in `htdocs`.
