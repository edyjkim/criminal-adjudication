"""Screen version of the print hierarchy for the v2 page (unit, section, sub-section, block, item, details).
The rules are scoped to html.v2h, which the script sets; print.html strips scripts, so print keeps its own styles."""

CSS = r"""
/* ---- v2 reading hierarchy (same levels as the PDFs; on when the page script runs) ----
   L1 unit, L2 section (badge, rule, key idea callout), L2b/L2c sub-sections, L3 block labels,
   L4 items (cards, reading index, class notes, drawer brief fields), L5 grey mono details. */
/* L1 unit */
html.v2h main > section.unit { border-top: 3px solid var(--fg); padding-top: var(--s-lg); }
html.v2h main > section.unit > h2 { font-size: var(--s-xxl); font-weight: 600; line-height: 1.1; }
html.v2h .unit-sum ul.bul { font-size: var(--s-lg); line-height: 1.45; }
html.v2h .hv-inunit { margin: var(--s-md) 0 var(--s-sm); padding: var(--s-md) var(--s-lg); background: var(--panel); border-radius: 2px; max-width: 46rem; }
html.v2h .hv-inunit p { margin: 0 0 0.5rem; font-family: var(--mono); font-size: var(--s-xs); letter-spacing: 0.08em; text-transform: uppercase; color: var(--muted); }
html.v2h .hv-inunit li { font-family: var(--sans); text-transform: none; letter-spacing: 0; font-size: var(--s-sm); }
html.v2h .hv-inunit ol { list-style: none; margin: 0; padding: 0; display: grid; gap: 0.15rem; }
html.v2h .hv-inunit a { color: var(--fg); text-decoration: none; font-size: var(--s-sm); }
html.v2h .hv-inunit a:hover { color: var(--accent); }
html.v2h .hv-inunit b { font-family: var(--mono); font-weight: 500; color: var(--accent); display: inline-block; min-width: 2.6em; }
html.v2h .hv-inunit li.hv-sub { padding-left: 2.6em; }
html.v2h .hv-inunit li.hv-sub a { font-size: var(--s-xs); color: var(--muted); }
html.v2h .hv-inunit li.hv-sub b { font-size: var(--s-xs); }
/* L2 section */
html.v2h li.osec { border-top: 1px solid var(--fg); padding-top: var(--s-lg); margin-top: var(--s-xl); }
html.v2h ol.otree > li.osec:first-child { margin-top: var(--s-lg); }
html.v2h h3.osec-h { font-size: var(--s-xl); font-weight: 600; line-height: 1.2; display: flex; align-items: center; gap: 0.75rem; }
html.v2h h3.osec-h .osec-code { display: inline-flex; align-items: center; justify-content: center; min-width: 1.6em; height: 1.6em; padding: 0 0.3em;
  background: var(--fg); color: var(--bg); font-family: var(--mono); font-size: var(--s-md); font-weight: 500; border-radius: 2px; }
html.v2h .hv-sr { position: absolute; width: 1px; height: 1px; overflow: hidden; clip: rect(0 0 0 0); white-space: pre; }
html.v2h p.osec-key { font-size: var(--s-lg); font-weight: 500; line-height: 1.4; background: var(--panel); padding: var(--s-md) var(--s-lg); border-radius: 2px; max-width: 46rem; }
html.v2h p.osec-key::before { content: "Key idea"; display: block; margin-bottom: 0.3rem; font-family: var(--mono); font-size: var(--s-xs); font-weight: 400;
  letter-spacing: 0.08em; text-transform: uppercase; color: var(--accent); }
/* L2b sub-section, L2c third level */
html.v2h ol.osub { border-left: 0 !important; padding-left: 0 !important; }
html.v2h ol.osub > li.osec { border-top: 1px solid var(--rule); margin-top: var(--s-lg); padding-top: var(--s-md); }
html.v2h h4.osec-h { font-size: var(--s-lg); font-weight: 600; display: flex; gap: 0.6rem; align-items: baseline; }
html.v2h h4.osec-h .osec-code { font-family: var(--mono); font-size: var(--s-md); font-weight: 500; color: var(--accent); }
html.v2h ol.osub p.osec-key { font-size: var(--s-md); }
html.v2h ol.osub ol.osub > li.osec { border-top: 0; margin-top: var(--s-lg); padding-top: 0; }
html.v2h ol.osub ol.osub > li.osec > .osec-h { font-size: var(--s-md); }
html.v2h ol.osub ol.osub > li.osec > .osec-h .osec-code { color: var(--muted); font-size: var(--s-sm); }
/* L3 block labels */
html.v2h p.hv-label { display: flex; align-items: center; gap: 0.75rem; margin: var(--s-lg) 0 var(--s-sm); font-family: var(--mono); font-size: var(--s-xs);
  letter-spacing: 0.08em; text-transform: uppercase; color: var(--accent); }
html.v2h p.hv-label::after { content: ""; flex: 1; border-top: 1px solid var(--rule); }
/* L4 reading index: kind in a hanging column */
html.v2h ol.oreads > li.mitem { position: relative; padding-left: 8.5rem; }
html.v2h ol.oreads > li.mitem .mitem-head .okind { position: absolute; left: 0; width: 8rem; color: var(--muted); }
html.v2h ol.oreads > li.mitem .mitem-title { font-weight: 500; }
/* L4 case cards: plain items, as in print (no box, timeline line or square marker) */
html.v2h ol.chain > li { padding-left: 0 !important; margin-bottom: var(--s-lg); }
html.v2h ol.chain > li::before, html.v2h ol.chain > li::after { display: none !important; }
html.v2h .ccard { border: 0 !important; background: none !important; padding: 0 !important; }
html.v2h .ccard-name { font-weight: 600; font-size: var(--s-md); }
html.v2h ol.oreads { border-top: 0 !important; }
/* L4 class notes */
html.v2h .oextra { border-top: 3px solid var(--fg); padding-top: var(--s-lg); margin-top: var(--s-xl); }
html.v2h .oextra-h { font-size: var(--s-xl); font-weight: 600; }
html.v2h .oextra ol.oreads > li.mitem { padding-left: 0; }
html.v2h .oextra li.mitem .mitem-head { display: block; }
html.v2h .oextra li.mitem .okind { display: none; }
html.v2h .oextra li.mitem .hv-eyebrow { display: block; font-family: var(--mono); font-size: var(--s-xs); letter-spacing: 0.08em; text-transform: uppercase; color: var(--accent); }
html.v2h .oextra li.mitem .mitem-title { display: block; font-size: var(--s-lg); font-weight: 600; margin: 0.1rem 0 0.25rem; }
html.v2h .oextra li.mitem .mitem-meta { display: none; }
html.v2h .oextra li.mitem > .isum { color: var(--muted); }
/* L4 drawer brief: field labels in a left column */
html.v2h .drawer-body .brief-list > div { display: grid !important; grid-template-columns: 8rem 1fr; column-gap: var(--s-md); }
html.v2h .drawer-body .brief-list > div + div { border-top: 0 !important; padding-top: 0 !important; }
html.v2h .drawer-body .brief-list dt { font-family: var(--mono) !important; font-size: var(--s-xs) !important; font-weight: 400 !important; letter-spacing: 0.08em !important;
  text-transform: uppercase !important; color: var(--muted) !important; padding-top: 0.2rem; }
html.v2h .drawer-body .brief-list dd { margin: 0; }
html.v2h .drawer-body .brief-list > div > p.osrc { grid-column: 2; }
html.v2h #drawer-kind { color: var(--accent); }
/* L5 details */
html.v2h p.osrc, html.v2h .mitem-src, html.v2h .mitem-meta { font-family: var(--mono); font-size: var(--s-xs); color: var(--muted); }
"""

