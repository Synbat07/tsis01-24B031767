# TSIS #01 personal website

## Student

Synbat, KBTU. Course: AI-Driven Software Engineering (Software Engineering, TSIS #01). Student ID: 24B031767. Group: Tue, 13 - 16.

## Links

- Repository: https://github.com/Synbat07/tsis01-24B031767
- Public site: the HTTPS address is in `submission.json` (`site_url`) and in `submission/04_Demo.txt`
- Release tag: `v1.0`

## Scope

An original personal website in Kazakh, Russian and English: introduction, education, subjects, activities, projects, plans, contact and a privacy statement. It works on desktop and mobile, is keyboard accessible, uses no tracking and has no login. The work is documented as one traceable engineering process (requirements, design, implementation with AI, tests, agentic review, deployment, reflection). Acceptance criteria: `docs/requirements.csv`.

## How to run

```bash
python -m http.server 8000 --directory src
```

Open http://localhost:8000. Run the tests (Python 3.10+ and Node.js are needed):

```bash
pip install pytest playwright
python -m playwright install chromium
python -m pytest -v
```

After changing `src/js/lang/en.js`, run `node tools/sync-static.js` so the static English markup stays in sync. Deployment: upload the contents of `src/` to the `htdocs` folder of the hosting account (see `docs/06_deployment.md`).

## Repository map

| Path | What it holds |
| --- | --- |
| `src/` | The website exactly as uploaded to `htdocs` (`index.html`, `css/`, `js/`, `favicon.svg`) |
| `tests/` | Playwright and pytest checks |
| `tools/` | `sync-static.js` keeps the static English markup equal to `en.js` |
| `docs/` | Requirements, content and privacy, design, testing, AI review, deployment, reflection, checkpoints, CSV files |
| `docs/diagrams/` | Mermaid sources and rendered images, wireframes (SVG) |
| `docs/evidence/` | Initial prompt, first output, review prompt, verification output, screenshots |
| `ai/` | Records of the AI exchanges |
| `submission/` | Files for the submission package |
| `LICENSES.md` | Source, owner and license of every reused item |
| `submission.json` | Data for the submission form |

> This repository is public. Never commit passwords, tokens, test logins or private data.
> Every hosting platform and public URL used in this project must work over HTTPS.
