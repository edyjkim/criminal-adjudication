"""Build the v2 skeleton page from work/v2/manifest.json, reusing v1's styles, contents rail, drawer and scripts.

Model (mirrors the syllabus tables of contents):
  Unit
    A. Section                       Overview tab (principles summary, readings) | Synthesis tab (case cards)
      1. Sub-section                 (same; a parent section shows its own summary, then its sub-sections)
        a. Sub-sub-section
Each leaf section (one with readings) has two tabs: Overview (its principles summary and readings) and Synthesis (its
case cards). Each unit is its own page, with sections always open. Class notes and problem sets close each
unit. Text is a placeholder unless a unit has
work/v2/content_<uid>.json (sections, briefs, shorts, notes, rules); the older drafts (overview_*.json,
summary_*.json, card_rules.json) stay on disk but are not used.

Usage: python3 -I work/v2/build_skeleton.py work/v1/course-concepts.html work/v2/manifest.json v2/course-concepts.html
(work/v1/course-concepts.html is the retired v1 page, kept only as the source of item keys and metadata.)
"""
import html
import json
import os
import re
import sys

FIELDS = ["Citation and court", "Facts", "Procedural posture", "Issue", "Arguments of the parties", "Rule", "Holding",
          "Reasoning", "Disposition", "Remedy", "Separate opinions", "Subsequent history"]
TBW = '<p class="placeholder">To be written.</p>'
SUMMARY_TBW = '<p class="osec-sum tbw">Summary of the principles to be written.</p>'

# Titles as the tables of contents give them. Parent sections (those with sub-sections) are not in the manifest.
PARENT = {
    ("u2", "A"): "Prosecutorial discretion",
    ("u2", "D"): "Joinder of charges and defendants",
    ("u4", "A"): "Discovery",
    ("u4", "C"): "Trial by jury",
    ("u4", "C.4"): "Reasonable doubt and unanimity",
}
TITLE = {
    ("u2", "A.1"): "General principles",
    ("u2", "D.1"): "General principles",
}

