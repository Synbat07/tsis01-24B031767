# Design

## Sitemap and wireframes

The site is one page with eight anchored blocks. Language buttons and the navigation are in the header, so every view offers them.

- Sitemap source: [`diagrams/sitemap.mmd`](diagrams/sitemap.mmd), image: [`diagrams/sitemap.png`](diagrams/sitemap.png)
- Desktop wireframe (editable SVG): [`diagrams/wireframe_desktop.svg`](diagrams/wireframe_desktop.svg)
- Mobile wireframe, menu closed and open (editable SVG): [`diagrams/wireframe_mobile.svg`](diagrams/wireframe_mobile.svg)

## UML diagrams

- Sequence diagram, switching and remembering the language: [`diagrams/sequence_language_switch.mmd`](diagrams/sequence_language_switch.mmd) (image: [`png`](diagrams/sequence_language_switch.png))
- Component diagram: [`diagrams/component.mmd`](diagrams/component.mmd) (image: [`png`](diagrams/component.png))

## Architecture and page structure

A static site with no build step and no server code: `index.html` (semantic markup), `css/style.css` (design tokens and responsive layout), `js/app.js` (language switching, list rendering, mobile menu) and three dictionaries `js/lang/en.js`, `ru.js`, `kk.js`. The page has the landmarks banner, navigation, main and contentinfo, one `h1`, an `h2` per block and an `h3` per card. Each block carries a `data-section` value. Visible text is kept in the dictionaries and presented by the same markup in every language, so content is separate from presentation. The English text is also written into the HTML by `tools/sync-static.js`, so the page shows its content without JavaScript.

## Navigation

Anchor links in the header lead to all eight blocks (two interactions at most on any screen). A skip link jumps to the main content. Below 48 rem the navigation collapses behind a menu button (`data-testid="menu"`) that sets `aria-expanded`, closes after a choice or with Escape and scrolls when the screen is short. The language buttons stay visible on every screen size.

## Language switching

`app.js` chooses the language in this order: a valid `?lang=` value; an unsupported `?lang=` value falls back to English; without the parameter, the language remembered from an earlier click; otherwise English. A click on KK, RU or EN replaces all marked texts, lists, the title and the meta description, sets `<html lang>` and `aria-pressed`, updates `?lang=` in the address bar and keeps the hash, so the visitor stays on the same section without a reload. There is no automatic detection from the browser language, so behaviour is predictable.

## Storage

Only `localStorage` key `site-lang` (value `kk`, `ru` or `en`) is used, written after an explicit click. There are no cookies set by the site, no database and no server-side storage. Source files are backed up by the Git repository (public GitHub) and by the copy on the hosting account.

## Design decisions and trade-offs

| ID | Decision | Alternatives | Benefits | Costs and risks | Mitigation |
| --- | --- | --- | --- | --- | --- |
| D-01 | Translate in the browser from three dictionaries | Three separate HTML files, one per language | One layout to maintain, instant switch without reload, the visitor keeps the scroll position, no duplicated markup | Needs JavaScript; search engines mostly see the English default | English markup is generated into the HTML (`tools/sync-static.js`) and a `noscript` message names all three languages |
| D-02 | One page with anchored blocks | A separate HTML file per block | No broken links between pages, simple navigation, the required `data-section` blocks live together | Long page; only anchors can be linked to; whole page loads at once | Page is about 30 KB; sticky header with navigation and skip link |
| D-03 | No login and no back end | Login-protected area for private content | Smallest attack surface, nothing to leak, no threat model to maintain | No place for private photos or documents | Private content is simply not published (see `02_content_privacy.md`) |
| D-04 | System fonts, no external scripts or CDNs | Web fonts and a CSS framework | Everything is same-origin over HTTPS, no tracking by third parties, fast first load, strict Content-Security-Policy | Less typographic control; look may differ per operating system | Font stack with sensible fallbacks; layout tested with Cyrillic and Kazakh letters |
| D-05 | Default language is English and the remembered choice is saved only after a click | Detect the browser language; save on first visit | Predictable for reviewers and automated checks; no storage before a choice | Kazakh and Russian readers need one click | Language buttons are always visible; `?lang=` links can be shared |

## Reused components

No third-party code, fonts, images or icons are part of the site. The favicon is an original SVG. Development tools (pytest, Playwright, Mermaid CLI) are not shipped in `src/`. Every item is listed in [`../LICENSES.md`](../LICENSES.md).
