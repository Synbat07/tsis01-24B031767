"""Automated checks for the personal website (src/). Run: python -m pytest -v"""
import re
from pathlib import Path

import pytest

SRC = Path(__file__).resolve().parent.parent / "src"
LANGS = {"kk": "Сәлем", "ru": "Привет", "en": "Hello"}
SECTIONS = ["intro", "education", "subjects", "activities", "projects", "plans", "contact", "privacy"]


def open_site(page, base_url, query=""):
    page.goto(f"{base_url}/index.html{query}")
    page.wait_for_load_state("load")


# ---- AC-01 .. AC-03: language switching and metadata -------------------------
@pytest.mark.parametrize("lang", ["kk", "ru", "en"])
def test_ac01_language_switch_changes_text_and_html_lang(page, base_url, lang):
    open_site(page, base_url)
    page.click(f'[data-testid="lang-{lang}"]')
    assert page.get_attribute("html", "lang") == lang
    assert LANGS[lang] in page.inner_text("h1")
    assert page.get_attribute(f'[data-testid="lang-{lang}"]', "aria-pressed") == "true"


def test_ac02_stays_on_section_and_no_untranslated_keys(page, base_url):
    open_site(page, base_url, "#subjects")
    for lang in ("kk", "ru", "en"):
        page.click(f'[data-testid="lang-{lang}"]')
        assert page.evaluate("location.hash") == "#subjects"
        empty = page.evaluate(
            "Array.from(document.querySelectorAll('[data-i18n]')).filter(e => !e.textContent.trim()).length")
        assert empty == 0
        body = page.inner_text("body")
        assert not re.search(r"\b(ui|nav|sections|content|meta)\.[a-zA-Z]+", body)


@pytest.mark.parametrize("lang", ["kk", "ru", "en"])
def test_ac03_title_and_description_follow_language(page, base_url, lang):
    open_site(page, base_url)
    page.click(f'[data-testid="lang-{lang}"]')
    titles = {"kk": "Жеке сайт", "ru": "Персональный сайт", "en": "Personal website"}
    assert titles[lang] in page.title()
    desc = page.get_attribute('meta[name="description"]', "content")
    assert desc and desc.strip()
    if lang != "en":
        assert re.search(r"[А-Яа-яӘәҒғҚқҢңӨөҰұҮүІі]", desc)


# ---- AC-04, AC-05: persistence and URL parameter ----------------------------------
def test_ac04_language_is_remembered_after_reload(page, base_url):
    open_site(page, base_url)
    page.click('[data-testid="lang-kk"]')
    page.goto(f"{base_url}/index.html")  # no ?lang= in the URL
    assert page.get_attribute("html", "lang") == "kk"


def test_ac05_lang_parameter_and_unsupported_fallback(page, base_url):
    open_site(page, base_url, "?lang=ru")
    assert page.get_attribute("html", "lang") == "ru"
    open_site(page, base_url, "?lang=xx")
    assert page.get_attribute("html", "lang") == "en"
    assert page.console_errors == []


# ---- AC-06, AC-07, AC-10, AC-11: content (these also guard against placeholders) ---
@pytest.mark.parametrize("lang", ["kk", "ru", "en"])
def test_ac06_education_shows_kbtu_and_more_than_one_entry(page, base_url, lang):
    open_site(page, base_url, f"?lang={lang}")
    section = page.locator('[data-section="education"]')
    assert "KBTU" in section.inner_text()
    assert section.locator("li.card").count() >= 2


@pytest.mark.parametrize("lang", ["kk", "ru", "en"])
def test_ac07_every_subject_has_title_and_description(page, base_url, lang):
    open_site(page, base_url, f"?lang={lang}")
    cards = page.locator('[data-section="subjects"] li.card')
    assert cards.count() >= 1
    for i in range(cards.count()):
        assert cards.nth(i).locator("h3").inner_text().strip()
        assert cards.nth(i).locator("p").first.inner_text().strip()


def test_ac10_contact_has_working_link_and_no_phone_or_address(page, base_url):
    open_site(page, base_url)
    links = page.locator('[data-section="contact"] a')
    assert links.count() >= 1
    href = links.first.get_attribute("href")
    assert href.startswith(("https://", "mailto:"))
    text = page.inner_text("body")
    assert not re.search(r"\+?\d[\d\s().-]{8,}\d", text), "looks like a phone number"


@pytest.mark.parametrize("lang", ["kk", "ru", "en"])
def test_ac11_privacy_statement_is_complete(page, base_url, lang):
    open_site(page, base_url, f"?lang={lang}")
    assert page.locator('[data-section="privacy"] li.card').count() >= 5
    assert "cookie" in page.inner_text('[data-section="privacy"]').lower()


