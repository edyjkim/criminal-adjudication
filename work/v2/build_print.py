"""Build the printer-friendly v2 page (v2/print.html) from the built v2 page.

    python3 -I work/v2/build_print.py v2/course-concepts.html v2/print.html

build_skeleton.py calls make() after every v2 build, so the two pages stay in step. The print page is one long page
that shows everything: the course overview and key themes, then every unit with each section's key idea, overview,
synthesis (with the case cards) and readings, and under each reading its full brief or summary. The v2 scripts, the
sidebar, tabs, pagers and the details drawer are dropped; a small script unfolds the drawer content in place.
"""
import os
import re
import sys

PDF_NAME = "criminal-adjudication-v2.pdf"

CSS = r"""
/* ---- Printer-friendly page ---- */
html.print-page .layout { display: block; }
html.print-page main { max-width: 46rem; }
html.print-page header.mast { margin-bottom: var(--s-xl); }
.ptools { display: flex; flex-wrap: wrap; align-items: center; gap: var(--s-sm); margin-top: var(--s-sm); }
.ptools button, .ptools a { font-family: var(--mono); font-size: var(--s-xs); letter-spacing: 0.08em; text-transform: uppercase;
  padding: 0.45rem 0.8rem; border: 1px solid var(--fg); border-radius: var(--radius); background: var(--fg); color: var(--bg);
  text-decoration: none; cursor: pointer; }
.ptools a { background: transparent; color: var(--fg); }
.ptools button:hover { opacity: 0.85; }
.ptools a:hover { background: var(--rule); }
.ptools .ptools-note { font-size: var(--s-xs); color: var(--muted); }
nav.ptoc { margin: 0 0 var(--s-xxl); }
nav.ptoc h2 { font-size: 20px; font-weight: 600; margin: 0 0 var(--s-md); }
nav.ptoc ol { list-style: none; margin: 0; padding: 0; display: grid; gap: var(--s-sm); }
nav.ptoc ol ol { gap: 0.1rem; margin: 0.2rem 0 0 1.4rem; font-size: var(--s-sm); }
nav.ptoc a { color: var(--fg); text-decoration: none; }
nav.ptoc a:hover { text-decoration: underline; }
nav.ptoc .pt-num { font-family: var(--mono); font-size: var(--s-xs); letter-spacing: 0.08em; text-transform: uppercase; color: var(--accent); margin-right: 0.5rem; }
nav.ptoc ol ol .pt-num { color: var(--muted); }
html.print-page main > section { margin-top: var(--s-xxl); padding-top: var(--s-xl); border-top: 1px solid var(--fg); }
html.print-page main > section:first-child { margin-top: 0; }
.plabel { font-family: var(--mono); font-size: var(--s-xs); letter-spacing: 0.08em; text-transform: uppercase; color: var(--muted);
  margin: var(--s-lg) 0 var(--s-sm); padding-top: var(--s-sm); border-top: 1px solid var(--rule); }
.pbrief { margin: var(--s-sm) 0 0; padding: var(--s-sm) 0 0 var(--s-md); border-left: 2px solid var(--rule); }
.pbrief section.dbrief { display: block; }
.pbrief .dbrief h4 { display: none; }
.pt-sep { font-size: 0; }
ul.pkeep-head + ul.bul { margin-top: 0 !important; }
ul.pkeep-head { margin-bottom: 0; }
.vh { font-size: 1px; line-height: 0; letter-spacing: -0.5px; color: transparent; }  /* in the bookmark text, invisible on the page */
p.h2-num { margin: 0 0 0.35rem; font-family: var(--mono); font-size: var(--s-xs); font-weight: 500; letter-spacing: 0.08em; text-transform: uppercase; color: var(--muted); }
section.unit > p.h2-num { font-size: var(--s-sm); color: var(--accent); }
html.print-page main > section > p.h2-num + h2 { margin-top: 0; }
.pbrief p.osrc { font-size: var(--s-xs); line-height: 1.5; color: var(--muted); }
.pbrief dl.brief-list > div > p.osrc { margin-top: var(--s-sm); }
.pbrief dl.brief-list { margin: 0; }
html.print-page a.goto { font-family: inherit; font-size: inherit; letter-spacing: 0; text-transform: none; color: inherit; text-decoration: none; }
html.print-page a.goto::after { content: none; }

@media print {
  @page { size: letter; margin: 0.7in 0.75in 0.75in;
    @bottom-center { content: counter(page); font-family: "IBM Plex Mono", monospace; font-size: 8pt; color: #555; } }
  html, body { background: #fff !important; color: #000; }
  html.print-page { font-size: 9.5pt; }  /* the type scale is in rem, so this sets every size */
  html.print-page body { font-size: 1rem; line-height: 1.45; }
  html.print-page nav.ptoc h2, html.print-page main h2 { font-size: 1.6rem; }
  html.print-page h3 { font-size: 1.15rem; }
  html.print-page main, html.print-page main * { max-width: none !important; }
  .vswitch, .ptools, footer { display: none !important; }
  *, *::before, *::after { animation: none !important; transition: none !important; }
  html.print-page main > section { border-top: none; margin-top: 0; padding-top: 0; break-before: page; }
  html.print-page main > section:first-child { break-before: auto; }
  nav.ptoc { break-after: page; }
  h1, h2, h3, h4, .osec-key, .plabel, dt, .mitem-head, .ccard-head { break-after: avoid; }
  .pkeep, .ccard, .mitem-head, .isum, dl.brief-list > div, ul.bul > li, .unit-sum, nav.ptoc li { break-inside: avoid; }
  /* Grids ignore "keep together" hints in print; use plain blocks with margins instead of grid gaps. */
  html.print-page :is(main, main > section, .unit-body, li.osec, .osec-body, .panel, ol.chain, ol.oreads, ol.otree, .pgroup) { display: block; }
  html.print-page :is(.unit-body, li.osec, .osec-body, .panel, .pgroup) > * + * { margin-top: 0.8rem; }
  html.print-page :is(ol.chain, ol.oreads, ol.otree) > li + li { margin-top: 0.8rem; }
  html.print-page main > section > * + * { margin-top: 1rem; }
  html.print-page main > section > h2, html.print-page .osec-h { display: block; }
  html.print-page main > section > h2 .num { display: block; margin-bottom: 0.3rem; }
  html.print-page .osec-code { margin-right: 0.4rem; }
  p.osrc { break-before: avoid; }
  a { color: inherit; text-decoration: none; }
  .role, .ctier { -webkit-print-color-adjust: exact; print-color-adjust: exact; }
}
"""

