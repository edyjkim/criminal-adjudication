"""Build the v2 skeleton page from work/v2/manifest.json, reusing v1's styles, contents rail, drawer and scripts.

Model (mirrors the syllabus tables of contents):
  Unit
    A. Section                       Overview tab (principles summary, readings) | Synthesis tab (case cards)
      1. Sub-section                 (same; a parent section shows its own summary, then its sub-sections)
        a. Sub-sub-section
Each leaf section (one with readings) has two tabs: Overview (its principles summary and readings) and Synthesis (its
case cards). Units, sections and the class-notes box collapse from their headings and start collapsed. Class notes, problem sets and held-back items close each
unit. Text is a placeholder unless a unit has
work/v2/content_<uid>.json (sections, briefs, shorts, notes, rules); the older drafts (overview_*.json,
summary_*.json, card_rules.json) stay on disk but are not used.

Usage: python3 -I work/v2/build_skeleton.py course-concepts.html work/v2/manifest.json v2/course-concepts.html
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
details.held { border: 1px dashed var(--rule); border-radius: var(--radius); padding: var(--s-md) var(--s-lg); }
details.held summary { cursor: pointer; font-family: var(--mono); font-size: var(--s-xs); letter-spacing: 0.08em; text-transform: uppercase; color: var(--muted); }
details.held summary:hover { color: var(--fg); }
details.held summary:focus-visible { outline: 2px solid var(--fg); outline-offset: 2px; }
details.held p { margin: var(--s-sm) 0 0; font-size: var(--s-xs); color: var(--muted); }
details.held ul { margin: var(--s-sm) 0 0; padding-left: 1.1rem; display: grid; gap: 0.3rem; font-size: var(--s-sm); }
details.held .src { font-family: var(--mono); font-size: var(--s-xs); color: var(--muted); }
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
#overview, #themes { display: block; }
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
  document.addEventListener('click', function (e) {
    var a = e.target.closest('a[href^="#"]');
    if (!a) return;
    var t = document.getElementById(decodeURIComponent(a.getAttribute('href').slice(1)));
    if (t) reveal(t);
  }, true);
  function fromHash() {
    var t = location.hash && document.getElementById(decodeURIComponent(location.hash.slice(1)));
    if (t) reveal(t);
  }
  window.addEventListener('hashchange', fromHash);
  fromHash();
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
    sid = "%s-%s-sum" % (prefix, key)
    toggle = ('<button type="button" class="fold sumtoggle" aria-expanded="false" aria-controls="%s">Summary%s</button>'
              % (sid, FOLD_IC))
    return toggle, '<p class="isum fold-body" id="%s" hidden>%s</p>' % (sid, text)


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
            it["title"], "\n".join('<div><dt>%s</dt><dd>%s</dd></div>' % (f, brief[f]) for f in FIELDS),
            src_line(brief["source"])))
    elif kind == "Case" and short:
        detail = ('<section class="dbrief"><h4>%s</h4><p class="dbrief-short">%s</p>%s</section>' % (
                      it["title"], short["summary"], src_line(short["source"])))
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
        detail = '<section class="dbrief"><h4>%s</h4><p class="dbrief-short">%s</p>%s</section>' % (
            it["title"], note["summary"], src_line(note["source"]))
    elif uid in CONTENT and named_by.get(key) and all(TIERS.get(k, {}).get("tier") == "none" for k in named_by[key]):
        detail = ('<section class="dbrief"><h4>%s</h4><p class="placeholder">Not discussed in class.</p></section>' % it["title"])
    else:
        detail = TBW
    goto = ('<a class="goto" href="#c-%s">Synthesis</a>' % key) if key in cards_by_item else ""
    aliases = plain(it["title"]) if kind == "Case" else ""
    sum_btn, sum_p = concise(uid, key, "m")
    return f"""                <li class="mitem" id="m-{key}" data-key="{key}" data-unit="{u['id']}" data-kind="{esc(kind)}" data-aliases="{esc(aliases)}" data-local="">
                  <div class="mitem-head"><span class="okind">{KIND_LABEL.get(kind, kind)}</span><span class="mitem-title">{it['title']}</span>{tags}<span class="mitem-meta">{it['meta']}</span></div>
                  <div class="mitem-foot"><span class="mitem-src">{it['src']}</span><span class="mitem-actions">{sum_btn}<button type="button" class="open-detail">Details</button>{goto}</span></div>{sum_p}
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
    summary = ('<p class="osec-sum">%s</p>\n              %s' % (sec["summary"], src_line(sec["source"]))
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
        syn_text = ('<p class="osec-sum">%s</p>\n              %s' % (sec["synthesis"], src_line(sec["synthesis_source"]))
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
              <{hn} class="osec-h">{fold_head(oid + '-fold', head)}</{hn}>
              <div class="osec-body fold-body" id="{oid}-fold" hidden>{inner}{subs}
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
                      '            <div class="fold-body" id="%s-fold" hidden>\n'
                      '            <ol class="oreads">\n' % (xid, fold_head(xid + "-fold", "Class notes and problem sets"), xid)
                      + "\n".join(reading_li(u, it, cards_by_item, named_by) for it in extra)
                      + "\n            </ol>\n            </div>\n          </div>")
    if u["held"]:
        held = "\n".join('<li>%s <span class="src">%s</span></li>' % (h["title"], h["src"]) for h in u["held"])
        blocks.append(f"""          <details class="held">
            <summary>Held back from v2 ({len(u['held'])})</summary>
            <p>In v1 but not named in the syllabus. Listed with v1's source line so you can decide whether to bring any back.</p>
            <ul>
{held}
            </ul>
          </details>""")
    name = "Introduction" if uid == "intro" else u["num"]
    return f"""      <section id="{uid}" class="unit">
        <h2>{fold_head(uid + '-fold', '<span class="num">' + name + '</span><span class="fold-t">' + esc(u['title']) + FOLD_IC + '</span>', icon=False)}</h2>
        <div class="unit-body fold-body outline" id="{uid}-fold" hidden>
{chr(10).join(blocks)}
        </div>
      </section>"""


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
        th = "\n".join('          <li><h3>%s</h3><p>%s</p>%s</li>' % (esc(t["title"]), t["text"], src_line(t["source"]))
                       for t in c["themes"])
        th = '        <ol class="themes">\n%s\n        </ol>' % th
    else:
        th = '        <p class="placeholder">To be written.</p>'
    return ('      <section id="overview">\n        <h2><span class="num">Overview</span>What the course covers</h2>\n%s\n'
            '      </section>\n      <section id="themes">\n        <h2><span class="num">Key themes</span>Ideas that recur '
            'across the units</h2>\n%s\n      </section>\n' % (ov, th))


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
    head = head.replace("</style>", CSS + "</style>", 1)
    head = re.sub(r'<div class="mast-controls">.*?</div>\n',
                  '<p class="v2-note">Organized like the syllabus tables of contents.</p>\n', head, count=1, flags=re.S)
    nav = s[s.index('<div class="layout">'):s.index("<main>")]
    tail = s[s.index("    </main>"):]
    # A link to a card inside a closed "Not discussed in class" fold opens the fold before scrolling.
    open_tab = "if (panel && panel.hidden) document.querySelector('[aria-controls=\"' + panel.id + '\"]').click();"
    assert tail.count(open_tab) == 1
    tail = tail.replace(open_tab, open_tab + "\n    var fold = t.closest('details'); if (fold && !fold.open) fold.open = true;")
    # v2 readings without a case card have no Synthesis link; the drawer hides its link instead of failing.
    old_goto = ("    $('drawer-goto').setAttribute('href', li.querySelector('a.goto').getAttribute('href'));\n"
                "    $('drawer-goto').textContent = li.querySelector('a.goto').textContent;\n")
    assert tail.count(old_goto) == 1
    tail = tail.replace(old_goto, "    var g = li.querySelector('a.goto');\n    $('drawer-goto').hidden = !g;\n"
                        "    if (g) { $('drawer-goto').setAttribute('href', g.getAttribute('href')); "
                        "$('drawer-goto').textContent = g.textContent; }\n")
    course = course_html(m)
    body = "\n\n".join(unit_html(u) for u in m["units"])
    footer = "\n      <footer>v2 skeleton built from the Fall 2026 syllabus tables of contents.</footer>\n"
    assert tail.count("</body>") == 1
    tail = tail.replace("</body>", FOLD_JS + "</body>")
    out = head + nav + "<main>\n" + course + "\n" + body + footer + tail
    # v1 footer line sits just before </main> in the tail; drop it so only the v2 footer remains.
    out = re.sub(r"\n\s*<footer>Compiled from.*?</footer>", "", out, count=1, flags=re.S)
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    open(dest, "w", encoding="utf-8").write(out)
    print("wrote", dest, len(out), "bytes")


if __name__ == "__main__":
    main(*sys.argv[1:4])