CSS = """
/* v2 discussion tiers */
.ctier { display: inline-block; font-family: var(--mono); font-size: var(--s-xs); letter-spacing: 0.08em; text-transform: uppercase; line-height: 1.5; padding: 0 0.4rem; border: 1px solid var(--rule); border-radius: var(--radius); color: var(--muted); white-space: nowrap; }
.ctier-main { color: var(--accent); border-color: var(--accent); }
.ctier-none { border-style: dashed; }
.ccard[data-tier="none"] { opacity: 0.6; }
details.cfold { margin-top: var(--s-md); }
details.cfold summary { cursor: pointer; font-family: var(--mono); font-size: var(--s-xs); letter-spacing: 0.08em; text-transform: uppercase; color: var(--muted); }
details.cfold summary:hover { color: var(--fg); }
details.cfold summary:focus-visible { outline: 2px solid var(--fg); outline-offset: 2px; }
details.cfold > .chain { margin-top: var(--s-sm); }
.ccard-head .ctier { margin-left: 0.5rem; }
/* v2 skeleton */
.v2-note { margin: 0; font-size: var(--s-sm); color: var(--muted); max-width: 68ch; }
.tbw { color: var(--muted); font-style: italic; }
/* v2 outline: the syllabus hierarchy */
.outline { display: grid; gap: var(--s-xl); min-width: 0; }
.otree, .osub { list-style: none; margin: 0; padding: 0; }
.otree > .osec { border-top: 1px solid var(--fg); padding: var(--s-lg) 0 var(--s-xl); }
.osec { display: grid; gap: var(--s-sm); min-width: 0; scroll-margin-top: 1.5rem; }
.osub { display: grid; gap: var(--s-lg); margin-top: var(--s-md); padding-left: var(--s-lg); border-left: 1px solid var(--rule); }
.osec-h { display: flex; align-items: baseline; gap: 0.6rem; margin: 0; font-family: var(--sans); font-size: var(--s-lg); font-weight: 600; line-height: 1.3; }
.osub .osec-h { font-size: var(--s-md); }
.osec-code { font-family: var(--mono); font-size: var(--s-xs); font-weight: 500; letter-spacing: 0.08em; color: var(--accent); min-width: 2ch; }
.osec-sum { margin: 0; max-width: 68ch; }
.unit-sum { max-width: 68ch; margin: 0 0 var(--s-xl); font-size: var(--s-md); }
.unit-sum ul.bul, .unit-sum p { margin: 0; }
.osec-key { margin: 0 0 var(--s-sm); max-width: 68ch; font-size: var(--s-md); font-weight: 600; line-height: 1.45; }
main > section[data-page][hidden] { display: none; }
html { scroll-behavior: auto; }
/* The big course header shows only on the course page; unit pages start with their own unit title. */
html[data-page]:not([data-page="home"]) header.mast { display: none; }
header.mini-mast { display: none; }
html[data-page]:not([data-page="home"]) header.mini-mast { display: grid; gap: 0.2rem; padding-bottom: var(--s-sm); border-bottom: 1px solid var(--fg); margin-bottom: var(--s-md); }
nav.toc header.mini-mast a { display: block; padding: 0; color: var(--fg); text-decoration: none; font-weight: 600; font-size: var(--s-md); line-height: 1.25; }
nav.toc header.mini-mast a::before { display: none; }
header.mini-mast a:hover { text-decoration: underline; }
header.mini-mast span { font-family: var(--mono); font-size: var(--s-xs); letter-spacing: 0.08em; text-transform: uppercase; color: var(--muted); }
ol.home-pages { gap: var(--s-md); }
ol.home-pages a { font-size: var(--s-md); }
nav.pager { display: flex; justify-content: space-between; gap: var(--s-md); margin-top: var(--s-xl); padding-top: var(--s-md); border-top: 1px solid var(--rule); }
nav.pager a { display: grid; gap: 0.2rem; color: var(--fg); text-decoration: none; font-weight: 500; max-width: 45%; }
nav.pager a:hover { text-decoration: underline; }
nav.pager .pg-next { text-align: right; margin-left: auto; }
.pg-dir { font-family: var(--mono); font-size: var(--s-xs); letter-spacing: 0.08em; text-transform: uppercase; color: var(--muted); font-weight: 400; }
.pg-prev .pg-dir::before { content: "← "; }
.pg-next .pg-dir::after { content: " →"; }
ul.bul { margin: 0; padding-left: 1.1rem; display: grid; gap: 0.3rem; max-width: 68ch; }
ul.bul li { padding-left: 0.15rem; }
ul.bul li::marker { color: var(--muted); }
dd ul.bul { gap: 0.2rem; }
ul.bul-groups { list-style: none; padding-left: 0; gap: var(--s-sm); }
ul.bul-groups > li { padding-left: 0; }
.bul-h { display: block; font-weight: 600; margin-bottom: 0.15rem; }
.osec-go { justify-self: start; font-family: var(--mono); font-size: var(--s-xs); }
.oreads { list-style: none; margin: var(--s-xs) 0 0; padding: 0; border-top: 1px solid var(--rule); }
.oreads .mitem { padding: 0.55rem 0; gap: 0.15rem; }
.oreads .mitem-head { gap: 0.2rem 0.6rem; }
.oreads .mitem-title { font-weight: 500; }
.okind { font-family: var(--mono); font-size: var(--s-xs); letter-spacing: 0.08em; text-transform: uppercase; color: var(--muted); }
.oextra { display: grid; gap: var(--s-sm); border-top: 1px solid var(--fg); padding-top: var(--s-lg); }
.oextra-h { margin: 0; font-family: var(--sans); font-size: var(--s-lg); font-weight: 600; }
.osrc { margin: 0; font-family: var(--mono); font-size: var(--s-xs); color: var(--muted); }
.dbrief .osrc { margin-top: var(--s-md); }
.dbrief-short { margin: 0; }
/* v2 collapsible units and sections */
button.fold { all: unset; cursor: pointer; }
button.fold:focus-visible { outline: 2px solid var(--fg); outline-offset: 3px; border-radius: var(--radius); }
section.unit > h2 > button.fold { display: grid; gap: 0.5rem; }
.osec-h > button.fold, .oextra-h > button.fold { display: flex; align-items: baseline; gap: 0.6rem; }
.tabs.stabs { margin: var(--s-xs) 0 0; gap: var(--s-lg); }
.tabs.stabs button { padding: 0.3rem 0; font-size: var(--s-sm); }
.spanel { display: grid; gap: var(--s-sm); min-width: 0; padding-top: var(--s-sm); }
.spanel[hidden] { display: none; }
button.fold.sumtoggle { display: inline-flex; align-items: baseline; font-family: var(--mono); font-size: var(--s-xs); letter-spacing: 0.08em; text-transform: uppercase; color: var(--muted); }
button.fold.sumtoggle:hover { color: var(--fg); }
.sumtoggle .fold-ic { margin-left: 0.4rem; }
.mitem-actions .sumtoggle { margin-right: 1rem; }
#overview:not([hidden]), #themes:not([hidden]) { display: block; }
.course-body { display: grid; gap: var(--s-md); }
.course-lead { margin: 0; max-width: 68ch; }
ol.course-units { list-style: none; margin: 0; padding: 0; display: grid; gap: var(--s-sm); max-width: 68ch; }
ol.course-units li { display: grid; gap: 0.15rem; }
ol.course-units a { font-weight: 500; color: var(--fg); text-decoration: none; }
ol.course-units a:hover { text-decoration: underline; }
.cu-num { font-family: var(--mono); font-size: var(--s-xs); letter-spacing: 0.08em; text-transform: uppercase; color: var(--accent); margin-right: 0.4rem; }
.cu-desc { font-size: var(--s-sm); color: var(--muted); }
ol.themes { list-style: none; margin: 0; padding: 0; display: grid; gap: var(--s-lg); max-width: 68ch; }
ol.themes h3 { margin: 0 0 0.3rem; font-size: var(--s-md); font-weight: 600; }
ol.themes p { margin: 0; }
ol.themes .osrc { margin-top: 0.35rem; }
.isum { margin: 0.25rem 0 0; max-width: 68ch; font-size: var(--s-sm); line-height: 1.55; }
.ccard-foot { margin-top: 0.35rem; }
.spanel > .chain, .spanel > .cfold { margin-top: var(--s-md); }
.ccard-head .role { margin-left: auto; }
.fold-ic { display: inline-block; flex: none; width: 0.4em; height: 0.4em; margin-left: 0.55rem; border-right: 1.5px solid var(--muted); border-bottom: 1.5px solid var(--muted); transform: translateY(-0.2em) rotate(45deg); transition: transform 0.15s ease; }
button.fold[aria-expanded="false"] .fold-ic { transform: translateY(-0.05em) rotate(-45deg); }
button.fold:hover .fold-ic { border-color: var(--fg); }
@media (prefers-reduced-motion: reduce) { .fold-ic { transition: none; } }
.unit-body { min-width: 0; }
.osec-body { display: grid; gap: var(--s-sm); min-width: 0; }
.fold-body[hidden] { display: none; }
"""