JS = r"""
<script>
/* Unfold the v2 page for reading and printing: every section in reading order, every brief in place. */
(function () {
  var $$ = function (sel, root) { return Array.prototype.slice.call((root || document).querySelectorAll(sel)); };
  function label(text) { var p = document.createElement('p'); p.className = 'plabel'; p.textContent = text; return p; }
  function norm(t) { return (t || '').replace(/\s+/g, ' ').trim(); }
  // Keep a label on the same printed page as what follows it.
  function keep(nodes) { var d = document.createElement('div'); d.className = 'pkeep';
    nodes[0].parentNode.insertBefore(d, nodes[0]); nodes.forEach(function (n) { if (n) d.appendChild(n); }); return d; }

  // Each section: key idea, overview and sources; then the synthesis and its cards; then the readings.
  $$('.osec-body').forEach(function (body) {
    var po = body.querySelector(':scope > .spanel[id$="-po"]'), ps = body.querySelector(':scope > .spanel[id$="-ps"]');
    var tabs = body.querySelector(':scope > .tabs'); if (tabs) tabs.remove();
    if (!po) return;
    var reads = po.querySelector(':scope > ol.oreads');
    if (ps) { ps.hidden = false; var sl = label('Synthesis: how the cases connect'); po.appendChild(sl);
      while (ps.firstChild) po.appendChild(ps.firstChild); ps.remove();
      var first = sl.nextElementSibling;
      // Keep the label with the start of the synthesis: the whole list if short, else its first two points.
      if (first && first.matches('ul.bul') && first.children.length > 4) { var k = document.createElement('ul'); k.className = first.className + ' pkeep-head';
        k.appendChild(first.children[0]); k.appendChild(first.children[0]); first.parentNode.insertBefore(k, first); keep([sl, k]); }
      else if (first) keep([sl, first]); }
    if (reads) { var rl = label('Readings'); po.appendChild(rl); po.appendChild(reads);
      var li0 = reads.querySelector('li.mitem');
      if (li0) { var head = li0.querySelector('.mitem-head'), sum = li0.querySelector('.isum');
        var k = keep([head, sum]); k.insertBefore(rl, k.firstChild); } }
  });
  // Each reading: the drawer content (brief, summary or note) under the reading, unless it only repeats the summary.
  $$('li.mitem').forEach(function (li) {
    var tpl = li.querySelector('template.mdetail'), sum = li.querySelector('.isum');
    var foot = li.querySelector('.mitem-foot'); if (foot) { var a = foot.querySelector('.mitem-actions'); if (a) a.remove(); }
    if (!tpl) return;
    var box = document.createElement('div'); box.className = 'pbrief'; box.appendChild(tpl.content.cloneNode(true)); tpl.remove();
    var text = norm(box.textContent), h = box.querySelector('h4'); if (h) text = norm(text.replace(norm(h.textContent), ''));
    if (sum && box.querySelector('dl') === null && norm(sum.textContent) && text.indexOf(norm(sum.textContent)) === 0
        && text.length <= norm(sum.textContent).length + 120) return;  // the drawer repeats the summary
    if (!norm(box.textContent)) return;
    li.appendChild(box);
    // A brief's source line travels with its last field, so it never starts a page alone.
    var src = box.querySelector('dl.brief-list + p.osrc');
    if (src) src.previousElementSibling.lastElementChild.appendChild(src);
  });
  // Folded groups (cases not discussed in class) become open, labelled groups.
  $$('main details').forEach(function (d) {
    var g = document.createElement('div'); g.className = 'pgroup ' + d.className;
    var sm = d.querySelector(':scope > summary'), first = null;
    if (sm) { var l = label(norm(sm.textContent)); g.appendChild(l); sm.remove(); }
    while (d.firstChild) g.appendChild(d.firstChild);
    d.parentNode.replaceChild(g, d);
    var lab = g.querySelector(':scope > .plabel'), next = lab && lab.nextElementSibling;
    if (next && next.matches('ol.chain')) { var c0 = next.querySelector(':scope > li'); if (c0) { var k = keep([c0.firstElementChild]); k.insertBefore(lab, k.firstChild); } }
  });
  $$('[hidden]', document.querySelector('main')).forEach(function (el) { el.hidden = false; });

  // Clean heading text for the PDF bookmarks ("UNIT 1: Bail ...", "A.1 General principles"). Chrome builds bookmarks
  // from the heading text and repeats text styled in capitals, so the labels are written in capitals instead, and a
  // zero-size separator divides label and title.
  function sep(text) { var x = document.createElement('span'); x.className = 'pt-sep'; x.textContent = text; return x; }
  $$('main > section > h2').forEach(function (h) { var n = h.querySelector(':scope > .num'); if (!n) return;
    var label = norm(n.textContent), eyebrow = document.createElement('p'); eyebrow.className = 'h2-num'; eyebrow.textContent = label;
    h.parentNode.insertBefore(eyebrow, h); n.className = 'vh'; n.textContent = label + ': '; });
  $$('li.osec').forEach(function (o) { var c = o.querySelector(':scope > .osec-h .osec-code'); if (!c) return;
    var code = (o.id.split('-o-')[1] || '').replace(/-/g, '.'); if (code) c.setAttribute('data-full', code);
    var sp = sep(' '); sp.className = 'vh'; c.appendChild(sp); });

  // Contents: the course pages, then each unit with its sections.
  var toc = document.createElement('nav'); toc.className = 'ptoc'; toc.setAttribute('aria-label', 'Contents');
  toc.innerHTML = '<h2>Contents</h2>';
  var ol = document.createElement('ol');
  $$('main > section').forEach(function (sec) {
    var h = sec.querySelector('h2'); if (!h) return;
    var num = sec.querySelector(':scope > p.h2-num'), vh = h.querySelector('.vh'), li = document.createElement('li');
    var title = norm(h.textContent.replace(vh ? vh.textContent : '', ''));
    var numText = num ? norm(num.textContent).replace(/:$/, '') : '';
    li.innerHTML = '<a href="#' + sec.id + '"><span class="pt-num">' + (num ? num.textContent : '') + '</span>' + title + '</a>';
    var subs = $$('li.osec', sec).filter(function (o) { return o.parentElement.closest('li.osec') === null; });
    if (subs.length > 1 || (subs.length === 1 && subs[0].querySelector('.osec-code'))) {
      var sub = document.createElement('ol');
      subs.forEach(function (o) { var hh = o.querySelector('.osec-h'), c = hh.querySelector('.osec-code');
        var t = norm(hh.textContent.replace(c ? c.textContent : '', ''));
        var i = document.createElement('li');
        i.innerHTML = '<a href="#' + o.id + '"><span class="pt-num">' + (c ? c.textContent : '') + '</span>' + t + '</a>';
        sub.appendChild(i); });
      li.appendChild(sub);
    }
    ol.appendChild(li);
  });
  toc.appendChild(ol);
  var main = document.querySelector('main'); main.parentNode.insertBefore(toc, main);
  document.documentElement.classList.add('print-ready');
  if (location.hash) { var t = document.getElementById(location.hash.slice(1)); if (t) t.scrollIntoView(); }

  // Version switch: carry the place across, as on the other pages.
  $$('.vswitch a:not([aria-current])').forEach(function (a) { a.addEventListener('click', function () {
    if (location.hash) a.href = a.getAttribute('href').split('#')[0] + location.hash; }); });
})();
</script>
"""

