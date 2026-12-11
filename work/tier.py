"""Tag every materials item as central or peripheral.

Usage: python -I tier.py course-concepts.html "OCR text dir"   (idempotent; rerun after each unit build)

Central     = assigned in the syllabus (not "skim"), or discussed in class (src cites a Class), or a class's notes.
Peripheral  = neither, or in an exam-excluded topic (Unit 9 habeas; keys in EXCLUDE).
State-court cases stay central but get a "State case" tag (the professor said state cases are not on the exam).
"""
import sys, re, os, collections
sys.stdout.reconfigure(encoding="utf8")
page, ocrdir = sys.argv[1], sys.argv[2]
h = open(page, encoding="utf8").read()

def norm(s):
    s = s.replace("’", "'").replace("“", '"').replace("”", '"').lower()
    s = re.sub(r"-\s+", "-", s)          # OCR line-break hyphens: "ramirez- amaya"
    return re.sub(r"\s+", " ", s)

toc = norm(" ".join(open(os.path.join(ocrdir, f), encoding="utf8").read()
                    for f in os.listdir(ocrdir) if "TABLE OF CONTENTS" in f))

EXCLUDE_UNITS = {"u9"}                    # Class 24/25: habeas will not be on the exam
EXCLUDE = {"harris-oklahoma", "ashe", "harris-washington", "currier",   # Class 23: successive prosecutions will not be tested
           "dual-sovereignty-note", "successive-prosecution-chart"}
FORCE = {                                 # syllabus spellings the matcher misses: key -> "central"/"peripheral"
    "cvra-3771": "central",   # syllabus: "18 U.S.C. §3771 (Crime Victims' Rights)"
}

def in_syllabus(title, aliases, kind):
    if kind in ("Lecture", "Problem set"):
        return False
    names = [title] + [a for a in aliases if a]
    for n in names:
        n = norm(re.sub(r"\(.*?\)", "", n)).strip(' "')
        n = re.sub(r"^(a note on|notes on|note on|a note about)\s+", "", n)
        if len(n) < 5:
            continue
        if n in toc:
            return True
        # notes: match on their first three words ("right to counsel at a bail hearing" -> "right to counsel")
        if re.match(r"^(a )?notes? on", norm(title)) and " ".join(n.split()[:3]) in toc:
            return True
    # supplement rules: "Federal Rules of Criminal Procedure 3 and 5", "Rule 16", ...
    if kind == "Rule or document" and re.search(r"\brules?\b", norm(title)):
        nums = re.findall(r"\b(\d+(?:\.\d+)?)\b", title)
        return any(re.search(r"fed\.? ?r\.? crim\.? pro\.?[^.]*?\b" + re.escape(x) + r"\b", toc) for x in nums)
    if "speedy trial act" in norm(title) and "speedy trial act" in toc:
        return True
    return False

def is_state(meta):
    court = re.sub("<[^>]+>", "", meta).split("·")[0]
    return not re.search(r"U\.S\.|Cir\.|\bD\.|D\.N\.Y|D\. ?Cal|D\.N\.C|Supreme Court of the United States", court)

# strip earlier runs
h = re.sub(r' data-tier="[^"]*" data-tier-why="[^"]*"', "", h)
h = re.sub(r'<span class="tier-tag[^"]*"[^>]*>[^<]*</span>', "", h)

SRC = re.compile(r'class="mitem-src">(.*?)</span>', re.S)
stats = collections.Counter(); per = collections.defaultdict(list)
def tag(m):
    attrs, head = m.group(1), m.group(2)
    a = dict(re.findall(r'data-([\w-]+)="([^"]*)"', attrs))
    key, unit, kind = a["key"], a["unit"], a.get("kind", "")
    body = m.group(0)
    title = re.sub("<[^>]+>", "", (re.search(r'class="mitem-title">(.*?)</span>', body, re.S) or [0, ""])[1]).strip()
    meta = (re.search(r'class="mitem-meta">(.*?)</span>', body, re.S) or [0, ""])[1]
    foot = SRC.search(h, m.end())
    src = re.sub("<[^>]+>", "", foot.group(1)) if foot else ""
    assigned = in_syllabus(title, a.get("aliases", "").split("|"), kind)
    skim = "skim" in title.lower()
    classes = re.findall(r"Class(?:es)? [\d–, and]+", src)
    discussed = bool(classes) or kind == "Lecture"
    why = []
    if assigned: why.append("Assigned reading" + (" (skim)" if skim else ""))
    if discussed: why.append("Discussed in class" if kind != "Lecture" else "Class notes")
    if unit in EXCLUDE_UNITS or key in EXCLUDE:
        tier = "peripheral"; why = ["Habeas: not on the exam (Classes 24 and 25)" if unit == "u9" else "Successive prosecution: not tested (Class 23)"]
    elif key in FORCE:
        tier = FORCE[key]; why = why or ["Assigned reading"]
    elif (assigned and not skim) or discussed:
        tier = "central"
    else:
        tier = "peripheral"; why = why or ["Not assigned and not discussed in class"]
    whytxt = "; ".join(why)
    state = kind == "Case" and is_state(meta)
    tags = ""
    if tier == "peripheral":
        tags += f'<span class="tier-tag" title="{whytxt}">Peripheral</span>'
    if state:
        tags += '<span class="tier-tag tier-state" title="Decided by a state court. The professor said state cases are not on the exam.">State case</span>'
    stats[(unit, tier)] += 1; per[(unit, tier)].append(title[:70])
    out = f'<li class="mitem"{attrs} data-tier="{tier}" data-tier-why="{whytxt}">{head}'
    if tags:
        out = out.replace('<span class="mitem-meta">', tags + '<span class="mitem-meta">', 1)
    return out + body[len(m.group(1)) + len(m.group(2)) + len('<li class="mitem">'):]

h, n = re.subn(r'<li class="mitem"([^>]*)>(\s*<div class="mitem-head">.*?</div>)', tag, h, flags=re.S)
SW = '<label class="central-switch"><input type="checkbox" class="central-toggle"><span class="cs-track" aria-hidden="true"></span><span class="cs-text">Central materials only</span></label>'
h = re.sub(r'(<div class="materials">\s*)(<p class="mnote">)', lambda m: m.group(1) + '<div class="mtools">' + SW + '</div>\n            ' + m.group(2), h)
open(page, "w", encoding="utf8").write(h)
print("tagged", n)
for k in sorted(stats): print(k, stats[k])
if "-v" in sys.argv:
    for k in sorted(per):
        if k[1] == "peripheral": print(k, per[k])