FOLD_JS = """<script>
/* v2: collapsible units and sections. A link into a collapsed part opens it (and every collapsed part around it)
   before the page's own link handlers run. */
(function () {
  function setFold(btn, open) {
    btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    var body = document.getElementById(btn.getAttribute('aria-controls'));
    if (body) body.hidden = !open;
  }
  function reveal(t) {
    var own = t.querySelector(':scope > .fold-body');
    if (own && own.hidden) setFold(document.querySelector('button.fold[aria-controls="' + own.id + '"]'), true);
    for (var el = t; el && el !== document.body; el = el.parentElement) {
      if (el.classList.contains('fold-body') && el.hidden) {
        var btn = document.querySelector('button.fold[aria-controls="' + el.id + '"]');
        if (btn) setFold(btn, true);
      }
    }
  }
  document.addEventListener('click', function (e) {
    var btn = e.target.closest('button.fold');
    if (btn) setFold(btn, btn.getAttribute('aria-expanded') !== 'true');
  });
  /* Pages and navigation. One page is shown at a time: the landing page, Overview, Key themes, or a unit.
     Every in-page link goes through navigate(), the only code that scrolls the window:
     - a jump to another page is instant and lands at the target;
     - a Synthesis link on the same page scrolls smoothly and flashes the card;
     - each jump is a history entry that remembers where you were, so Back and Forward return to the same spot. */
  var pageEls = Array.prototype.slice.call(document.querySelectorAll('main > section[data-page]'));
  var current = null;
  var REDUCE = window.matchMedia('(prefers-reduced-motion: reduce)');
  if ('scrollRestoration' in history) history.scrollRestoration = 'manual';
  function instant(y) { window.scrollTo({ top: y, left: 0, behavior: 'instant' }); }
  function rail() { if (window.v2RailUpdate) window.v2RailUpdate(); }
  function pageOf(t) {
    var s = t.closest('main > section[data-page]');
    return s ? s.dataset.page : null;
  }
  function show(p) {
    if (!p || p === current) return false;
    pageEls.forEach(function (s) { s.hidden = s.dataset.page !== p; });
    current = p;
    document.documentElement.dataset.page = p;
    instant(0);
    return true;
  }
  function openAround(t) {
    reveal(t);
    var panel = t.closest('[role="tabpanel"]');
    if (panel && panel.hidden) { var tab = document.querySelector('[aria-controls="' + panel.id + '"]'); if (tab) tab.click(); }
    var fold = t.closest('details'); if (fold && !fold.open) fold.open = true;
  }
  function isCard(t) { return t.matches('.ccard, .dline'); }
  function targetY(t) {
    var r = t.getBoundingClientRect();
    // A page starts at the top of the window; on a narrow screen, where the contents list sits above it, at its heading.
    if (t.matches('main > section[data-page]')) { var top = r.top + window.scrollY; return (top < 240 || t.dataset.page === 'home') ? 0 : top - 16; }
    // Cards sit 40% down the screen, with their neighbours in view; anything else sits just below the top.
    var y = r.top + window.scrollY - (isCard(t) ? window.innerHeight * 0.4 : 24);
    var max = document.documentElement.scrollHeight - window.innerHeight;
    return Math.max(0, Math.min(y, max));
  }
  function flash(t) {
    document.querySelectorAll('.is-target').forEach(function (d) { d.classList.remove('is-target'); });
    void t.offsetWidth; t.classList.add('is-target');
  }
  function navigate(t, smooth) {
    var samePage = pageOf(t) === current;
    show(pageOf(t));
    openAround(t);
    var y = targetY(t), card = isCard(t);
    var done = function () { rail(); if (card) flash(t); };
    if (smooth && samePage && !REDUCE.matches && Math.abs(y - window.scrollY) > 4) {
      var finished = false, fin = function () { if (finished) return; finished = true; window.removeEventListener('scrollend', fin); done(); };
      window.addEventListener('scrollend', fin);
      setTimeout(fin, 900);
      window.scrollTo({ top: y, left: 0, behavior: 'smooth' });
    } else { instant(y); done(); }
  }
  // Remember the scroll position in the current history entry (on every jump, and shortly after scrolling stops).
  // Which section tabs are open (Overview or Synthesis) is part of the place, since it changes what sits at that position.
  function openTabs() {
    return Array.prototype.slice.call(document.querySelectorAll('main [role="tab"][aria-selected="true"]'))
      .filter(function (b) { return b.offsetParent !== null; }).map(function (b) { return b.id; });
  }
  function restoreTabs(ids) {
    if (!ids) return;
    ids.forEach(function (id) { var b = document.getElementById(id); if (b && b.getAttribute('aria-selected') !== 'true') b.click(); });
    // Any other section on the page goes back to its first tab.
    Array.prototype.slice.call(document.querySelectorAll('main [role="tablist"]')).forEach(function (list) {
      if (list.offsetParent === null) return;
      var tabs = list.querySelectorAll('[role="tab"]'), keep = false;
      tabs.forEach(function (b) { if (ids.indexOf(b.id) >= 0) keep = true; });
      if (!keep && tabs[0] && tabs[0].getAttribute('aria-selected') !== 'true') tabs[0].click();
    });
  }
  function remember() {
    try { history.replaceState({ v2: 1, page: current, y: Math.round(window.scrollY), tabs: openTabs() }, '', location.href); } catch (e) {}
  }
  var saveTimer = null;
  window.addEventListener('scroll', function () { clearTimeout(saveTimer); saveTimer = setTimeout(remember, 200); }, { passive: true });
  document.addEventListener('click', function (e) {
    var a = e.target.closest('a[href^="#"]');
    if (!a || a.closest('.vswitch')) return;
    var id = decodeURIComponent(a.getAttribute('href').slice(1));
    var t = id && document.getElementById(id);
    if (!t) return;
    e.preventDefault();
    e.stopImmediatePropagation();
    var smooth = a.classList.contains('goto');
    var dlg = a.closest('dialog');
    function run() {
      remember();
      if (location.hash !== '#' + id) history.pushState({ v2: 1, target: id }, '', '#' + id);
      navigate(t, smooth);
    }
    if (dlg && typeof closeDrawer === 'function') closeDrawer(dlg, run); else run();
  }, true);
  function fromLocation() {
    var st = history.state, id = decodeURIComponent(location.hash.slice(1));
    var t = id && document.getElementById(id);
    if (st && st.v2 && typeof st.y === 'number' && st.page) {
      show(st.page);
      restoreTabs(st.tabs);
      instant(st.y); rail();
    } else if (t) navigate(t, false);
    else { show('home'); rail(); }
  }
  window.addEventListener('popstate', fromLocation);
  // A hash typed into the address bar fires hashchange (and popstate, which fromLocation already handled).
  var lastHref = location.href;
  window.addEventListener('hashchange', function () { if (location.href !== lastHref && !history.state) fromLocation(); lastHref = location.href; });
  window.addEventListener('popstate', function () { lastHref = location.href; });
  fromLocation();
  // Web fonts can change line heights after the first placement; place the target again if the reader has not scrolled.
  if (document.fonts && document.fonts.ready && location.hash) {
    var y0 = window.scrollY;
    document.fonts.ready.then(function () {
      if (Math.abs(window.scrollY - y0) > 2) return;
      var t = document.getElementById(decodeURIComponent(location.hash.slice(1)));
      if (t && !(history.state && typeof history.state.y === 'number')) instant(targetY(t));
    });
  }
})();
</script>
"""


