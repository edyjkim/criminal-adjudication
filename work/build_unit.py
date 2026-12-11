# usage: python build_unit.py page.html UID data.py
# data.py defines: B (briefs), ITEMS (groups -> list of items), optional REFS, OVERVIEW (html)
import sys, re, importlib.util
html_p, uid, data_p = sys.argv[1], sys.argv[2], sys.argv[3]
FIELDS = ["Citation and court", "Facts", "Procedural posture", "Issue", "Arguments of the parties",
          "Rule", "Holding", "Reasoning", "Disposition", "Remedy", "Separate opinions", "Subsequent history"]
spec = importlib.util.spec_from_file_location("d", data_p); d = importlib.util.module_from_spec(spec)
d.FIELDS = FIELDS
spec.loader.exec_module(d)
bad = [k for k, b in d.B.items() if len(b["f"]) != 12]
assert not bad, bad
REFS = getattr(d, "REFS", {})
GROUPS = [("courts","From the courts","Case"),("books","On the books","Rule or document"),
          ("commentary","Commentary","Commentary"),("lectures","Lectures","Lecture"),("problems","Problems and hypos","Problem set")]
def slug(s): return re.sub(r"[^a-z0-9]+", "-", re.sub(r"<[^>]+>", "", s).lower()).strip("-")
def brief_html(k):
    b = d.B[k]
    rows = "\n".join(f'<div><dt>{n}</dt><dd>{v}</dd></div>' for n, v in zip(FIELDS, b["f"]))
    return f'<section class="dbrief"><h4>{b["name"]}</h4><p class="dbasis">{b["basis"]}</p><dl class="brief-list">\n{rows}\n</dl></section>'
keys_seen = set()
def card(it, kind):
    if "briefs" in it:
        det = "\n".join(brief_html(k) for k in it["briefs"]) if it["briefs"] else f'<p class="dbasis">{it.get("missing","No brief.")}</p>'
        det += it.get("html", "")
    else:
        det = it["html"].strip()
        det += "\n".join(brief_html(k) for k in it.get("briefs_after", []))
    key, g, l = (it["k"], it.get("g",""), it.get("l","")) if "k" in it else REFS.get(it["t"], (slug(it["t"]), "", ""))
    key = f"{uid}-{key}" if key in keys_seen else key
    assert key not in keys_seen, key; keys_seen.add(key)
    body = f'<p>{it["s"]}</p>' if it.get("s") else f'<p class="mitem-missing">{it["missing"]}</p>'
    return f'''                <li class="mitem" id="m-{key}" data-key="{key}" data-unit="{uid}" data-kind="{kind}" data-aliases="{g}" data-local="{l}">
                  <div class="mitem-head"><span class="mitem-title">{it["t"]}</span><span class="mitem-meta">{it["m"]}</span></div>
                  {body}
                  <div class="mitem-foot"><span class="mitem-src">{it["src"]}</span><span class="mitem-actions"><button type="button" class="open-detail">Details</button><a class="goto" href="#{it["line"]}">Synthesis</a></span></div>
                  <template class="mdetail">
{det}
                  </template>
                </li>'''
out = ['          <div class="materials">',
       '            <p class="mnote">Listed in packet order. <b>Details</b> opens a side drawer: a full 12-part brief for cases, and the full content for other items. <b>Synthesis</b> jumps to the case\'s card on its doctrinal line; <b>Related line</b> marks items that have no card of their own.</p>']
for key, label, kind in GROUPS:
    items = d.ITEMS.get(key, [])
    if not items:
        out.append(f'            <div class="mgroup">\n              <h3 class="mlabel">{label}</h3>\n              <p class="placeholder">None assigned.</p>\n            </div>'); continue
    cnt = f'{len(items)} sets' if key == "problems" else str(len(items))
    out.append(f'            <div class="mgroup">\n              <h3 class="mlabel">{label} <span class="mcount">{cnt}</span></h3>\n              <ol class="mlist">')
    out += [card(it, kind) for it in items]
    out.append('              </ol>\n            </div>')
out.append('          </div>')
frag = "\n".join(out)
h = open(html_p, encoding="utf8").read()
pat = re.compile(r'(<div class="panel" role="tabpanel" id="' + uid + r'-m"[^>]*>\n)(.*?)(\n        </div>\n        <div class="panel" role="tabpanel" id="' + uid + r'-s")', re.S)
h, n = pat.subn(lambda m: m.group(1) + frag + m.group(3), h); assert n == 1, "materials panel"
ov = getattr(d, "OVERVIEW", None)
if ov:
    pat2 = re.compile(r'(<div class="panel" role="tabpanel" id="' + uid + r'-o"[^>]*>\n)(.*?)(\n        </div>\n        <div class="panel" role="tabpanel" id="' + uid + r'-m")', re.S)
    h, n = pat2.subn(lambda m: m.group(1) + '          <div class="overview">\n' + ov.strip() + '\n          </div>' + m.group(3), h); assert n == 1, "overview panel"

# SYN_ADD: insert synthesis cards for cases that lack one. (line_id, after_name or None, name, year, role, rule, idea)
for line_id, after, name, year, role, rule, idea in getattr(d, "SYN_ADD", []):
    if f'<span class="ccard-name">{name}</span>' in h: continue
    card_html = f"""              <li>
                <article class="ccard">
                  <div class="ccard-head"><span class="ccard-name">{name}</span><span class="ccard-year">{year}</span><span class="role role-{role}">{role}</span></div>
                  <p class="ccard-rule">{rule}</p>
                  <p class="ccard-idea"><span class="lbl">Key idea</span>{idea}</p>
                </article>
              </li>
"""
    s0 = h.index(f'<div class="dline" id="{line_id}">'); e0 = h.index('</ol>', s0)
    pos = e0
    if after:
        a = h.find(f'<span class="ccard-name">{after}</span>', s0, e0)
        assert a > 0, (line_id, after)
        pos = h.index('</li>', a) + len('</li>\n')
    else:
        pos = h.rfind('\n', s0, e0) + 1
    h = h[:pos] + card_html + h[pos:]
open(html_p, "w", encoding="utf8").write(h)
print(uid, "ok", sum(len(v) for v in d.ITEMS.values()), "items;", len(d.B), "briefs")