# ---- AC-08, AC-09: mobile layout and menu ----------------------------------------------
@pytest.mark.parametrize("lang", ["kk", "ru", "en"])
def test_ac08_no_horizontal_scroll_at_375px(browser, base_url, lang):
    ctx = browser.new_context(viewport={"width": 375, "height": 700})
    pg = ctx.new_page()
    pg.goto(f"{base_url}/index.html?lang={lang}")
    widths = pg.evaluate("[document.documentElement.scrollWidth, document.documentElement.clientWidth]")
    ctx.close()
    assert widths[0] <= widths[1], widths


def test_ac09_mobile_menu_opens_and_navigates(browser, base_url):
    ctx = browser.new_context(viewport={"width": 375, "height": 700})
    pg = ctx.new_page()
    pg.goto(f"{base_url}/index.html")
    assert not pg.locator("#site-nav").is_visible()
    pg.click('[data-testid="menu"]')
    assert pg.get_attribute('[data-testid="menu"]', "aria-expanded") == "true"
    assert pg.locator("#site-nav").is_visible()
    pg.click('#site-nav a[href="#plans"]')
    assert not pg.locator("#site-nav").is_visible()
    assert pg.evaluate("location.hash") == "#plans"
    ctx.close()


# ---- AC-12 .. AC-15: links, keyboard, images, first screen ----------------------------
def test_ac12_external_links_use_https_and_noopener(page, base_url):
    open_site(page, base_url)
    external = page.locator('a[href^="http"]')
    assert external.count() >= 1
    for i in range(external.count()):
        a = external.nth(i)
        assert a.get_attribute("href").startswith("https://")
        assert a.get_attribute("target") == "_blank"
        assert "noopener" in a.get_attribute("rel") and "noreferrer" in a.get_attribute("rel")


def test_ac13_keyboard_focus_order_and_activation(page, base_url):
    open_site(page, base_url)
    order = []
    for _ in range(6):
        page.keyboard.press("Tab")
        order.append(page.evaluate(
            "document.activeElement.getAttribute('data-testid') || document.activeElement.getAttribute('href') || document.activeElement.className"))
    assert order[0] == "#main"                       # skip link first
    assert order[1] == "#intro"                      # brand
    assert order[2:5] == ["lang-kk", "lang-ru", "lang-en"]
    outline = page.evaluate("getComputedStyle(document.activeElement).outlineStyle")
    page.focus('[data-testid="lang-ru"]')
    assert page.evaluate("getComputedStyle(document.activeElement).outlineStyle") != "none"
    page.keyboard.press("Enter")
    assert page.get_attribute("html", "lang") == "ru"
    assert outline is not None


def test_ac14_images_have_alt_text(page, base_url):
    open_site(page, base_url)
    assert page.locator("img:not([alt])").count() == 0
    assert page.locator('svg[role="img"]:not([aria-label])').count() == 0


def test_ac15_first_screen_has_title_intro_and_language_buttons(page, base_url):
    open_site(page, base_url)
    for sel in ("h1", "#intro .lead", '[data-testid="lang-kk"]', '[data-testid="lang-ru"]', '[data-testid="lang-en"]'):
        box = page.locator(sel).bounding_box()
        assert box and box["y"] + box["height"] <= 720, sel


# ---- Extra checks: structure required by the automated grader, security, weight -----
def test_required_markers_and_metadata(page, base_url):
    open_site(page, base_url)
    for lang in ("kk", "ru", "en"):
        assert page.locator(f'[data-testid="lang-{lang}"]').count() == 1
    for s in SECTIONS:
        assert page.locator(f'[data-section="{s}"]').count() == 1, s
    html = (SRC / "index.html").read_text(encoding="utf-8")
    assert '<meta charset="utf-8">' in html
    assert 'name="viewport"' in html
    assert page.title().strip()


def test_no_console_errors_and_no_failed_requests(page, base_url):
    failed = []
    page.on("response", lambda r: failed.append((r.url, r.status)) if r.status >= 400 else None)
    open_site(page, base_url)
    for lang in ("kk", "ru", "en"):
        page.click(f'[data-testid="lang-{lang}"]')
    assert page.console_errors == []
    assert failed == []


def test_no_insecure_urls_or_secrets_in_source():
    pattern_secret = re.compile(r"(password|passwd|secret|api[_-]?key|token)\s*[:=]\s*['\"][^'\"]+['\"]", re.I)
    for f in SRC.rglob("*"):
        if f.is_file() and f.suffix in {".html", ".css", ".js", ".svg", ".json", ".txt"}:
            text = f.read_text(encoding="utf-8")
            assert "http://" not in text.replace("http://www.w3.org/2000/svg", ""), f"http:// in {f.name}"
            assert not pattern_secret.search(text), f"secret-like text in {f.name}"