def esc(s):
    return html.escape(s, quote=True)


def plain(h):
    return html.unescape(re.sub(r"<[^>]+>", "", h)).strip()


TIERS = {}
CONTENT = {}  # uid -> content_<uid>.json


def content(uid, part, key):
    return CONTENT.get(uid, {}).get(part, {}).get(key)


FOLD_IC = '<span class="fold-ic" aria-hidden="true"></span>'


def fold_head(body_id, inner, icon=True):
    """A heading's content as a button that shows or hides body_id."""
    return '<button type="button" class="fold" aria-expanded="false" aria-controls="%s">%s%s</button>' % (
        body_id, inner, FOLD_IC if icon else "")


def concise(uid, key, prefix):
    """A collapsed one-to-three-sentence summary and its toggle, for a reading row (prefix 'm') or a card ('c')."""
    text = content(uid, "concise", key)
    if not text:
        return "", ""
    # Summaries are always shown, with no toggle or label (user, 2026-12-12).
    return "", '<p class="isum" id="%s-%s-sum">%s</p>' % (prefix, key, text)


# Abbreviations a sentence cannot end on (case names, citations, courts, rules).
ABBR = {"v", "vs", "U.S", "U.S.C", "S.Ct", "L.Ed", "Cir", "No", "Nos", "p", "pp", "Mr", "Ms", "Mrs", "Dr", "St", "Jr",
        "Sr", "e.g", "i.e", "Inc", "Co", "Corp", "Fed", "Crim", "Civ", "Evid", "R", "P", "Stat", "Ct", "Ann", "Supp",
        "App", "Cal", "Tex", "Ga", "Ky", "Md", "Ala", "Ariz", "Conn", "Fla", "Ill", "La", "Mass", "Mich", "Minn", "Miss",
        "N.J", "N.Y", "N.H", "N.C", "Ohio", "Okla", "Or", "Pa", "Tenn", "Va", "Wash", "Wis", "D.C", "S.D.N.Y", "E.D",
        "W.D", "N.D", "S.D", "Dist", "Super", "Rev", "Art", "Amend", "cl", "ch", "ed", "eds", "et al", "al", "cf",
        "Gen", "Op", "Atty", "Cong", "Sess", "H.R", "S. Rep", "Rep", "approx", "cert", "Jan", "Feb", "Mar", "Apr",
        "Aug", "Sept", "Sep", "Oct", "Nov", "Dec", "Wm", "Geo", "Chas", "Thos", "Bros"}


def sentences(html):
    """Split prose (with <i>/<b> tags) into sentences, without breaking on abbreviations or initials."""
    out, start = [], 0
    for m in re.finditer(r'[.?!](?:</[ib]>)?[”’")]*(?:</[ib]>)?\s+(?=(?:<[ib]>)?[“"‘(]?[A-Z0-9<§])', html):
        before = re.sub(r"<[^>]+>", "", html[start:m.start()])
        word = re.split(r"[\s(“\"]", before)[-1] if before else ""
        if html[m.start()] == "." and (word in ABBR or re.fullmatch(r"[A-Z]", word) or re.fullmatch(r"(?:[A-Z]\.)+[A-Z]", word)
                                       or word.endswith((" v", "U.S"))):
            continue
        if html.count("<i>", start, m.end()) != html.count("</i>", start, m.end()):
            continue
        if re.fullmatch(r"\s*<b>(?:(?!</b>).)*</b>[.:]?\s*", html[start:m.end()]):  # a bold sub-label stays with its sentence
            continue
        out.append(html[start:m.end()].strip())
        start = m.end()
    out.append(html[start:].strip())
    return [x for x in out if x]


def prose(html, cls="", min_items=2):
    """A block of prose: a paragraph if short, otherwise a bullet list with one sentence per bullet."""
    parts = sentences(html)
    c = (' class="%s"' % cls) if cls else ""
    if len(parts) < min_items:
        return "<p%s>%s</p>" % (c, html)
    lab = re.compile(r"^<b>((?:(?!</b>).)*)</b>[.:]?\s*")
    if lab.match(parts[0]) or sum(1 for x in parts if lab.match(x)) >= 2:
        # Bold sub-labels become headings, each with its own points nested beneath.
        groups, cur = [], None
        for x in parts:
            m = lab.match(x)
            if m or cur is None:
                cur = [m.group(1).rstrip(".:") if m else "", []]
                groups.append(cur)
                x = x[m.end():] if m else x
            if x.strip():
                cur[1].append(x)
        items = []
        for head, pts in groups:
            inner = '<ul class="bul">%s</ul>' % "".join("<li>%s</li>" % x for x in pts) if pts else ""
            items.append('<li class="bul-group">%s%s</li>' % (('<span class="bul-h">%s</span>' % head) if head else "", inner))
        return '<ul class="bul bul-groups%s">%s</ul>' % ((" " + cls) if cls else "", "".join(items))
    return '<ul class="bul%s">%s</ul>' % ((" " + cls) if cls else "", "".join("<li>%s</li>" % x for x in parts))