VSWITCH = ('  <!-- vswitch -->\n  <nav class="vswitch" aria-label="Version"><span class="vs-label">Version</span><span class="vs-group">'
           '<a href="../course-concepts.html">1 · Original</a><a href="course-concepts.html">2 · New</a>'
           '<a href="print.html" aria-current="page">2 · Print</a></span></nav>\n  <!-- /vswitch -->\n')

TOOLS = ('    <div class="ptools"><button type="button" onclick="window.print()">Print or save as PDF</button>'
         '<a href="%s" download>Download PDF</a><span class="ptools-note">Everything in Version 2 on one page.</span></div>\n'
         % PDF_NAME)


def cut(s, start, end):
    """Remove every block from start up to and including end."""
    out = re.sub(re.escape(start) + r".*?" + re.escape(end), "", s, flags=re.S)
    return out


def make(src, dst):
    s = open(src, encoding="utf-8").read()
    s = re.sub(r"<script>.*?</script>\s*", "", s, flags=re.S)
    s = cut(s, '<dialog class="drawer"', "</dialog>")
    s = re.sub(r'  <!-- vswitch -->\n.*?<!-- /vswitch -->\n', lambda m: VSWITCH, s, count=1, flags=re.S)
    s = cut(s, '<nav class="toc"', "</nav>")
    s = re.sub(r'<nav class="pager".*?</nav>', "", s, flags=re.S)
    s = re.sub(r'\s*<section id="home" data-page="home">.*?</section>\n', "\n", s, count=1, flags=re.S)
    s = s.replace("<html", '<html class="print-page"', 1)
    s = s.replace("</style>", CSS + "</style>", 1)
    s = re.sub(r"<title>[^<]*</title>", "<title>Criminal Adjudication · Version 2 · Print</title>", s, count=1)
    s = s.replace("  </header>\n", TOOLS + "  </header>\n", 1)
    s = s.replace("</body>", JS + "</body>", 1)
    for needle in ('class="ptools"', 'class="print-page"', 'aria-current="page">2 · Print'):
        assert needle in s, needle
    assert "<script>" in s and s.count("<script>") == 1
    open(dst, "w", encoding="utf-8").write(s)
    print("wrote", dst, len(s.encode("utf-8")), "bytes")


if __name__ == "__main__":
    make(sys.argv[1], sys.argv[2])