JS = r"""
<script>
/* v2 reading hierarchy (same levels as the PDFs): add what it needs (badge letters, full sub-section codes, block labels, "In this unit", class-note eyebrows). */
(function () {
  document.documentElement.classList.add('v2h');
  var $$ = function (sel, root) { return Array.prototype.slice.call((root || document).querySelectorAll(sel)); };
  // The badge shows the letter alone; a hidden ". " keeps headings reading "A. Title" for screen readers.
  $$('h3.osec-h > .osec-code').forEach(function (c) { c.textContent = c.textContent.replace(/[.\s]+$/, '');
    var v = document.createElement('span'); v.className = 'hv-sr'; v.textContent = '. '; c.appendChild(v); });
  $$('h4.osec-h > .osec-code').forEach(function (c) { var o = c.closest('li.osec'); var m = o && o.id.match(/-o-(.+)$/); if (m) c.textContent = m[1].split('-').join('.');
    var v = document.createElement('span'); v.className = 'hv-sr'; v.textContent = ' '; c.appendChild(v); });
  function label(t) { var p = document.createElement('p'); p.className = 'hv-label'; p.textContent = t; return p; }
  $$('main > section.unit ol.oreads').forEach(function (ol) { if (!ol.closest('.oextra')) ol.parentNode.insertBefore(label('Readings'), ol); });
  $$('ol.chain').forEach(function (ol) { ol.parentNode.insertBefore(label('Cases'), ol); });
  $$('.oextra li.mitem').forEach(function (li) {
    var t = li.querySelector('.mitem-title'), m = li.querySelector('.mitem-meta'), k = li.querySelector('.okind'); if (!t) return;
    var mm = t.textContent.match(/^(Class(?:es)? [\d–-]+):\s*(.*)$/), e = document.createElement('span'); e.className = 'hv-eyebrow';
    if (mm) { e.textContent = mm[1] + (m ? '  ·  ' + m.textContent : ''); t.textContent = mm[2]; }
    else e.textContent = (k ? k.textContent : '') + (m && m.textContent ? '  ·  ' + m.textContent : '');
    t.parentNode.insertBefore(e, t);
  });
  $$('.mitem-src').forEach(function (e) {
    var rest = e.textContent.trim().replace(/^Class notes \d{6}(?:,\s*\d{6})*\s*(?:·\s*)?/, '');
    if (rest !== e.textContent.trim()) e.textContent = rest;
  });
  $$('main > section.unit').forEach(function (u) {
    var items = $$('li.osec', u); if (items.length < 2) return;
    var box = document.createElement('nav'); box.className = 'hv-inunit'; box.setAttribute('aria-label', 'In this unit');
    box.innerHTML = '<p>In this unit</p><ol></ol>';
    items.forEach(function (o) {
      var h = o.querySelector(':scope > .osec-h'); if (!h) return;
      var c = h.querySelector('.osec-code'), li = document.createElement('li'), a = document.createElement('a');
      var code = c ? c.textContent.replace(/[.\s]+$/, '') : '';
      a.href = '#' + o.id; a.innerHTML = '<b></b><span class="hv-sr"> </span>'; a.firstChild.textContent = code;
      a.appendChild(document.createTextNode(h.textContent.replace(c ? c.textContent : '', '').trim()));
      if (o.parentElement.classList.contains('osub')) li.className = 'hv-sub';
      li.appendChild(a); box.querySelector('ol').appendChild(li);
    });
    var sum = u.querySelector(':scope > .unit-sum'); if (sum) sum.parentNode.insertBefore(box, sum.nextSibling);
  });
})();
</script>
"""