def src_line(src):
    return '<p class="osrc">Sources: %s</p>' % esc(src)
TIER_LABEL = {"main": "Main case", "discussed": "Mentioned in class", "none": "Not discussed in class"}
TIER_RANK = {"main": 0, "discussed": 1, "none": 2}
KIND_LABEL = {"Case": "Case", "Rule or document": "On the books", "Commentary": "Commentary", "Lecture": "Class notes",
              "Problem set": "Problems"}


def tier_tag(key_or_keys):
    """Tag for one card, or the best tier among several (a note that names several cases)."""
    keys = [key_or_keys] if isinstance(key_or_keys, str) else key_or_keys
    rows = [TIERS[k] for k in keys if k in TIERS]
    if not rows:
        return ""
    best = min(rows, key=lambda r: TIER_RANK[r["tier"]])
    why = "; ".join("%s: %s" % (r["name"], r["why"]) for r in rows) if len(rows) > 1 else best["why"]
    return '<span class="ctier ctier-%s" title="%s">%s</span>' % (best["tier"], esc(why), TIER_LABEL[best["tier"]])


def parse_code(heading):
    """'C.4a Reasonable doubt' -> ('C.4.a', 'Reasonable doubt'); 'Introduction' -> ('', 'Introduction')."""
    m = re.match(r"^([A-Z])(?:\.(\d+)([a-z])?)?\.?\s+(.*)$", heading)
    if not m:
        return "", heading
    parts = [p for p in m.group(1, 2, 3) if p]
    return ".".join(parts), m.group(4)


def code_label(code):
    """Show only the last level, as the tables of contents do: 'A.', '1.', 'a.'."""
    return code.split(".")[-1] + "." if code else ""


def anchor(uid, kind, code):
    # A unit with no lettered sections (Introduction, Unit 8) gets "-all" so its node does not reuse the panel id.
    return "%s-%s-%s" % (uid, kind, code.replace(".", "-") if code else "all")


def reading_li(u, it, cards_by_item, named_by):
    """A reading in the outline: one compact row. Keeps the .mitem shape the drawer script needs."""
    key, kind = it["key"], it["kind"]
    tags = '<span class="tier-tag">Skim</span>' if it.get("skim") else ""
    if kind == "Case":
        tags += tier_tag(key)
    elif named_by.get(key):
        tags += tier_tag(named_by[key])
    uid = u["id"]
    brief, short, note = content(uid, "briefs", key), content(uid, "shorts", key), content(uid, "notes", key)
    tier = TIERS.get(key, {}).get("tier") if kind == "Case" else None
    if kind == "Case" and brief:
        detail = ('<section class="dbrief"><h4>%s</h4><dl class="brief-list">\n%s\n</dl>%s</section>' % (
            it["title"], "\n".join('<div><dt>%s</dt><dd>%s</dd></div>' % (f, prose(brief[f])) for f in FIELDS),
            src_line(brief["source"])))
    elif kind == "Case" and short:
        detail = ('<section class="dbrief"><h4>%s</h4>%s%s</section>' % (
                      it["title"], prose(short["summary"], "dbrief-short"), src_line(short["source"])))
    elif uid in CONTENT and content(uid, "concise", key) and not note and (
            tier == "none" or (kind != "Case" and named_by.get(key))):
        # Not discussed in class: the drawer repeats the reading's short summary.
        detail = '<section class="dbrief"><h4>%s</h4><p class="dbrief-short">%s</p>%s</section>' % (
            it["title"], content(uid, "concise", key), src_line(re.sub(r"<[^>]+>", "", it["src"])))
    elif kind == "Case" and uid in CONTENT and tier == "none":
        detail = ('<section class="dbrief"><h4>%s</h4><p class="placeholder">Not discussed in class.'
                  '</p></section>' % it["title"])
    elif kind == "Case":
        detail = ('<section class="dbrief"><h4>%s</h4><dl class="brief-list">\n%s\n</dl></section>' % (
            it["title"], "\n".join('<div><dt>%s</dt><dd class="tbw">To be written.</dd></div>' % f for f in FIELDS)))
    elif note:
        detail = '<section class="dbrief"><h4>%s</h4>%s%s</section>' % (
            it["title"], prose(note["summary"], "dbrief-short"), src_line(note["source"]))
    elif uid in CONTENT and named_by.get(key) and all(TIERS.get(k, {}).get("tier") == "none" for k in named_by[key]):
        detail = ('<section class="dbrief"><h4>%s</h4><p class="placeholder">Not discussed in class.</p></section>' % it["title"])
    else:
        detail = TBW
    goto = ('<a class="goto" href="#c-%s">Synthesis</a>' % key) if key in cards_by_item else ""
    aliases = plain(it["title"]) if kind == "Case" else ""
    sum_btn, sum_p = concise(uid, key, "m")
    return f"""                <li class="mitem" id="m-{key}" data-key="{key}" data-unit="{u['id']}" data-kind="{esc(kind)}" data-aliases="{esc(aliases)}" data-local="">
                  <div class="mitem-head"><span class="okind">{KIND_LABEL.get(kind, kind)}</span><span class="mitem-title">{it['title']}</span>{tags}<span class="mitem-meta">{it['meta']}</span></div>{sum_p}
                  <div class="mitem-foot"><span class="mitem-src">{it['src']}</span><span class="mitem-actions">{sum_btn}<button type="button" class="open-detail">Details</button>{goto}</span></div>
                  <template class="mdetail">
{detail}
                  </template>
                </li>"""


