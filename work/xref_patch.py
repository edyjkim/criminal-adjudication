import sys
p = sys.argv[1]; h = open(p, encoding="utf8").read()
start = h.index("(function () {\n  var dlg = document.getElementById('drawer');")
end = h.index("})();", start) + len("})();")
new_js = r"""(function () {
  var dlg = document.getElementById('drawer');
  function $(id) { return document.getElementById(id); }
  function norm(s) { return s.replace(/\s+/g, ' ').trim().toLowerCase(); }
  var items = {}, global = {}, local = {};
  document.querySelectorAll('.mitem[data-key]').forEach(function (li) {
    var k = li.dataset.key, u = li.dataset.unit || '';
    items[k] = li;
    local[u] = local[u] || {};
    (li.dataset.aliases || '').split('|').filter(Boolean).forEach(function (a) { global[norm(a)] = k; });
    (li.dataset.local || '').split('|').filter(Boolean).forEach(function (a) { local[u][norm(a)] = k; });
  });
  function lookup(text, unit) { var t = norm(text); return (unit && local[unit] && local[unit][t]) || global[t]; }
  function unitOf(el) {
    if (el.closest('dialog')) return dlg.dataset.unit;
    var s = el.closest('section.unit'); return s ? s.id : null;
  }
  function xref(key, html) {
    var b = document.createElement('button');
    b.type = 'button'; b.className = 'xref'; b.dataset.key = key; b.innerHTML = html;
    b.title = 'Open details';
    return b;
  }
  var SKIP = '.xref, button, a, summary, script, style, template, .mitem-title, #drawer-title, h2, h3';
  function linkify(root, self) {
    root.querySelectorAll('i, em, .ccard-name').forEach(function (el) {
      if (el.closest(SKIP)) return;
      var k = lookup(el.textContent, unitOf(el));
      if (!k || k === self) return;
      if (el.matches('.ccard-name')) el.replaceChildren(xref(k, el.innerHTML));
      else el.replaceWith(xref(k, el.outerHTML));
    });
    root.querySelectorAll('.theme .cases').forEach(function (el) {
      if (el.querySelector('.xref')) return;
      var parts = el.textContent.split(' · ');
      el.replaceChildren();
      parts.forEach(function (part, i) {
        if (i) el.append(' · ');
        var k = lookup(part, null);
        el.append(k && k !== self ? xref(k, part) : part);
      });
    });
    var rk = global[norm('Rule 11')];
    if (!rk || rk === self) return;
    var w = document.createTreeWalker(root, NodeFilter.SHOW_TEXT, { acceptNode: function (n) {
      return /Rule 11\b/.test(n.nodeValue) && !n.parentElement.closest(SKIP) ? NodeFilter.FILTER_ACCEPT : NodeFilter.FILTER_REJECT;
    } });
    var nodes = []; while (w.nextNode()) nodes.push(w.currentNode);
    nodes.forEach(function (n) {
      var f = document.createDocumentFragment();
      n.nodeValue.split(/(Rule 11(?:\([a-zA-Z0-9]+\))*)/).forEach(function (s, i) { if (s) f.append(i % 2 ? xref(rk, s) : s); });
      n.replaceWith(f);
    });
  }
  var stack = [];
  function open(key, keep) {
    var li = items[key];
    if (!li) return;
    if (!keep) stack = [];
    stack.push(key);
    dlg.dataset.unit = li.dataset.unit || '';
    $('drawer-kind').textContent = li.dataset.kind || '';
    $('drawer-title').innerHTML = li.querySelector('.mitem-title').innerHTML;
    $('drawer-meta').innerHTML = li.querySelector('.mitem-meta').innerHTML;
    $('drawer-src').innerHTML = li.querySelector('.mitem-src').innerHTML;
    $('drawer-goto').setAttribute('href', li.querySelector('a.goto').getAttribute('href'));
    var body = $('drawer-body');
    body.replaceChildren(li.querySelector('template.mdetail').content.cloneNode(true));
    linkify(body, key);
    $('drawer-back').hidden = stack.length < 2;
    if (!dlg.open) { dlg.showModal(); $('drawer-title').closest('.drawer-head').querySelector('.drawer-close').focus(); }
    body.scrollTop = 0;
  }
  document.addEventListener('click', function (e) {
    var b = e.target.closest('.open-detail');
    if (b) { open(b.closest('.mitem').dataset.key, false); return; }
    var x = e.target.closest('.xref');
    if (x) { e.preventDefault(); open(x.dataset.key, dlg.open); }
  });
  $('drawer-back').addEventListener('click', function () {
    stack.pop(); var k = stack.pop(); if (k) open(k, true);
  });
  dlg.querySelector('.drawer-close').addEventListener('click', function () { dlg.close(); });
  dlg.addEventListener('click', function (e) { if (e.target === dlg) dlg.close(); });
  linkify(document.querySelector('main'), null);
})();"""
h = h[:start] + new_js + h[end:]
old_head = '<div><p class="eyebrow" id="drawer-kind"></p>'
assert h.count(old_head) == 1
h = h.replace(old_head, '<div><button type="button" class="drawer-back" id="drawer-back" hidden>&larr; Back</button><p class="eyebrow" id="drawer-kind"></p>')
css = """.xref { appearance: none; background: none; border: 0; padding: 0; margin: 0; font: inherit; color: inherit; letter-spacing: inherit; text-transform: inherit; text-align: inherit; cursor: pointer; text-decoration: underline dotted; text-decoration-color: var(--muted); text-underline-offset: 3px; }
.xref:hover { color: var(--accent); text-decoration-style: solid; text-decoration-color: var(--accent); }
.xref:focus-visible { outline: 2px solid var(--fg); outline-offset: 1px; border-radius: var(--radius); }
.ccard-name .xref { font-weight: inherit; }
.drawer-back { appearance: none; background: none; border: 0; padding: 0; margin: 0 0 0.4rem; font-family: var(--mono); font-size: var(--s-xs); letter-spacing: 0.06em; text-transform: uppercase; color: var(--muted); cursor: pointer; }
.drawer-back:hover { color: var(--fg); }
.drawer-back[hidden] { display: none; }
.drawer-back:focus-visible { outline: 2px solid var(--fg); outline-offset: 2px; }
"""
if ".xref {" not in h:
    h = h.replace("/* Drawer: right-side detail panel", css + "/* Drawer: right-side detail panel", 1)
open(p, "w", encoding="utf8").write(h)
print("patched")
