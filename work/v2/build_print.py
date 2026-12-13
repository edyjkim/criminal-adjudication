"""Build the printer-friendly v2 page (three tabs: study guide, case packet, class notes and problem sets; items not
discussed in class are left out) (v2/print.html) from the built v2 page.

    python3 -I work/v2/build_print.py v2/course-concepts.html v2/print.html

build_skeleton.py calls make() after every v2 build, so the two pages stay in step. The print page is one long page
that shows everything: the course overview and key themes, then every unit with each section's key idea, overview,
synthesis (with the case cards) and readings, and under each reading its full brief or summary. The v2 scripts, the
sidebar, tabs, pagers and the details drawer are dropped; a small script unfolds the drawer content in place.
"""
import os
import re
import sys

# One PDF per part (make_pdf.sh renders print.html?part=NAME for each).
PDFS = [("guide", "criminal-adjudication-v2-study-guide.pdf", "Study guide"),
        ("packet", "criminal-adjudication-v2-case-packet.pdf", "Case packet"),
        ("notes", "criminal-adjudication-v2-class-notes.pdf", "Class notes and problem sets")]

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
.ptabs { display: flex; flex-wrap: wrap; margin: 0 0 var(--s-xl); border-bottom: 1px solid var(--rule); }
.ptabs button { font: inherit; font-size: var(--s-md); font-weight: 500; padding: 0.55rem 1rem; margin-bottom: -1px; background: none;
  border: none; border-bottom: 2px solid transparent; color: var(--muted); cursor: pointer; }