def build_tree(u):
    """Nest the unit's manifest sections by their codes, adding the parent sections named in PARENT."""
    uid = u["id"]
    root = {"children": [], "code": None}
    nodes = {}
    for i, s in enumerate(u["sections"]):
        code, title = parse_code(s["heading"])
        title = TITLE.get((uid, code), title[:1].upper() + title[1:])
        parts = code.split(".") if code else []
        parent = root
        for depth in range(1, len(parts)):
            pcode = ".".join(parts[:depth])
            if pcode not in nodes:
                nodes[pcode] = {"code": pcode, "title": PARENT[(uid, pcode)], "section": None, "children": []}
                parent["children"].append(nodes[pcode])
            parent = nodes[pcode]
        node = {"code": code, "title": title, "section": s, "line": "%s-l%d" % (uid, i + 1), "children": []}
        nodes[code or "_"] = node
        parent["children"].append(node)
    return root["children"]


def section_cards(uid, s):
    """A leaf section's case cards: discussed cards in a chain, undiscussed ones folded away."""
    cards, folded = [], []
    for c in s["cards"]:
        (folded if TIERS.get(c["key"], {}).get("tier") == "none" else cards).append(card_li(c, s, uid))
    chain = ('            <ol class="chain">\n' + "\n".join(cards) + "\n            </ol>") if cards else ""
    if folded:
        chain += (f"""
            <details class="cfold">
              <summary>Not discussed in class ({len(folded)})</summary>
              <ol class="chain">
""" + "\n".join(folded) + """
              </ol>
            </details>""")
    return chain


def outline_node(u, node, cards_by_item, named_by, depth=0):
    """One syllabus section. A leaf section (it has readings) gets its own Overview and Synthesis tabs; a parent
    section shows its summary and then its sub-sections."""
    uid = u["id"]
    code = node["code"]
    oid = anchor(uid, "o", code)
    head = ('<span class="osec-code">%s</span>' % code_label(code) if code else "") + esc(node["title"])
    hn = "h3" if depth == 0 else "h4"
    sec = content(uid, "sections", code or "all")
    key_idea = ('<p class="osec-key">%s</p>\n              ' % sec["key"]) if sec and sec.get("key") else ""
    summary = (key_idea + '%s\n              %s' % (prose(sec["summary"], "osec-sum"), src_line(sec["source"]))
               if sec else SUMMARY_TBW)
    if node["section"] and not node["section"]["cards"]:
        # No cases, so nothing to synthesize: the section shows its summary and readings without tabs.
        s = node["section"]
        reads = ('\n              <ol class="oreads">\n' + "\n".join(
            reading_li(u, it, cards_by_item, named_by) for it in s["items"]) + "\n              </ol>") if s["items"] else ""
        inner = "\n              " + summary + reads
    elif node["section"]:
        s = node["section"]
        reads = ('\n              <ol class="oreads">\n' + "\n".join(
            reading_li(u, it, cards_by_item, named_by) for it in s["items"]) + "\n              </ol>") if s["items"] else ""
        label = esc(plain(node["title"]))
        syn_text = ('%s\n              %s' % (prose(sec["synthesis"], "osec-sum"), src_line(sec["synthesis_source"]))
                    if sec and sec.get("synthesis") else
                    '<p class="osec-sum tbw">How the cases connect: to be written.</p>')
        inner = f"""
              <div class="tabs stabs" role="tablist" aria-label="{label}: views">
                <button type="button" role="tab" id="{oid}-tab-o" aria-controls="{oid}-po" aria-selected="true">Overview</button>
                <button type="button" role="tab" id="{oid}-tab-s" aria-controls="{oid}-ps" aria-selected="false" tabindex="-1">Synthesis</button>
              </div>
              <div class="panel spanel" role="tabpanel" id="{oid}-po" aria-labelledby="{oid}-tab-o">
              {summary}{reads}
              </div>
              <div class="panel spanel" role="tabpanel" id="{oid}-ps" aria-labelledby="{oid}-tab-s" hidden>
              {syn_text}
{section_cards(uid, s) if s["cards"] else ""}
              </div>"""
    else:
        inner = "\n              " + summary
    subs = ""
    if node["children"]:
        subs = '\n              <ol class="osub">\n' + "\n".join(
            outline_node(u, c, cards_by_item, named_by, depth + 1) for c in node["children"]) + "\n              </ol>"
    return f"""            <li class="osec" id="{oid}">
              <{hn} class="osec-h">{head}</{hn}>
              <div class="osec-body" id="{oid}-fold">{inner}{subs}
              </div>
            </li>"""


def card_li(c, s, uid):
    """A case card in a section's Synthesis tab: name, tier and its role in the line (the rule is in the brief)."""
    role = content(uid, "roles", c["key"])
    role = '<span class="role role-%s">%s</span>' % (role, role) if role else ""
    # Synthesis cards show their summary open, with no toggle or label.
    text = content(uid, "concise", c["key"])
    sum_html = ('\n                  <p class="isum" id="c-%s-sum">%s</p>' % (c["key"], text)) if text else ""
    via = ""
    if c.get("via"):
        src_title = next(it["title"] for it in s["items"] if it["key"] == c["via"])
        via = '\n                  <p class="ccard-idea"><span class="lbl">Named in</span>%s</p>' % src_title
    return f"""              <li>
                <article class="ccard" id="c-{c['key']}" data-tier="{TIERS.get(c['key'], {}).get('tier', '')}">
                  <div class="ccard-head"><span class="ccard-name">{esc(c['name'])}</span>{tier_tag(c['key'])}{role}</div>{via}{sum_html}
                </article>
              </li>"""