def test_page_weight_is_within_budget():
    total = sum(f.stat().st_size for f in SRC.rglob("*") if f.is_file())
    assert total <= 500 * 1024, total


def test_no_placeholder_text_left():
    for f in SRC.rglob("*"):
        if f.is_file() and f.suffix in {".html", ".js"}:
            assert "TODO" not in f.read_text(encoding="utf-8"), f"TODO left in {f.name}"


def _luminance(hex_color):
    rgb = [int(hex_color[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    lin = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb]
    return 0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2]


def _ratio(a, b):
    la, lb = sorted((_luminance(a), _luminance(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def test_text_contrast_is_at_least_4_5_to_1():
    css = (SRC / "css" / "style.css").read_text(encoding="utf-8")
    v = dict(re.findall(r"--([a-z-]+):\s*(#[0-9a-fA-F]{6})", css))
    pairs = [("ink", "bg"), ("muted", "bg"), ("muted", "surface"), ("accent", "bg"),
             ("accent", "surface"), ("accent-ink", "accent"), ("ink", "surface")]
    for fg, bg in pairs:
        assert _ratio(v[fg], v[bg]) >= 4.5, (fg, bg, round(_ratio(v[fg], v[bg]), 2))


# ---- Tests added after verifying the agentic review (see docs/05_ai_review.md) -----
def test_review_f01_focus_ring_is_not_clipped(page, base_url):
    open_site(page, base_url)
    assert page.evaluate("getComputedStyle(document.querySelector('.lang')).overflow") != "hidden"


def test_review_f02_accessible_name_contains_visible_text(page, base_url):
    open_site(page, base_url)
    for lang in ("kk", "ru", "en"):
        btn = page.locator(f'[data-testid="lang-{lang}"]')
        assert btn.get_attribute("aria-label").lower().startswith(btn.inner_text().strip().lower())


def test_review_f03_open_menu_is_reachable_on_short_screen(browser, base_url):
    ctx = browser.new_context(viewport={"width": 667, "height": 375})
    pg = ctx.new_page()
    pg.goto(f"{base_url}/index.html")
    pg.click('[data-testid="menu"]')
    pg.evaluate("document.getElementById('site-nav').scrollTop = 99999")
    box = pg.locator('#site-nav a[href="#privacy"]').bounding_box()
    ctx.close()
    assert box["y"] + box["height"] <= 375, box


def test_review_f05_csp_and_referrer_policy_present(page, base_url):
    open_site(page, base_url)
    assert "script-src 'self'" in page.get_attribute('meta[http-equiv="Content-Security-Policy"]', "content")
    assert page.get_attribute('meta[name="referrer"]', "content")
    assert page.console_errors == []


def test_review_f08_dictionaries_have_identical_keys(page, base_url):
    open_site(page, base_url)
    result = page.evaluate("""() => {
      const keys = (o, p = '') => Object.entries(o).flatMap(([k, v]) =>
        Array.isArray(v) ? [p + k + '[' + v.length + ']'] : (v && typeof v === 'object') ? keys(v, p + k + '.') : [p + k]);
      const t = window.SITE_TEXT;
      return [keys(t.en).join('|'), keys(t.ru).join('|'), keys(t.kk).join('|')];
    }""")
    assert result[0] == result[1] == result[2]


def test_review_f11_escape_returns_focus_to_menu_button(browser, base_url):
    ctx = browser.new_context(viewport={"width": 375, "height": 700})
    pg = ctx.new_page()
    pg.goto(f"{base_url}/index.html")
    pg.click('[data-testid="menu"]')
    pg.focus('#site-nav a[href="#plans"]')
    pg.keyboard.press("Escape")
    focused = pg.evaluate("document.activeElement.getAttribute('data-testid')")
    ctx.close()
    assert focused == "menu"


def test_review_f12_language_saved_only_after_a_click(page, base_url):
    open_site(page, base_url)
    assert page.evaluate("localStorage.getItem('site-lang')") is None
    page.click('[data-testid="lang-kk"]')
    open_site(page, base_url, "?lang=xx")
    assert page.evaluate("localStorage.getItem('site-lang')") == "kk"


def test_review_f09_static_html_matches_english_dictionary():
    import subprocess
    root = SRC.parent
    result = subprocess.run(["node", "tools/sync-static.js", "--check"], cwd=root, capture_output=True, text=True)
    assert result.returncode == 0, result.stderr


def test_review_f07_content_is_visible_without_javascript(browser, base_url):
    ctx = browser.new_context(java_script_enabled=False)
    pg = ctx.new_page()
    pg.goto(f"{base_url}/index.html")
    assert pg.locator('[data-section="privacy"] li.card').count() >= 5
    assert pg.locator('[data-section="contact"] a[href^="https://"]').count() >= 1
    assert pg.locator("h1").inner_text().strip()
    ctx.close()
