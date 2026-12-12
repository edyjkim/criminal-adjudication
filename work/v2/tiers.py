"""Assign every v2 case card a discussion tier from the class notes, and write work/v2/tiers.json.

Counting: for each card, mentions in its own unit's class notes, by name (exact patterns for ambiguous names) and,
for a case with its own Materials item, by a packet-page reference ("p. 347", "pp. 358-359") that falls in the
item's packet pages. Class 26 (review session) is counted separately.

Tiers:
  main        8+ mentions in the unit's notes; or named in the Class 26 review; or the most-discussed case in its
              syllabus section with at least 3 mentions, or at least half as many as that case (and at least 3).
              State-court cases are never main (not on the exam).
  discussed   mentioned at least once, but not main.
  none        never mentioned in the class notes (the professor: nothing not discussed in class is tested).
OVERRIDE below records any hand correction, with its reason.

Usage: python3 -I work/v2/tiers.py work/v2/manifest.json work/txt work/v2/tiers.json
"""
import glob
import json
import os
import re
import sys

UNIT_NOTES = {"intro": [1], "u1": [2, 3], "u2": [4, 5, 6, 7, 8, 9, 10], "u3": [11, 12, 13],
              "u4": [14, 15, 16, 17, 18, 19, 20], "u5": [19, 20, 21], "u6": [21, 22, 24], "u7": [23],
              "u8": [25], "u9": [24, 25]}

# Exact patterns where a bare party name would be ambiguous or would miss the notes' usage.
PATTERN = {
    "In re United States": r"In re (United States|U\.S\.)",
    "County of Riverside v. McLaughlin": r"Riverside|McLaughlin",
    "Inmates of Attica v. Rockefeller": r"Attica",
    "Bank of Nova Scotia v. United States": r"Nova Scotia",
    "Johnson v. Pataki": r"Pataki",
    "Arizona v. Youngblood": r"Youngblood",
    "Illinois v. Fisher": r"\bFisher\b",
    "Oregon v. Ice": r"\bIce\b",
    "Oregon v. Kennedy": r"Kennedy",
    "Arizona v. Washington": r"Arizona v\.? Washington|Washington \(",
    "Illinois v. Somerville": r"Somerville",
    "North Carolina v. Alford": r"Alford",
    "North Carolina v. Pearce": r"Pearce",
    "Missouri v. Frye": r"Frye",
    "Missouri v. Hunter": r"Missouri v\. Hunter",
    "Texas v. McCullough": r"McCullough",
    "Alabama v. Shelton": r"Shelton",
    "Georgia v. McCollum": r"McCollum",
    "Kansas v. Hendricks": r"Hendricks",
    "Class v. United States": r"Class v\.|Blackledge-Menna",
    "Taylor v. Louisiana": r"Taylor v\.? Louisiana",
    "Taylor v. Illinois": r"Taylor v\.? Illinois",
    "Harris v. Oklahoma": r"Harris v\.? Oklahoma",
    "Harris v. Washington": r"Harris v\.? Washington",
    "Perry v. Leeke": r"Leeke",
    "Blackledge v. Perry": r"Blackledge|\bPerry\b",
    "Cuyler v. Sullivan": r"Cuyler|\bSullivan\b",
    "Hurrell-Harring v. State of New York": r"Hurrell",
    "Williams v. Florida": r"Williams v\.? Florida|Williams \(",
    "Brady v. United States": r"Brady v\.? (United States|U\.S\.)|Brady \(1970\)",
    "United States v. Scott": r"(United States|U\.S\.) v\. Scott",
    "Lem Woon": r"Lem Woon",
    "Slaughterhouse Cases": r"Slaughter",
    "Miller-El": r"Miller-El",
    "Fong Foo v. United States": r"Fong Foo",
    "Yick Wo v. Hopkins": r"Yick Wo",
    "Southern Union Co. v. United States": r"Southern Union",
    "Midland Asphalt Corp. v. United States": r"Midland",
    "United States v. Dominguez Benitez (Scalia, J., concurring)": r"Benitez|Dominguez",
    "United States v. Ball": r"\bBall\b",
    "Ham v. South Carolina": r"\bHam\b",
    "Bordenkircher v. Hayes": r"Bordenkircher|\bHayes\b",
    "ODonnell v. Harris County": r"(?i)\bO'?Donnell\b",  # the Class 2 notes spell it "Odonnell"
}
OVERRIDE = {}  # card key -> (tier, reason)