def unit_html(u):
    uid = u["id"]
    tree = build_tree(u)
    cards_by_item = {c["item"] for s in u["sections"] for c in s["cards"] if c["item"]}
    named_by = {}
    for s in u["sections"]:
        for c in s["cards"]:
            if c.get("via"):
                named_by.setdefault(c["via"], []).append(c["key"])

    if tree:
        otree = '          <ol class="otree">\n' + "\n".join(
            outline_node(u, n, cards_by_item, named_by) for n in tree) + "\n          </ol>"
    else:
        otree = '          <p class="placeholder">The syllabus lists no sections or readings for this unit, only its heading.</p>'
    extra = u["lectures"] + u["problems"]
    blocks = [otree]
    if extra:
        xid = uid + "-extra"
        blocks.append('          <div class="oextra" id="%s">\n            <h3 class="oextra-h">%s</h3>\n'
                      '            <div id="%s-fold">\n'
                      '            <ol class="oreads">\n' % (xid, "Class notes and problem sets", xid)
                      + "\n".join(reading_li(u, it, cards_by_item, named_by) for it in extra)
                      + "\n            </ol>\n            </div>\n          </div>")
    # Held-back items (in v1 but not in the syllabus) are not shown on the published page (user, 2026-12-12).
    name = "Introduction" if uid == "intro" else u["num"]
    # A short unit-level summary under the title (user, 2026-12-12), kept in content_course.json.
    cpath = os.path.join(os.path.dirname(os.path.abspath(__file__)), "content_course.json")
    usum = (json.load(open(cpath, encoding="utf-8")).get("unit_summaries", {}).get(uid)
            if os.path.exists(cpath) else None)
    usum_html = ('        <div class="unit-sum">%s</div>\n' % prose(usum)) if usum else ""
    return f"""      <section id="{uid}" class="unit" data-page="{uid}">
        <h2><span class="num">{name}</span>{esc(u['title'])}</h2>
{usum_html}        <div class="unit-body outline" id="{uid}-fold">
{chr(10).join(blocks)}
        </div>
@@PAGER:{uid}@@
      </section>"""


def home_html(m):
    """The landing page: links to the course page and every unit, with one line on what each covers."""
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "content_course.json")
    c = json.load(open(path, encoding="utf-8")) if os.path.exists(path) else {}
    desc = dict((uid, text) for uid, text in c.get("overview", {}).get("units", []))
    rows = ['          <li><a href="#overview"><span class="cu-num">Course</span> Overview</a>'
            '<span class="cu-desc">What the course covers, unit by unit.</span></li>',
            '          <li><a href="#themes"><span class="cu-num">Course</span> Key themes</a>'
            '<span class="cu-desc">The ideas that recur across the units.</span></li>']
    for u in m["units"]:
        label = "Introduction" if u["id"] == "intro" else u["num"]
        rows.append('          <li><a href="#%s"><span class="cu-num">%s</span> %s</a><span class="cu-desc">%s</span></li>'
                    % (u["id"], label, esc(u["title"]), desc.get(u["id"], "")))
    return ('      <section id="home" data-page="home">\n        <h2><span class="num">Contents</span>Pages</h2>\n'
            '        <ol class="course-units home-pages">\n%s\n        </ol>\n@@PAGER:home@@\n      </section>\n' % "\n".join(rows))


def course_html(m):
    """The course-level Overview (what each unit covers) and Key themes, from work/v2/content_course.json."""
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "content_course.json")
    c = json.load(open(path, encoding="utf-8")) if os.path.exists(path) else {}
    titles = {u["id"]: (u.get("label") or ("Unit " + u["id"][1:] if u["id"] != "intro" else "Introduction"), u["title"])
              for u in m["units"]}
    if c.get("overview"):
        o = c["overview"]
        units = "\n".join('          <li><a href="#%s"><span class="cu-num">%s</span> %s</a><span class="cu-desc">%s</span></li>'
                          % (uid, titles[uid][0], esc(titles[uid][1]), text) for uid, text in o["units"])
        ov = ('        <div class="course-body">\n        <p class="course-lead">%s</p>\n        <ol class="course-units">\n%s\n'
              '        </ol>\n        %s\n        </div>' % (o["lead"], units, src_line(o["source"])))
    else:
        ov = '        <p class="placeholder">To be written.</p>'
    if c.get("themes"):
        th = "\n".join('          <li><h3>%s</h3>%s%s</li>' % (esc(t["title"]), prose(t["text"]), src_line(t["source"]))
                       for t in c["themes"])
        th = '        <ol class="themes">\n%s\n        </ol>' % th
    else:
        th = '        <p class="placeholder">To be written.</p>'
    return ('      <section id="overview" data-page="overview">\n        <h2><span class="num">Overview</span>What the course covers</h2>\n%s\n'
            '@@PAGER:overview@@\n      </section>\n      <section id="themes" data-page="themes">\n        <h2><span class="num">Key themes</span>Ideas that recur '
            'across the units</h2>\n%s\n@@PAGER:themes@@\n      </section>\n' % (ov, th))


