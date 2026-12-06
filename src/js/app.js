/* Language switching, list rendering and mobile menu. No external dependencies. */
(function () {
  'use strict';

  var SUPPORTED = ['kk', 'ru', 'en'];
  var DEFAULT_LANG = 'en';
  var STORAGE_KEY = 'site-lang';
  var texts = window.SITE_TEXT || {};
  var root = document.documentElement;
  root.classList.remove('no-js');
  root.classList.add('js');

  function isSupported(lang) { return SUPPORTED.indexOf(lang) !== -1; }

  function readParam() {
    try {
      var value = new URLSearchParams(window.location.search).get('lang');
      return value === null ? null : value.toLowerCase();
    } catch (e) { return null; }
  }
  function readStored() {
    try { return window.localStorage.getItem(STORAGE_KEY); } catch (e) { return null; }
  }
  function store(lang) {
    try { window.localStorage.setItem(STORAGE_KEY, lang); } catch (e) { /* storage may be blocked */ }
  }

  function lookup(dict, path) {
    var node = dict;
    var parts = path.split('.');
    for (var i = 0; i < parts.length; i++) {
      if (node === undefined || node === null) { return undefined; }
      node = node[parts[i]];
    }
    return node;
  }

  function value(lang, path) {
    var v = lookup(texts[lang], path);
    if (v === undefined && lang !== DEFAULT_LANG) { v = lookup(texts[DEFAULT_LANG], path); }
    return v;
  }

  function isSafeUrl(url) { return /^(https:\/\/|mailto:)/i.test(url); }

  function applyStrings(lang) {
    var nodes = document.querySelectorAll('[data-i18n]');
    for (var i = 0; i < nodes.length; i++) {
      var text = value(lang, nodes[i].getAttribute('data-i18n'));
      if (typeof text === 'string') { nodes[i].textContent = text; }
    }
    var attrNodes = document.querySelectorAll('[data-i18n-attr]');
    for (var j = 0; j < attrNodes.length; j++) {
      var pairs = attrNodes[j].getAttribute('data-i18n-attr').split(';');
      for (var k = 0; k < pairs.length; k++) {
        var cut = pairs[k].indexOf(':');
        if (cut < 1) { continue; }
        var attr = pairs[k].slice(0, cut).trim();
        var key = pairs[k].slice(cut + 1).trim();
        var attrText = value(lang, key);
        if (typeof attrText === 'string') { attrNodes[j].setAttribute(attr, attrText); }
      }
    }
  }

  function addParagraph(parent, className, text) {
    var p = document.createElement('p');
    if (className) { p.className = className; }
    p.textContent = text;
    parent.appendChild(p);
  }

  function renderList(container, items, lang) {
    container.textContent = '';
    (items || []).forEach(function (item) {
      var li = document.createElement('li');
      li.className = 'card';
      if (item.title) {
        var h = document.createElement('h3');
        h.textContent = item.title;
        li.appendChild(h);
      }
      if (item.meta) { addParagraph(li, 'meta', item.meta); }
      if (item.text) { addParagraph(li, '', item.text); }
      if (item.url && isSafeUrl(item.url)) {
        var p = document.createElement('p');
        var a = document.createElement('a');
        a.href = item.url;
        a.textContent = item.urlLabel || item.url;
        if (/^https:/i.test(item.url)) {
          a.target = '_blank';
          a.rel = 'noopener noreferrer';
          var hint = document.createElement('span');
          hint.className = 'visually-hidden';
          hint.textContent = ' (' + (value(lang, 'ui.newTab') || '') + ')';
          a.appendChild(hint);
        }
        p.appendChild(a);
        li.appendChild(p);
      }
      container.appendChild(li);
    });
  }

  function renderLists(lang) {
    var lists = document.querySelectorAll('[data-list]');
    for (var i = 0; i < lists.length; i++) {
      renderList(lists[i], value(lang, lists[i].getAttribute('data-list')), lang);
    }
  }

  function updateUrl(lang) {
    try {
      var url = new URL(window.location.href);
      url.searchParams.set('lang', lang);
      window.history.replaceState(null, '', url.pathname + url.search + url.hash);
    } catch (e) { /* ignored, for example on file:// */ }
  }

  var langButtons = document.querySelectorAll('[data-lang]');

  function setLanguage(lang, remember) {
    if (!isSupported(lang)) { lang = DEFAULT_LANG; }
    root.setAttribute('lang', lang);
    document.title = value(lang, 'meta.title') || document.title;
    var meta = document.querySelector('meta[name="description"]');
    if (meta) { meta.setAttribute('content', value(lang, 'meta.description') || ''); }
    applyStrings(lang);
    renderLists(lang);
    for (var i = 0; i < langButtons.length; i++) {
      langButtons[i].setAttribute('aria-pressed', langButtons[i].getAttribute('data-lang') === lang ? 'true' : 'false');
    }
    if (remember) { store(lang); }
    updateUrl(lang);
  }

  for (var b = 0; b < langButtons.length; b++) {
    langButtons[b].addEventListener('click', function (event) {
      setLanguage(event.currentTarget.getAttribute('data-lang'), true);
    });
  }

  /* Mobile menu */
  var menuButton = document.querySelector('[data-testid="menu"]');
  var nav = document.getElementById('site-nav');
  function setMenu(open) {
    nav.classList.toggle('is-open', open);
    menuButton.setAttribute('aria-expanded', open ? 'true' : 'false');
  }
  menuButton.addEventListener('click', function () {
    setMenu(menuButton.getAttribute('aria-expanded') !== 'true');
  });
  nav.addEventListener('click', function (event) {
    if (event.target.closest && event.target.closest('a')) { setMenu(false); }
  });
  document.addEventListener('keydown', function (event) {
    if (event.key === 'Escape' && menuButton.getAttribute('aria-expanded') === 'true') {
      var focusWasInside = nav.contains(document.activeElement);
      setMenu(false);
      if (focusWasInside) { menuButton.focus(); }
    }
  });

  /* Initial language: explicit ?lang= wins (unsupported value falls back to the default),
     then the remembered language, then the default. */
  var param = readParam();
  var initial;
  if (param !== null) {
    initial = isSupported(param) ? param : DEFAULT_LANG;
  } else {
    var saved = readStored();
    initial = isSupported(saved) ? saved : DEFAULT_LANG;
  }
  setLanguage(initial, false);
})();