.ptabs button:hover { color: var(--fg); }
.ptabs button[aria-selected="true"] { color: var(--fg); border-bottom-color: var(--fg); }
.ptabs button:focus-visible { outline: 2px solid var(--fg); outline-offset: 2px; }
html[data-ptab="guide"] main > section[data-part],
html[data-ptab="packet"] main > section:not([data-part="packet"]),
html[data-ptab="notes"] main > section:not([data-part="notes"]),
html[data-ptab="packet"] nav.ptoc:not(.ptoc-part), html[data-ptab="notes"] nav.ptoc:not(.ptoc-part),
html[data-ptab="all"] .ptabs, html[data-ptab="all"] nav.ptoc-part { display: none !important; }
html[data-ptab="packet"] #packet, html[data-ptab="notes"] #notes { margin-top: 0; padding-top: 0; border-top: none; }
nav.ptoc-part { margin: var(--s-lg) 0 var(--s-xl); }
nav.ptoc-part h2 { font-size: var(--s-lg); }
.notes ol.oreads { list-style: none; margin: 0; padding: 0; }
.notes li.mitem + li.mitem { margin-top: var(--s-lg); padding-top: var(--s-md); border-top: 1px solid var(--rule); }
a.pref { margin-left: auto; font-family: var(--mono); font-size: var(--s-xs); letter-spacing: 0.08em; text-transform: uppercase; color: var(--fg); text-decoration: none; }
a.pref::after { content: " →"; }
a.pref:hover { text-decoration: underline; }
.packet h3.punit-h { margin: var(--s-xxl) 0 var(--s-md); padding-top: var(--s-lg); border-top: 1px solid var(--fg); font-size: var(--s-lg); font-weight: 600; }
.packet h3.punit-h .punit-num { display: block; margin-bottom: 0.3rem; font-family: var(--mono); font-size: var(--s-xs); font-weight: 500; letter-spacing: 0.08em; color: var(--accent); }
.packet h4.psec-h { margin: var(--s-xl) 0 var(--s-sm); font-size: var(--s-md); font-weight: 600; }
.packet h4.psec-h .osec-code { margin-right: 0.4rem; }
.pentry { margin: 0 0 var(--s-lg); padding-top: var(--s-md); border-top: 1px solid var(--rule); }
.pentry .pentry-head { display: flex; flex-wrap: wrap; align-items: baseline; gap: 0.3rem 0.6rem; }
.pentry .pentry-src { margin: 0.3rem 0 0; font-family: var(--mono); font-size: var(--s-xs); color: var(--muted); }
.pentry .pentry-src a { color: var(--muted); }
.pentry .pbrief { margin-top: var(--s-sm); }
.packet > h3.punit-h:first-of-type { margin-top: var(--s-xl); }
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
  /* Clean paper look: no screen chrome. */
  /* 1. No grey bar beside briefs and class notes; no vertical lines anywhere. */
  .pbrief { border-left: 0; padding-left: 0; }
  .osub { border-left: 0; padding-left: 0; }
  .exam { border-left: 0; padding-left: 0; }
  /* 2. Case cards print as plain text: no box, tint, timeline line or square marker. */
  .chain > li { padding-left: 0; }
  .chain > li::before, .chain > li::after { display: none !important; }
  .ccard, .ccard.is-target { border: 0 !important; background: none !important; padding: 0 !important; animation: none !important; }
  /* 3. One rule per section (the dark one); spacing does the rest. */
  li.mitem, ol.oreads, p.plabel, a.goto, .dbrief + .dbrief { border-top: 0 !important; border-bottom: 0 !important; }
  li.mitem { padding-bottom: 0; margin-bottom: var(--s-md); }
  p.plabel { padding-top: 0; margin-top: var(--s-lg); }
  /* 4. Labels as plain small caps, not outlined boxes; role labels keep their colour. */
  .ctier, .role, .tier-tag { border: 0 !important; background: none !important; padding: 0 !important; border-radius: 0; }
  .ctier::before, .role::before { content: "· "; color: var(--muted); }
  .role-establishes { color: #2d5a3d !important; }
  .role-extends { color: #23476e !important; }
  .role-limits { color: #7a4f0f !important; }
  .role-overrules { color: #8a1f1f !important; }
  .mitem-head .ctier + .mitem-meta::before { content: "· "; }
  .pbrief { padding-top: 0; }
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
  .ptabs { display: none !important; }
  nav.ptoc-part { break-after: auto; }
  html[data-ptab="packet"] #packet, html[data-ptab="notes"] #notes { break-before: auto; }
  .packet h3.punit-h { break-before: page; margin-top: 0; padding-top: 0; border-top: none; }
  .packet > h3.punit-h:first-of-type { break-before: auto; margin-top: 2.2rem; }
  .pentry-head, .pentry-src, .psec-h, .punit-h { break-after: avoid; }
  main > section:not(.packet) li.mitem { break-inside: avoid; }
  a.pref::after { content: none; }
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
  /* Trailing padding at the end of a unit would spill onto a blank page before the next unit. */
  html.print-page li.osec:last-child, html.print-page li.mitem:last-child { padding-bottom: 0; border-bottom: none; }
  p.osrc { break-before: avoid; }
  a { color: inherit; text-decoration: none; }
  .role, .ctier { -webkit-print-color-adjust: exact; print-color-adjust: exact; }
}

@media screen { .hier-inunit { display: none; } }
/* ---- Print hierarchy (html.hier; ?flat turns it off) ----
   L1 unit: new page, heavy rule, red eyebrow, 24pt title, summary, "In this unit" list.
   L2 section: dark rule, solid letter badge, 16.5pt title, key idea in a tinted callout.
   L2b sub-section: red code, 12pt title.
   L3 block: red mono label with a hairline to the margin (Overview, Synthesis, Cases, Readings).
   L4 item: case cards (name 9.5pt semibold), reading index rows (kind in a hanging column), packet
      entries (12pt name, brief fields in a label column), class notes (red class eyebrow, 12pt title).
   L5 metadata: 7pt grey mono. */
@media print {
  html.hier { print-color-adjust: exact; -webkit-print-color-adjust: exact; }
  /* L1 unit */
  html.hier main > section.unit { border-top: 3pt solid var(--fg) !important; padding-top: var(--s-md) !important; }
  html.hier main > section.unit > p.h2-num { color: var(--accent); margin: 0 0 0.2rem; }
  html.hier main > section.unit > h2 { font-size: var(--s-xxl); font-weight: 600; line-height: 1.1; margin: 0 0 var(--s-md); }
  html.hier .unit-sum ul.bul { font-size: var(--s-lg); line-height: 1.45; }
  html.hier .unit-sum ul.bul li { margin-bottom: 0.35rem; }
  html.hier .hier-inunit { margin: var(--s-lg) 0 var(--s-xl); padding: var(--s-sm) var(--s-md); background: var(--panel); border-radius: 2px; }
  html.hier .hier-inunit p { margin: 0 0 0.35rem; font-family: var(--mono); font-size: var(--s-xs); letter-spacing: 0.08em; text-transform: uppercase; color: var(--muted); }
  html.hier .hier-inunit ol { list-style: none; margin: 0; padding: 0; }
  html.hier .hier-inunit li { font-size: var(--s-sm); line-height: 1.5; break-inside: avoid; font-family: var(--sans); text-transform: none; letter-spacing: 0; }
  html.hier .hier-inunit li.intop { margin-top: 0.2rem; }
  html.hier .hier-inunit li.insub { font-size: var(--s-xs); }
  html.hier .hier-inunit li b { font-family: var(--mono); font-weight: 500; color: var(--accent); display: inline-block; min-width: 2.2em; }
  html.hier .hier-inunit li.insub { padding-left: 2.2em; color: var(--muted); }
  /* L2 section */
  html.hier li.osec { border-top: 1pt solid var(--fg) !important; padding-top: var(--s-md) !important; margin-top: var(--s-xl) !important; }
  html.hier h3.osec-h, html.hier h4.psec-h { font-size: var(--s-xl); font-weight: 600; line-height: 1.2; margin: 0 0 var(--s-md); display: flex !important; align-items: center; gap: 0.6rem; }
  html.hier h3.osec-h .osec-code, html.hier h4.psec-h.l2 .osec-code { display: inline-flex; align-items: center; justify-content: center;
    min-width: 1.5em; height: 1.5em; padding: 0 0.3em; background: var(--fg); color: var(--bg); font-family: var(--mono); font-size: var(--s-md);
    font-weight: 500; border-radius: 2px; }
  html.hier p.osec-key { font-size: var(--s-lg); font-weight: 500; line-height: 1.4; background: var(--panel); padding: var(--s-sm) var(--s-md);
    border-radius: 2px; margin: 0 0 var(--s-md); }
  html.hier p.osec-key::before { content: "Key idea"; display: block; margin-bottom: 0.25rem; font-family: var(--mono); font-size: var(--s-xs);
    font-weight: 400; letter-spacing: 0.08em; text-transform: uppercase; color: var(--accent); }
  html.hier p.osec-key { break-inside: avoid; }
  html.hier h3.osec-h, html.hier h4.osec-h, html.hier h4.psec-h { break-after: avoid; }
  /* L2b sub-section */
  html.hier ol.osub { margin-top: var(--s-lg) !important; }
  html.hier ol.osub > li.osec { border-top: 0.5pt solid var(--muted) !important; margin-top: var(--s-lg) !important; padding-top: var(--s-sm) !important; }
  html.hier h4.osec-h, html.hier h4.psec-h.l2b { font-size: var(--s-lg); font-weight: 600; margin: 0 0 var(--s-sm); display: flex !important; gap: 0.5rem; align-items: baseline; }
  html.hier h4.osec-h .osec-code, html.hier h4.psec-h.l2b .osec-code { font-family: var(--mono); font-size: var(--s-md); font-weight: 500; color: var(--accent);
    background: none; min-width: 0; height: auto; padding: 0; }
  html.hier ol.osub p.osec-key { font-size: var(--s-md); }
  /* L2c third level (C.4.a): no rule, body-size title, grey code */
  html.hier ol.osub ol.osub > li.osec { border-top: 0 !important; margin-top: var(--s-lg) !important; padding-top: 0 !important; }
  html.hier ol.osub ol.osub > li.osec > .osec-h, html.hier h4.psec-h.l2c { font-size: var(--s-md); }
  html.hier ol.osub ol.osub > li.osec > .osec-h .osec-code, html.hier h4.psec-h.l2c .osec-code { color: var(--muted); font-size: var(--s-sm); }
  html.hier .packet h4.psec-h.l2c { border-top: 0; margin-top: var(--s-md) !important; padding-top: 0; }
  /* L3 block labels */
  html.hier p.plabel { display: flex !important; align-items: center; gap: 0.6rem; color: var(--accent) !important; margin: var(--s-lg) 0 var(--s-sm) !important;
    font-size: var(--s-xs) !important; letter-spacing: 0.08em; }
  html.hier p.plabel::after { content: ""; flex: 1; border-top: 0.5pt solid var(--rule); }
  /* L4 case cards */
  html.hier ol.chain > li { margin-bottom: var(--s-md) !important; }
  html.hier .ccard-head { display: flex; align-items: baseline; gap: 0.5rem; flex-wrap: wrap; }
  html.hier .ccard-name { font-size: var(--s-md); font-weight: 600; font-style: italic; }
  html.hier .ccard .isum { margin-top: 0.2rem; }
  /* L4 reading index rows: kind in a hanging column */
  html.hier main > section:not([data-part]) ol.oreads li.mitem { position: relative; padding-left: 6.5rem !important; margin-bottom: var(--s-sm) !important; }
  html.hier main > section:not([data-part]) ol.oreads li.mitem .okind { position: absolute; left: 0; width: 6rem; color: var(--muted); }
  html.hier main > section:not([data-part]) ol.oreads li.mitem .pkeep > p.plabel + .mitem-head .okind { top: auto; }
  html.hier main > section:not([data-part]) ol.oreads li.mitem .pkeep > p.plabel { margin-left: -6.5rem !important; }
  html.hier main > section:not([data-part]) ol.oreads li.mitem .mitem-title { font-weight: 500; }
  html.hier main > section:not([data-part]) ol.oreads li.mitem .mitem-foot { margin-top: 0.1rem; }
  /* L4 packet entries */
  html.hier .pentry { padding-top: var(--s-md) !important; margin-top: var(--s-md) !important; }
  html.hier .pentry-head { display: flex; flex-wrap: wrap; align-items: baseline; gap: 0.5rem; }
  html.hier .pentry-head .okind { flex-basis: 100%; color: var(--accent); }
  html.hier .pentry-head .mitem-title { font-size: var(--s-lg); font-weight: 600; }
  /* Hanging label, not a grid: Chrome ignores keep-together rules inside grid cells. */
  html.hier .pbrief dl.brief-list > div { display: block !important; position: relative; min-height: 2.4em; margin-bottom: var(--s-sm); }
  html.hier .pbrief dl.brief-list dt { font-family: var(--mono); font-size: var(--s-xs); font-weight: 400; letter-spacing: 0.08em; text-transform: uppercase;
    color: var(--muted); padding-top: 0.2rem; position: absolute; left: 0; top: 0; width: 7.5rem; }
  html.hier .pbrief dl.brief-list dd { margin: 0 0 0 8.5rem; }
  html.hier .pbrief dl.brief-list dd > :first-child { margin-top: 0 !important; padding-top: 0; }
  html.hier .pbrief dl.brief-list dd > ul.bul { margin: 0; }
  html.hier .pbrief dl.brief-list > div > p.osrc { margin-left: 8.5rem; }
  html.hier li.bul-group > .bul-h { display: block; break-after: avoid; }
  html.hier li.bul-group > ul > li:first-child { break-before: avoid; break-inside: avoid; }
  html.hier .pbrief dl.brief-list dd p.osrc { margin-top: var(--s-xs); }
  /* L4 class notes */
  html.hier .notes li.mitem { margin-bottom: var(--s-lg) !important; padding-top: var(--s-md) !important; border-top: 0.5pt solid var(--rule) !important; }
  html.hier .notes li.mitem .mitem-head { display: block; }
  html.hier .notes li.mitem .hier-eyebrow { display: block; font-family: var(--mono); font-size: var(--s-xs); letter-spacing: 0.08em; text-transform: uppercase; color: var(--accent); }
  html.hier .notes li.mitem .okind { display: none; }
  html.hier .notes li.mitem .mitem-title { display: block; font-size: var(--s-lg); font-weight: 600; margin: 0.1rem 0 0.25rem; }
  html.hier .notes li.mitem .mitem-meta { display: none; }
  html.hier .notes li.mitem > .isum { color: var(--muted); }
  /* L1 in the packet and class notes */
  html.hier .packet h3.punit-h { border-top: 3pt solid var(--fg); padding-top: var(--s-md); font-size: var(--s-xxl); font-weight: 600; line-height: 1.1; }
  html.hier .packet h3.punit-h .punit-num { display: block; color: var(--accent); margin-bottom: 0.2rem; }
  html.hier .packet h4.psec-h { border-top: 1pt solid var(--fg); padding-top: var(--s-md); margin-top: var(--s-xl) !important; }
  html.hier .packet h4.psec-h.l2b { border-top: 0.5pt solid var(--muted); margin-top: var(--s-lg) !important; padding-top: var(--s-sm); }
  /* The last item of a list leaves no margin to spill onto a blank page. */
  html.hier li.mitem:last-child, html.hier ol.chain > li:last-child, html.hier .pentry:last-child { margin-bottom: 0 !important; }
  /* L5 metadata */
  html.hier p.osrc, html.hier .mitem-src, html.hier .pentry-src, html.hier .mitem-meta { font-family: var(--mono); font-size: var(--s-xs) !important; color: var(--muted); }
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

  // The print version leaves out what was not discussed in class: those case cards and the readings tagged so.
  $$('details.cfold').forEach(function (d) { d.remove(); });
  $$('li.mitem').forEach(function (li) { if (li.querySelector('.mitem-head .ctier-none')) li.remove(); });
  $$('ol.oreads, ol.chain').forEach(function (o) { if (!o.querySelector('li')) o.remove(); });

  // A reading whose summary repeats its own card word for word keeps the summary only on the card.
  $$('li.mitem').forEach(function (li) {
    var c = document.getElementById('c-' + li.dataset.key), s = li.querySelector(':scope > .isum'), cs = c && c.querySelector('.isum');
    if (s && cs && s.textContent.trim() === cs.textContent.trim()) s.remove();
  });
  // A class note's file code ("Class notes 260921") says nothing on paper; the date is in the title line.
  $$('.mitem-src').forEach(function (e) {
    var rest = e.textContent.trim().replace(/^Class notes \d{6}(?:,\s*\d{6})*\s*(?:·\s*)?/, '');
    if (rest === e.textContent.trim()) return;
    if (rest) { e.textContent = rest; return; }
    var foot = e.closest('.mitem-foot'); e.remove();
    if (foot && !foot.textContent.trim()) foot.remove();
  });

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
  // Each reading's details (brief, summary or note) go to the packet at the end, grouped by unit and section, unless they
  // only repeat the reading's summary. The reading links to its packet entry and the entry links back.
  var packet = [];
  $$('li.mitem').forEach(function (li) {
    var tpl = li.querySelector('template.mdetail'), sum = li.querySelector('.isum');
    var foot = li.querySelector('.mitem-foot'); if (foot) { var a = foot.querySelector('.mitem-actions'); if (a) a.remove(); }
    if (!tpl) return;
    var box = document.createElement('div'); box.className = 'pbrief'; box.appendChild(tpl.content.cloneNode(true)); tpl.remove();
    var text = norm(box.textContent), h = box.querySelector('h4'); if (h) text = norm(text.replace(norm(h.textContent), ''));
    if (sum && box.querySelector('dl') === null && norm(sum.textContent) && text.indexOf(norm(sum.textContent)) === 0
        && text.length <= norm(sum.textContent).length + 120) return;  // the details repeat the summary
    if (!norm(box.textContent)) return;
    // A brief's source line travels with its last field, so it never starts a page alone.
    var src = box.querySelector('dl.brief-list + p.osrc');
    if (src) src.previousElementSibling.lastElementChild.appendChild(src);
    if (li.closest('.oextra')) { li.appendChild(box); return; }  // class notes and problem sets: details stay with the item
    var key = li.dataset.key, unit = li.closest('section.unit'), osec = li.closest('li.osec');
    var entry = document.createElement('div'); entry.className = 'pentry'; entry.id = 'p-' + key;
    var head = li.querySelector('.mitem-head').cloneNode(true); head.className = 'mitem-head pentry-head'; entry.appendChild(head);
    var back = document.createElement('p'); back.className = 'pentry-src';
    var srcText = li.querySelector('.mitem-src'); back.innerHTML = (srcText ? srcText.innerHTML + ' · ' : '') + '<a href="#' + li.id + '">Back to the reading</a>';
    entry.appendChild(back); entry.appendChild(box);
    packet.push({ unit: unit, osec: osec, entry: entry });
    var ref = document.createElement('a'); ref.className = 'pref'; ref.href = '#p-' + key;
    ref.textContent = box.querySelector('dl.brief-list') ? 'Full brief in the packet' : 'Details in the packet';
    (foot || li).appendChild(ref);
  });
  function unitHeading(unit, prefix) {
    var uh = unit.querySelector(':scope > h2'), un = uh.querySelector('.num');
    var h3 = document.createElement('h3'); h3.className = 'punit-h'; h3.id = prefix + '-' + unit.id;
    h3.innerHTML = '<span class="punit-num">' + norm(un.textContent).toUpperCase() + '</span><span class="vh">: </span>'
      + norm(uh.textContent.replace(un.textContent, ''));
    return h3;
  }
  if (packet.length) {
    var pk = document.createElement('section'); pk.id = 'packet'; pk.className = 'packet';
    pk.dataset.part = 'packet';
    pk.innerHTML = '<h2><span class="num">Case packet</span>Briefs and reading details</h2>';
    var lastUnit = null, lastSec;
    packet.forEach(function (p) {
      if (p.unit !== lastUnit) {
        lastUnit = p.unit; lastSec = undefined;
        pk.appendChild(unitHeading(p.unit, 'packet'));
      }
      if (p.osec !== lastSec) {
        lastSec = p.osec;
        var h4 = document.createElement('h4'); h4.className = 'psec-h';
        if (p.osec) { var oh = p.osec.querySelector(':scope > .osec-h'), oc = oh.querySelector('.osec-code');
          var code = (p.osec.id.split('-o-')[1] || '').replace(/-/g, '.'); if (code.indexOf('.') < 0) code += '.';
          h4.innerHTML = (oc ? '<span class="osec-code">' + code + '</span><span class="vh"> </span>' : '') + norm(oh.textContent.replace(oc ? oc.textContent : '', '')); }
        else h4.textContent = 'Class notes and problem sets';
        pk.appendChild(h4);
      }
      pk.appendChild(p.entry);
    });
    (function (m) { m.insertBefore(pk, m.querySelector(':scope > footer')); })(document.querySelector('main'));
  }
  var extras = $$('section.unit .oextra');
  if (extras.length) {
    var nt = document.createElement('section'); nt.id = 'notes'; nt.className = 'packet notes'; nt.dataset.part = 'notes';
    nt.innerHTML = '<h2><span class="num">Class notes packet</span>Class notes and problem sets</h2>';
    extras.forEach(function (x) {
      nt.appendChild(unitHeading(x.closest('section.unit'), 'notes'));
      $$('ol.oreads', x).forEach(function (o) { nt.appendChild(o); });
      x.remove();
    });
    (function (m) { m.insertBefore(nt, m.querySelector(':scope > footer')); })(document.querySelector('main'));
  }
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
    if (sec.classList.contains('packet')) { var ps = document.createElement('ol');
      $$('h3.punit-h', sec).forEach(function (h3) { var pn = h3.querySelector('.punit-num'), i = document.createElement('li');
        i.innerHTML = '<a href="#' + h3.id + '"><span class="pt-num">' + norm(pn.textContent) + '</span>' + norm(h3.textContent.replace(pn.textContent, '').replace(/^:\s*/, '')) + '</a>';
        ps.appendChild(i); });
      li.appendChild(ps); ol.appendChild(li); return; }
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

  var root = document.documentElement, parts = $$('main > section[data-part]');
  parts.forEach(function (sec) {
    var tl = toc.querySelector('a[href="#' + sec.id + '"]'), units = tl && tl.parentNode.querySelector('ol');
    if (!units) return;
    var pc = document.createElement('nav'); pc.className = 'ptoc ptoc-part'; pc.setAttribute('aria-label', 'Contents of this part');
    pc.innerHTML = '<h2>Contents</h2>'; pc.appendChild(units.cloneNode(true));
    var ph = sec.querySelector(':scope > h2'); ph.parentNode.insertBefore(pc, ph.nextSibling);
  });
  var bar = document.createElement('div'); bar.className = 'ptabs'; bar.setAttribute('role', 'tablist'); bar.setAttribute('aria-label', 'Parts');
  bar.innerHTML = '<button type="button" role="tab" data-tab="guide">Study guide</button>'
    + (document.getElementById('packet') ? '<button type="button" role="tab" data-tab="packet">Case packet</button>' : '')
    + (document.getElementById('notes') ? '<button type="button" role="tab" data-tab="notes">Class notes and problem sets</button>' : '');
  toc.parentNode.insertBefore(bar, toc);
  function tabOf(el) { var sec = el && el.closest && el.closest('main > section[data-part]'); return sec ? sec.dataset.part : 'guide'; }
  function showTab(t) { root.dataset.ptab = t;
    $$('.ptabs button').forEach(function (b) { b.setAttribute('aria-selected', b.dataset.tab === t ? 'true' : 'false'); }); }
  var only = (location.search.match(/[?&]part=(guide|packet|notes)\b/) || [])[1];
  if (/[?&]all\b/.test(location.search) || !parts.length) root.dataset.ptab = 'all';
  else if (only) {
    // One part on its own, for that part's PDF: links into the other parts become plain text.
    showTab(only); root.classList.add('one-part');
    // The contents list names only this part.
    $$('nav.ptoc a[href^="#"]').forEach(function (x) {
      var t = document.getElementById(x.getAttribute('href').slice(1)), li = x.closest('li');
      if (t && li && tabOf(t) !== only) li.remove();
    });
    $$('main a[href^="#"]').forEach(function (a) {
      var t = document.getElementById(a.getAttribute('href').slice(1));
      if (!t || tabOf(t) === only) return;
      if (a.matches('.pref') || a.closest('.pentry-src')) {
        // Drop the cross-reference and the separator before it ("Packet p. 4 · Back to the reading").
        var prev = a.previousSibling;
        if (prev && prev.nodeType === 3) prev.textContent = prev.textContent.replace(/\s*·\s*$/, '');
        a.remove(); return;
      }
      var sp = document.createElement('span'); sp.textContent = a.textContent; a.replaceWith(sp);
    });
  }
  else {
    showTab(tabOf(location.hash ? document.getElementById(location.hash.slice(1)) : null));
    bar.addEventListener('click', function (e) { var b = e.target.closest('button[data-tab]'); if (!b) return;
      showTab(b.dataset.tab);
      history.replaceState(null, '', b.dataset.tab === 'guide' ? location.pathname + location.search : '#' + document.querySelector('main > section[data-part="' + b.dataset.tab + '"]').id);
      window.scrollTo(0, 0); });
    // A link into another part switches tabs first; the browser then scrolls to the target.
    document.addEventListener('click', function (e) { var a = e.target.closest('a[href^="#"]'); if (!a) return;
      var t = document.getElementById(a.getAttribute('href').slice(1)); if (t) showTab(tabOf(t)); }, true);
    window.addEventListener('hashchange', function () { var t = location.hash && document.getElementById(location.hash.slice(1));
      if (t) { showTab(tabOf(t)); t.scrollIntoView(); } });
  }

  // ---- Print hierarchy (on unless ?flat) and one-unit printing (?unit=ID) ----
  var unitOnly = (location.search.match(/[?&]unit=([a-z0-9]+)/) || [])[1];
  if (unitOnly && document.getElementById(unitOnly)) {
    $$('main > section:not([data-part])').forEach(function (sec) { if (sec.id !== unitOnly) sec.remove(); });
    $$('section[data-part] > h3.punit-h').forEach(function (h) {
      if (h.id.replace(/^(packet|notes)-/, '') === unitOnly) return;
      var n = h.nextElementSibling;
      while (n && !n.matches('h3.punit-h')) { var nx = n.nextElementSibling; n.remove(); n = nx; }
      h.remove();
    });
    $$('nav.ptoc a[href^="#"]').forEach(function (x) {
      if (!document.getElementById(x.getAttribute('href').slice(1))) { var li = x.closest('li'); if (li) li.remove(); }
    });
  }
  if (!/[?&]flat\b/.test(location.search)) {
    root.classList.add('hier');
    // Running header: the part being printed (the chosen part, or the open tab when printing from the page).
    var PARTS = { guide: 'Study guide', packet: 'Case packet', notes: 'Class notes and problem sets' };
    var st = document.createElement('style');
    function runningHead() {
      var name = PARTS[only || root.dataset.ptab] || '';
      st.textContent = '@media print { @page { @top-left { content: "Criminal Adjudication' + (name ? '  ·  ' + name : '')
        + '"; font-family: "IBM Plex Mono", monospace; font-size: 7pt; letter-spacing: 0.08em; text-transform: uppercase; color: #64615b; } } }';
    }
    runningHead(); document.head.appendChild(st);
    window.addEventListener('beforeprint', runningHead);
    // Section letters sit in a badge ("A"); the period stays for bookmarks but is invisible.
    $$('h3.osec-h > .osec-code').forEach(function (c) {
      var t = c.firstChild; if (t && t.nodeType === 3 && /\.$/.test(t.textContent)) {
        t.textContent = t.textContent.replace(/\.$/, ''); var v = document.createElement('span'); v.className = 'vh'; v.textContent = '.'; c.insertBefore(v, t.nextSibling); }
    });
    // Sub-section codes in full ("A.1" rather than "1.").
    $$('h4.osec-h > .osec-code').forEach(function (c) { var f = c.getAttribute('data-full'); var t = c.firstChild; if (f && t && t.nodeType === 3) t.textContent = f; });
    // Packet section headings: top-level ("A.") or sub-section ("A.1").
    $$('h4.psec-h').forEach(function (h) {
      var c = h.querySelector('.osec-code'); if (!c) { h.classList.add('l2'); return; }
      // Keep the bookmark's space inside the code span: a flex item holding only a space is dropped from bookmarks.
      var sib = c.nextElementSibling; if (sib && sib.classList.contains('vh')) c.appendChild(sib);
      if (/\.\d+\.[a-z]/.test(c.textContent)) h.classList.add('l2b', 'l2c');
      else if (/\.\d/.test(c.textContent)) h.classList.add('l2b');
      else { h.classList.add('l2'); var t = c.firstChild; if (t && t.nodeType === 3) { t.textContent = t.textContent.replace(/\.$/, '');
        var v = document.createElement('span'); v.className = 'vh'; v.textContent = '.'; c.insertBefore(v, t.nextSibling); } }
    });
    // A packet sub-section ("A.1") whose parent section has no entries of its own gets the parent's heading first.
    var unitId = null;
    $$('section[data-part] > h3.punit-h, section[data-part] > h4.psec-h').forEach(function (h) {
      if (h.matches('h3')) { unitId = h.id.replace(/^(packet|notes)-/, ''); return; }
      if (!h.classList.contains('l2b')) return;
      var letter = h.querySelector('.osec-code').textContent.split('.')[0];
      var prev = h.previousElementSibling;
      while (prev && !prev.matches('h4.psec-h, h3.punit-h')) prev = prev.previousElementSibling;
      if (prev && prev.matches('h4.psec-h') && (prev.classList.contains('l2') && prev.querySelector('.osec-code') && prev.querySelector('.osec-code').textContent.charAt(0) === letter
          || prev.classList.contains('l2b') && prev.querySelector('.osec-code').textContent.split('.')[0] === letter)) return;
      var src = unitId && document.querySelector('#' + unitId + '-o-' + letter + ' > .osec-h'); if (!src) return;
      var c = src.querySelector('.osec-code');
      var nh = document.createElement('h4'); nh.className = 'psec-h l2';
      nh.innerHTML = '<span class="osec-code">' + letter + '<span class="vh">.</span><span class="vh">\u00a0</span></span>';
      nh.appendChild(document.createTextNode(src.textContent.replace(c ? c.textContent : '', '').trim()));
      h.parentNode.insertBefore(nh, h);
    });
    // Flex headings collapse a plain space at an item's edge, which runs the bookmark text together; use a no-break space.
    $$('h3.osec-h .vh, h4.osec-h .vh, h4.psec-h .vh').forEach(function (v) { if (v.textContent === ' ') v.textContent = '\u00a0'; });
    // Overview and Cases labels, so every block in a section is named.
    function label(text) { var l = document.createElement('p'); l.className = 'plabel'; l.textContent = text; return l; }
    $$('ul.osec-sum').forEach(function (u) {
      if (u.classList.contains('pkeep-head')) return;
      var prev = u.previousElementSibling; if (prev && prev.matches('p.osec-key')) u.parentNode.insertBefore(label('Overview'), u);
    });
    $$('ol.chain').forEach(function (ol) {
      var first = ol.querySelector(':scope > li'); if (!first) return;
      var k = document.createElement('div'); k.className = 'pkeep';
      ol.parentNode.insertBefore(k, ol); k.appendChild(label('Cases')); k.appendChild(ol);
    });
    // Class notes: "Class 4 · Sept 21, 2026" as an eyebrow, the topic as the title.
    $$('.notes li.mitem').forEach(function (li) {
      var t = li.querySelector('.mitem-title'), m = li.querySelector('.mitem-meta'), k = li.querySelector('.okind'); if (!t) return;
      var mm = t.textContent.match(/^(Class(?:es)? [\d–-]+):\s*(.*)$/), e = document.createElement('span'); e.className = 'hier-eyebrow';
      if (mm) { e.textContent = mm[1] + (m ? '  ·  ' + m.textContent : ''); t.textContent = mm[2]; }
      else { e.textContent = (k ? k.textContent : '') + (m && m.textContent ? '  ·  ' + m.textContent : ''); }
      t.parentNode.insertBefore(e, t);
    });
    // "In this unit": the unit's sections, under its summary.
    $$('main > section.unit').forEach(function (u) {
      var items = $$('li.osec', u); if (items.length < 2) return;
      var box = document.createElement('div'); box.className = 'hier-inunit';
      box.innerHTML = '<p>In this unit</p><ol></ol>';
      items.forEach(function (o) {
        var h = o.querySelector(':scope > .osec-h'); if (!h) return;
        var c = h.querySelector('.osec-code'), li = document.createElement('li');
        var code = c ? (c.getAttribute('data-full') || c.textContent).replace(/[.\s]+$/, '') : '';
        var name = h.textContent.replace(c ? c.textContent : '', '').trim();
        li.className = o.parentElement.classList.contains('osub') ? 'insub' : 'intop';
        li.innerHTML = '<b></b>'; li.firstChild.textContent = code; li.appendChild(document.createTextNode(name));
        box.querySelector('ol').appendChild(li);
      });
      var sum = u.querySelector(':scope > .unit-sum');
      if (sum) sum.parentNode.insertBefore(box, sum.nextSibling);
    });
  }

  root.classList.add('print-ready');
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

TOOLS = ('    <div class="ptools"><button type="button" onclick="window.print()">Print or save this tab as PDF</button>'
         + ''.join('<a href="%s" download>%s PDF</a>' % (f, label) for _, f, label in PDFS)
         + '</div>\n')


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