def main(page, manifest, dest):
    s = open(page, encoding="utf-8").read()
    m = json.load(open(manifest, encoding="utf-8"))
    tiers_path = os.path.join(os.path.dirname(os.path.abspath(manifest)), "tiers.json")
    if os.path.exists(tiers_path):
        TIERS.update(json.load(open(tiers_path, encoding="utf-8")))
    for u in m["units"]:
        cpath = os.path.join(os.path.dirname(os.path.abspath(manifest)), "content_%s.json" % u["id"])
        if os.path.exists(cpath):
            CONTENT[u["id"]] = json.load(open(cpath, encoding="utf-8"))
    head = s[:s.index('<div class="layout">')]
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import hierarchy_screen
    head = head.replace("</style>", CSS + hierarchy_screen.CSS + "</style>", 1)
    # v1's switch markup, re-pointed: two views of the guide, the page (current) and the print version.
    vs_a, vs_b = head.index("  <!-- vswitch -->\n"), head.index("  <!-- /vswitch -->\n")
    vs = head[vs_a:vs_b]
    vs = vs.replace('<a href="course-concepts.html" aria-current="page">1 · Original</a><a href="v2/course-concepts.html">2 · New</a>',
                    '<a href="course-concepts.html" aria-current="page">Page</a><a href="print.html">Print</a>')
    vs = vs.replace('aria-label="Version"><span class="vs-label">Version</span>', 'aria-label="View"><span class="vs-label">View</span>')
    assert 'aria-current="page">Page</a>' in vs and 'vs-label">View<' in vs
    head = head[:vs_a] + vs + head[vs_b:]
    head = re.sub(r'<div class="mast-controls">.*?</div>\n',
                  '<p class="v2-note">Organized like the syllabus tables of contents.</p>\n', head, count=1, flags=re.S)
    nav = s[s.index('<div class="layout">'):s.index("<main>")]
    # The small header sits at the top of the sidebar (hidden on the landing page, which has the full one).
    nav = nav.replace('<nav class="toc" aria-label="Contents">\n', '<nav class="toc" aria-label="Contents">\n'
                      '      <header class="mini-mast"><a href="#home">Criminal Adjudication</a>'
                      '<span>Columbia Law · Fall 2026</span></header>\n', 1)
    assert 'class="mini-mast"' in nav
    # The rail gets a link to the landing page.
    nav = nav.replace('<ol>\n        <li><a href="#overview">', '<ol>\n        <li><a href="#home"><span class="n">—</span><span>Home</span></a></li>\n'
                      '        <li><a href="#overview">', 1)
    assert 'href="#home"' in nav
    tail = s[s.index("    </main>"):]
    # A link to a card inside a closed "Not discussed in class" fold opens the fold before scrolling.
    open_tab = "if (panel && panel.hidden) document.querySelector('[aria-controls=\"' + panel.id + '\"]').click();"
    assert tail.count(open_tab) == 1
    old_upd = ("    var line = window.innerHeight * 0.3, id = sections[0].id;\n"
               "    sections.forEach(function (s) { if (s.getBoundingClientRect().top <= line) id = s.id; });\n")
    assert tail.count(old_upd) == 1
    tail = tail.replace(old_upd, "    var shown = sections.filter(function (s) { return !s.hidden; });\n"
                        "    if (!shown.length) return;\n"
                        "    var line = window.innerHeight * 0.3, id = shown[0].id;\n"
                        "    shown.forEach(function (s) { if (s.getBoundingClientRect().top <= line) id = s.id; });\n")
    tail = tail.replace("  update();\n})();", "  update();\n  window.v2RailUpdate = update;\n})();", 1)
    tail = tail.replace(open_tab, open_tab + "\n    var fold = t.closest('details'); if (fold && !fold.open) fold.open = true;")
    # v2 readings without a case card have no Synthesis link; the drawer hides its link instead of failing.
    old_goto = ("    $('drawer-goto').setAttribute('href', li.querySelector('a.goto').getAttribute('href'));\n"
                "    $('drawer-goto').textContent = li.querySelector('a.goto').textContent;\n")
    assert tail.count(old_goto) == 1
    tail = tail.replace(old_goto, "    var g = li.querySelector('a.goto');\n    $('drawer-goto').hidden = !g;\n"
                        "    if (g) { $('drawer-goto').setAttribute('href', g.getAttribute('href')); "
                        "$('drawer-goto').textContent = g.textContent; }\n")
    course = home_html(m) + course_html(m)
    body = "\n\n".join(unit_html(u) for u in m["units"])
    pages = [("home", "home", "Home"), ("overview", "overview", "Overview"), ("themes", "themes", "Key themes")] + [
        (u["id"], u["id"], ("Introduction" if u["id"] == "intro" else u["num"]) + ": " + u["title"]) for u in m["units"]]
    for i, (pid, _, _) in enumerate(pages):
        prev_ = ('<a class="pg-prev" href="#%s"><span class="pg-dir">Previous</span>%s</a>' % (pages[i - 1][1], esc(pages[i - 1][2]))
                 if i else "<span></span>")
        next_ = ('<a class="pg-next" href="#%s"><span class="pg-dir">Next</span>%s</a>' % (pages[i + 1][1], esc(pages[i + 1][2]))
                 if i + 1 < len(pages) else "<span></span>")
        pager = '        <nav class="pager" aria-label="Pages">%s%s</nav>' % (prev_, next_)
        key = "@@PAGER:%s@@" % pid
        if key in course:
            course = course.replace(key, pager)
        else:
            assert body.count(key) == 1, key
            body = body.replace(key, pager)
    footer = "\n      <footer>Organized like the Fall 2026 syllabus tables of contents.</footer>\n"
    assert tail.count("</body>") == 1
    tail = tail.replace("</body>", FOLD_JS + hierarchy_screen.JS + "</body>")
    out = head + nav + "<main>\n" + course + "\n" + body + footer + tail
    # v1 footer line sits just before </main> in the tail; drop it so only the v2 footer remains.
    out = re.sub(r"\n\s*<footer>Compiled from.*?</footer>", "", out, count=1, flags=re.S)
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    open(dest, "w", encoding="utf-8").write(out)
    print("wrote", dest, len(out), "bytes")
    # The printer-friendly page is made from the finished v2 page, next to it.
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import build_print
    build_print.make(dest, os.path.join(os.path.dirname(dest), "print.html"))


if __name__ == "__main__":
    main(*sys.argv[1:4])
