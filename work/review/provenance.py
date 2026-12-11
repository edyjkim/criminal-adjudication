"""Provenance check: every quote, citation, number and proper noun written on the page is looked up
in the course materials (packets, extra materials, syllabus, class notes).

Usage: python -I provenance.py PAGE OCR_DIR OLDTXT_DIR OUT_JSON
"""
import sys, re, os, json, html, collections
sys.stdout.reconfigure(encoding="utf8")
page, ocrdir, olddir, out = sys.argv[1:5]

def norm(s):
    s = html.unescape(s)
    s = s.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    s = re.sub(r"(\w)-\s*\n\s*(\w)", r"\1\2", s)          # hyphenated line breaks
    s = s.replace("–", "-").replace("—", "-").replace("§", " sect ")
    s = s.lower().replace("'", "")
    return " " + re.sub(r"[^a-z0-9]+", " ", s).strip() + " "

# ---------- sources ----------
PACK = {"intro": ["Unit 1-4 Introduction"], "u1": ["Unit 1 2026"], "u2": ["Unit 2 2026"], "u3": ["Unit 3 2026"],
        "u4": ["Unit 4 A&B", "Unit 4 C&D&E"], "u5": ["Unit 5 2026"], "u6": ["Unit 6 2026"],
        "u7": ["Unit 7 and 8"], "u8": ["Unit 7 and 8"], "u9": ["Unit 9 HABEAS"]}
files = [(os.path.join(ocrdir, f), f) for f in os.listdir(ocrdir)] + \
        [(os.path.join(olddir, f), f) for f in os.listdir(olddir)]
src = collections.defaultdict(str)          # category -> normalized text
for path, name in files:
    t = norm(open(path, encoding="utf8", errors="ignore").read())
    if "Outline" in name or "outline" in name:
        src["outline"] += t
    elif name.startswith("class notes"):
        src["class"] += t
    elif any(k in name for k in ("TABLE OF CONTENTS",)):
        src["syllabus"] += t
    else:
        hit = [u for u, keys in PACK.items() if any(k in name for k in keys)]
        for u in hit: src["pack_" + u] += t
        if not hit: src["extra"] += t
allpack = "".join(v for k, v in src.items() if k.startswith("pack_"))

def where(tok, unit):
    """Return the best source category containing tok, or None."""
    if tok in src.get("pack_" + unit, ""): return "packet"
    if tok in src["class"]: return "class notes"
    if tok in src["extra"] or tok in src["syllabus"]: return "extra materials"
    if tok in allpack: return "other unit's packet"
    if tok in src["outline"]: return "prior-student outline only"
    return None

# ---------- page content ----------
H = open(page, encoding="utf8").read()
def text(s): return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", s))).strip()

records = []   # (unit, item_key, item_title, field, text)
for m in re.finditer(r'<li class="mitem"([^>]*)>(.*?)<template class="mdetail">(.*?)</template>', H, re.S):
    a = dict(re.findall(r'data-([\w-]+)="([^"]*)"', m.group(1)))
    unit, key = a["unit"], a["key"]
    title = text((re.search(r'class="mitem-title">(.*?)</span>', m.group(2), re.S) or [0, ""])[1])
    summ = text("".join(re.findall(r"<p>(.*?)</p>", m.group(2), re.S)))
    records.append((unit, key, title, "Summary", summ))
    det = m.group(3)
    briefs = re.findall(r'<section class="dbrief">(.*?)</section>', det, re.S)
    if briefs:
        for b in briefs:
            bname = text((re.search(r"<h4>(.*?)</h4>", b, re.S) or [0, ""])[1])
            basis = text((re.search(r'class="dbasis">(.*?)</p>', b, re.S) or [0, ""])[1])
            records.append((unit, key, bname, "Basis note", basis))
            for dt, dd in re.findall(r"<dt>(.*?)</dt><dd>(.*?)</dd>", b, re.S):
                records.append((unit, key, bname, text(dt), text(dd)))
        rest = re.sub(r'<section class="dbrief">.*?</section>', "", det, flags=re.S)
    else:
        rest = det
    if text(rest):
        records.append((unit, key, title, "Detail", text(rest)))
