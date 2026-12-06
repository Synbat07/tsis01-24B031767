#!/usr/bin/env node
/*
 * Regenerates the static English markup of src/index.html from src/js/lang/en.js,
 * so the dictionary stays the single source of truth and the page still shows
 * its content when JavaScript is off.
 *
 *   node tools/sync-static.js           rewrite src/index.html
 *   node tools/sync-static.js --check   exit 1 if src/index.html is out of date
 */
'use strict';
const fs = require('fs');
const path = require('path');
const vm = require('vm');

const root = path.resolve(__dirname, '..');
const htmlPath = path.join(root, 'src', 'index.html');
const sandbox = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(root, 'src', 'js', 'lang', 'en.js'), 'utf8'), sandbox);
const en = sandbox.window.SITE_TEXT.en;

const get = (obj, key) => key.split('.').reduce((o, k) => (o === undefined || o === null ? undefined : o[k]), obj);
const esc = (s) => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;').replace(/'/g, '&#39;');

function renderItems(items) {
  return items.map((item) => {
    const parts = [];
    if (item.title) parts.push(`<h3>${esc(item.title)}</h3>`);
    if (item.meta) parts.push(`<p class="meta">${esc(item.meta)}</p>`);
    if (item.text) parts.push(`<p>${esc(item.text)}</p>`);
    if (item.url && /^(https:\/\/|mailto:)/i.test(item.url)) {
      const label = esc(item.urlLabel || item.url);
      if (/^https:/i.test(item.url)) {
        parts.push(`<p><a href="${esc(item.url)}" target="_blank" rel="noopener noreferrer">${label}<span class="visually-hidden"> (${esc(get(en, 'ui.newTab'))})</span></a></p>`);
      } else {
        parts.push(`<p><a href="${esc(item.url)}">${label}</a></p>`);
      }
    }
    return `        <li class="card">${parts.join('')}</li>`;
  }).join('\n');
}

let html = fs.readFileSync(htmlPath, 'utf8');
const original = html;

// 1. Text of elements with data-i18n
html = html.replace(/(<(\w+)\b[^>]*\sdata-i18n="([^"]+)"[^>]*>)([^<]*)(<\/\2>)/g, (m, open, tag, key, body, close) => {
  const v = get(en, key);
  if (typeof v !== 'string') throw new Error(`Missing English text for ${key}`);
  return `${open}${esc(v)}${close}`;
});

// 2. Attributes listed in data-i18n-attr
html = html.replace(/<(\w+)\b[^>]*\sdata-i18n-attr="([^"]+)"[^>]*>/g, (tagText, tag, spec) => {
  let out = tagText;
  spec.split(';').forEach((pair) => {
    const cut = pair.indexOf(':');
    const attr = pair.slice(0, cut).trim();
    const v = get(en, pair.slice(cut + 1).trim());
    if (typeof v !== 'string') throw new Error(`Missing English text for ${pair}`);
    const re = new RegExp(`(\\s${attr}=")[^"]*(")`);
    out = re.test(out) ? out.replace(re, `$1${esc(v)}$2`) : out.replace(/>$/, ` ${attr}="${esc(v)}">`);
  });
  return out;
});

// 3. Lists
html = html.replace(/(<ul class="cards" data-list="([^"]+)">)([\s\S]*?)(<\/ul>)/g, (m, open, key, body, close) => {
  const items = get(en, key);
  if (!Array.isArray(items)) throw new Error(`Missing English list ${key}`);
  return `${open}\n${renderItems(items)}\n      ${close}`;
});

// 4. Title and meta description
html = html.replace(/<title>[^<]*<\/title>/, `<title>${esc(en.meta.title)}</title>`);
html = html.replace(/(<meta name="description" content=")[^"]*(">)/, `$1${esc(en.meta.description)}$2`);

if (process.argv.includes('--check')) {
  if (html !== original) { console.error('src/index.html is out of date. Run: node tools/sync-static.js'); process.exit(1); }
  console.log('src/index.html matches src/js/lang/en.js');
} else {
  fs.writeFileSync(htmlPath, html);
  console.log(html === original ? 'No changes' : 'src/index.html updated');
}