def pattern(name):
    if name in PATTERN:
        return PATTERN[name]
    n = re.sub(r"\(.*?\)", "", name).strip()
    parts = re.split(r"\s+v\.\s+", n)
    party = parts[0]
    if party in ("United States", "State", "People") or party.startswith("In re"):
        party = parts[1] if len(parts) > 1 else party.replace("In re ", "")
    return r"\b" + re.escape(party.split(",")[0].strip()) + r"\b"


def packet_pages(src):
    if "Packet" not in src:
        return set()
    out = set()
    for a, b in re.findall(r"(\d+)(?:\s*[–-]\s*(\d+))?", src.split("·")[0]):
        a, b = int(a), int(b or a)
        if b - a < 40:
            out.update(range(a, b + 1))
    return out


def page_refs(text):
    out = {}
    for a, b in re.findall(r"\bpp?\.\s*(\d+)(?:\s*[–-]\s*(\d+))?", text):
        a, b = int(a), int(b or a)
        for x in range(a, min(b, a + 30) + 1):
            out[x] = out.get(x, 0) + 1
    return out


def is_state(meta):
    court = re.sub(r"<[^>]+>", "", meta).split("·")[0]
    return not re.search(r"U\.S\.|Cir\.|\bD\.|Supreme Court of the United States", court)


def main(manifest, txt, dest):
    m = json.load(open(manifest, encoding="utf-8"))
    notes = {}
    for f in glob.glob(os.path.join(txt, "class notes__*.txt")):
        notes[int(re.search(r"Class (\d+)", f).group(1))] = open(f, encoding="utf-8").read()
    refs = {k: page_refs(v) for k, v in notes.items()}
    out = {}
    for u in m["units"]:
        items = {it["key"]: it for s in u["sections"] for it in s["items"]}
        for s in u["sections"]:
            rows = []
            for c in s["cards"]:
                rx = re.compile(pattern(c["name"]))
                by_class = {k: len(rx.findall(notes[k])) for k in UNIT_NOTES[u["id"]]}
                if c["item"]:
                    pages = packet_pages(items[c["item"]]["src"])
                    for k in UNIT_NOTES[u["id"]]:
                        by_class[k] += sum(n for p, n in refs[k].items() if p in pages)
                count = sum(by_class.values())
                c26 = len(rx.findall(notes[26]))
                item = items[c["item"] or c["via"]]
                state = bool(c["item"]) and is_state(item["meta"])
                rows.append(dict(key=c["key"], name=c["name"], unit=u["id"], section=s["heading"], mentions=count,
                                 class26=c26, classes=[k for k, v in sorted(by_class.items()) if v], state=state))
            top = max([r["mentions"] for r in rows if not r["state"]] or [0])
            for r in rows:
                why = []
                if r["mentions"] >= 8:
                    why.append("%d mentions in the class notes" % r["mentions"])
                if r["class26"]:
                    why.append("named in the Class 26 review")
                if r["mentions"] >= 3 and r["mentions"] == top:
                    why.append("most-discussed case in its section")
                elif r["mentions"] >= 3 and 2 * r["mentions"] >= top:
                    why.append("at least half as many mentions as the most-discussed case in its section")
                if why and not r["state"]:
                    r["tier"] = "main"
                elif r["mentions"] or r["class26"]:
                    r["tier"] = "discussed"
                    why = why or ["%d mention%s in the class notes" % (r["mentions"], "" if r["mentions"] == 1 else "s")]
                    if r["state"]:
                        why.append("state case, not on the exam")
                else:
                    r["tier"] = "none"
                    why = ["not mentioned in the class notes"]
                if r["key"] in OVERRIDE:
                    r["tier"], reason = OVERRIDE[r["key"]]
                    why = [reason]
                r["why"] = "; ".join(why)
                out[r["key"]] = r
    json.dump(out, open(dest, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    for t in ("main", "discussed", "none"):
        print(t, sum(1 for r in out.values() if r["tier"] == t))


if __name__ == "__main__":
    main(*sys.argv[1:4])