# synthesis cards and overviews
for sec in re.finditer(r'<section id="(\w+)" class="unit">(.*?)(?=<section id="\w+" class="unit"|</main>)', H, re.S):
    unit, body = sec.group(1), sec.group(2)
    for c in re.finditer(r'<article class="ccard"[^>]*>(.*?)</article>', body, re.S):
        name = text((re.search(r'class="ccard-name">(.*?)</span>', c.group(1), re.S) or [0, ""])[1])
        for cls in ("ccard-rule", "ccard-idea"):
            t = re.search(r'class="%s">(.*?)</p>' % cls, c.group(1), re.S)
            if t: records.append((unit, "card", name, "Synthesis card", text(t.group(1)).replace("Key idea", "", 1)))
    ov = re.search(r'<div class="overview">(.*?)</div>\s*</div>', body, re.S)
    if ov: records.append((unit, "overview", "Overview", "Overview", text(ov.group(1))))

# ---------- claims ----------
STOP = set("""the a an and or of to in on for by with at from as is are was were be been this that these those it its his her
their he she they we you i not no but if then than so such which who whom whose what when where why how all any each every some
""".split())
QUOTE = re.compile(r'"([^"]{12,}?)"')
CITE = re.compile(r"\b\d{1,4} (?:U\.S\.|S\. ?Ct\.|L\. ?Ed\.(?: ?2d)?|F\.(?: ?[234]d)?|F\. ?Supp\.(?: ?[23]d)?|F\. ?App'x|N\.Y\.(?: ?[23]d)?|N\.E\.(?: ?[23]d)?|A\.(?: ?[23]d)?|P\.(?: ?[23]d)?|So\.(?: ?[23]d)?|N\.W\.(?: ?2d)?|S\.W\.(?: ?[23]d)?|S\.E\.(?: ?2d)?|Cal\.(?: ?[2-5]th)?|Wash\.(?: ?2d)?|N\.H\.|A\.D\.(?: ?[23]d)?|Misc\.(?: ?[23]d)?) ?(?:__|\d{1,5})")
NUM = re.compile(r"(?<![\w.])(?:\$?\d[\d,]*(?:\.\d+)?%?)(?:[-–]\d+)?")
CAP = re.compile(r"\b[A-Z][a-zA-Z'’]+(?:[- ][A-Z][a-zA-Z'’]+)*")

def claims(t):
    out = []
    for q in QUOTE.findall(t): out.append(("quote", q))
    for c in CITE.findall(t): out.append(("citation", c))
    t2 = re.sub(r"\bpp?\. ?[\d–\-, and]+", " ", t)         # page refs
    t2 = re.sub(r"\bClass(?:es)? [\d–\-, and]+", " ", t2)
    t2 = CITE.sub(" ", t2)
    for n in NUM.findall(t2):
        core = n.strip("$%").replace(",", "")
        if len(re.sub(r"\D", "", core)) < 2 and not n.endswith("%"): continue   # single digits too generic
        out.append(("number", n))
    for c in CAP.findall(t2):
        w = c.split()
        if len(w) == 1 and (c.lower() in STOP or len(c) < 4): continue
        out.append(("name", c))
    return out

def check(kind, s, unit):
    n = norm(s)
    if kind == "quote":
        if where(n, unit): return where(n, unit)
        ws = n.split()
        if len(ws) >= 6:   # fuzzy: share of 4-word windows found
            grams = [" " + " ".join(ws[i:i+4]) + " " for i in range(len(ws) - 3)]
            hits = sum(1 for g in grams if where(g, unit) in ("packet", "class notes", "extra materials", "other unit's packet"))
            if hits / len(grams) >= 0.6: return "packet (approx.)"
        return None
    if kind == "citation":
        return where(n, unit) or where(norm(re.sub(r"\.", "", s)), unit)
    if kind == "number":
        w = where(n, unit)
        if not w and "-" in s:   # ranges: check both ends
            parts = [norm(p) for p in re.split(r"[-–]", s) if p]
            if all(where(p, unit) for p in parts): w = "packet"
        return w
    return where(n, unit)

res = []
for unit, key, title, field, t in records:
    flags = []
    for kind, s in claims(t):
        w = check(kind, s, unit)
        if w is None or w == "prior-student outline only":
            flags.append({"kind": kind, "text": s, "found": w or "not found"})
    res.append(dict(unit=unit, key=key, title=title, field=field, text=t, flags=flags))
json.dump(res, open(out, "w", encoding="utf8"), ensure_ascii=False, indent=1)

tot = collections.Counter(); fl = collections.Counter(); byk = collections.Counter()
for r in res:
    tot[r["unit"]] += 1
    if r["flags"]: fl[r["unit"]] += 1
    for f in r["flags"]: byk[f["kind"]] += 1
print("records", len(res), "flagged", sum(fl.values()))
print(dict(fl)); print(dict(byk))
