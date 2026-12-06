# Requirements baseline

Source of truth for every requirement, user story and acceptance criterion: [`requirements.csv`](requirements.csv) (IDs FR-, NFR-, US-, AC-). This file explains the context around them. Test results are traced in [`tests.csv`](tests.csv).

## Target audience

| Audience | Why they visit | Languages they are likely to read |
| --- | --- | --- |
| Course instructor and graders | Check scope, evidence and engineering process | English |
| University, exchange and internship reviewers | Learn the owner's education, subjects, projects and plans | English, Russian |
| Recruiters and potential employers | Judge skills and find a safe way to make contact | English, Russian |
| Classmates, friends and relatives | See what the owner studies and does | Kazakh, Russian |

## User goals

| Goal | Requirement IDs |
| --- | --- |
| Read everything in my own language (Kazakh, Russian or English) and not get lost when switching | FR-01, FR-11, US-01, US-02 |
| Understand in under a minute who the owner is and what they study | FR-02, FR-03, US-03, US-10 |
| Judge the owner's skills from accurate descriptions of subjects and projects | FR-04, FR-06, US-04, US-08 |
| Get in touch without the site exposing private data | FR-08, US-06 |
| Trust the site: HTTPS, privacy statement, no tracking | FR-09, FR-12, NFR-04, NFR-05 |
| Use the site comfortably on a phone and with a keyboard or screen reader | FR-10, NFR-01, NFR-03, US-05, US-09 |

## Scope

In scope:

- One original, static personal website with eight content blocks: intro, education, subjects, activities, projects, plans, contact, privacy.
- Complete Kazakh, Russian and English versions of content, navigation labels, buttons, validation or error messages and page metadata.
- Responsive layout for desktop and mobile, with accessible navigation.
- Publication on a free InfinityFree subdomain over HTTPS.
- Engineering evidence: requirements, design and UML sources, tests with traceability, AI exchanges, agentic review, deployment evidence and reflection.

## Constraints

- Individual work; the site, text and design must be the owner's own and not similar to another student's site.
- Free hosting and a free subdomain only; no purchased host, domain or AI subscription.
- Public GitHub repository named `tsis01-24B031767`, public from the start, with no secrets or private data, including in the commit history.
- Every hosting platform, URL and asset must work over HTTPS.
- All text files are UTF-8; keys, column names and ID patterns in the submission files stay unchanged.
- Automated-check markers are required: `data-testid="lang-kk|lang-ru|lang-en"` (and `menu` if the buttons sit in a mobile menu), `data-section` values, `<html lang>` that follows the selected language, viewport meta, meaningful `<title>`, alt text on images, no horizontal scrolling at 375 px.
- Deadline: Sunday 6 December 2026, 23:59 (UTC+5). Only the commit tagged `v1.0` and referenced in the form is graded.

## Risks

| ID | Risk | Likelihood | Impact | Mitigation |
| --- | --- | --- | --- | --- |
| RK-01 | Not enough time: the work must be finished within four days | Medium | High | Two short iterations, deployment on day 3, buffer day before the deadline |
| RK-02 | Kazakh text is machine-generated and sounds unnatural or wrong | High | Medium | Owner reviews every Kazakh string, one glossary for repeated terms, a second reader if possible |
| RK-03 | Oversharing of personal information | Medium | High | Every fact is classified public, private or omitted (T2); privacy block published; nothing from the exclusion list |
| RK-04 | AI invents achievements or claims | Medium | High | Only facts supplied by the owner are used; every claim is checked by the owner before release |
| RK-05 | Copyright problems with photos, icons or fonts | Low | Medium | Own work, system fonts and self-made SVG icons; every reused item is listed in `LICENSES.md` |
| RK-06 | Site looks like other AI-generated student sites | Medium | High | Original structure, wording and visual identity based on the owner's own content and decisions |
| RK-07 | Free hosting limits: account activation delay, late HTTPS certificate, downtime or anti-bot checks | Medium | Medium | Deploy early, test the hosted site, record every limitation in `known_limitations` and `docs/06_deployment.md` |
| RK-08 | Teacher checkpoints do not fit the timetable | Medium | Medium | Ask for slots early; record only checkpoints that really took place |
| RK-09 | Account compromise (GitHub, hosting) | Low | High | Two-factor authentication, no credentials in the repository or in screenshots |

## Exclusions

- No login or authentication. A cosmetic login earns no credit, and a real one needs a threat model and ongoing maintenance that this small site does not justify.
- No back end, database or user-generated content.
- No phone number, home address, grades, documents, private identifiers or private photos.
- No analytics, advertising or tracking cookies.
- No additional languages beyond Kazakh, Russian and English (optional extras are out of scope).
- No purchased hosting, domain or subscription.

## Backlog and iterations

Planned dates are a plan, not a record. Status is updated when work is really done.

| Rank | Backlog item | Requirements | Priority | Iteration | Status |
| --- | --- | --- | --- | --- | --- |
| 1 | Language engine and three translation dictionaries | FR-01, US-01, AC-01..AC-03 | high | 1 | planned |
| 2 | Page skeleton with all eight `data-section` blocks and semantic landmarks | FR-02..FR-05, FR-08, FR-09 | high | 1 | planned |
| 3 | Responsive layout and mobile menu | FR-10, NFR-01, NFR-02, US-05 | high | 1 | planned |
| 4 | Owner-approved content in three languages | FR-02..FR-05, FR-08, FR-09 | high | 1 | planned |
| 5 | Accessibility pass: focus, contrast, alt text | NFR-03, US-09, US-10 | high | 1 | planned |
| 6 | Projects and plans sections | FR-06, FR-07, US-08 | medium | 2 | planned |
| 7 | Language persistence and `?lang=` parameter | FR-11, US-02 | medium | 2 | planned |
| 8 | Privacy, security and performance hardening | NFR-04..NFR-06 | high | 2 | planned |
| 9 | Deployment to InfinityFree over HTTPS and hosted-site checks | FR-12, US-11 | high | 2 | planned |
| 10 | Evidence package: report, AI evidence, presentation | all | high | 2 | planned |

Iteration 1 (core, local): items 1-5. Iteration 2 (completion and launch): items 6-10.

Changes after each supervision checkpoint are recorded in [`08_checkpoints.md`](08_checkpoints.md) and summarised here.

| Checkpoint | Held | What changed in requirements |
| --- | --- | --- |
| 01 Requirements approval | not yet recorded | to be filled from the real checkpoint |
