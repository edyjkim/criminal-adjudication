"""Check a writing part's content file against its target list, or merge checked parts into content_<uid>.json.

Part file shape: {"<unit id>": {"sections": {...}, "briefs": {...}, "shorts": {...}, "notes": {...},
                                "concise": {...}, "roles": {...}}, ...}
See work/v2/CONTENT_BRIEF.md for what each holds.

Usage:
  python3 -I work/v2/check_content.py check work/v2/targets/<part>.json work/v2/parts/<part>.json
  python3 -I work/v2/check_content.py merge          (merges every work/v2/parts/*.json into content_<uid>.json)
"""
import glob
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
FIELDS = ["Citation and court", "Facts", "Procedural posture", "Issue", "Arguments of the parties", "Rule", "Holding",
          "Reasoning", "Disposition", "Remedy", "Separate opinions", "Subsequent history"]
ROLES = {"establishes", "extends", "limits", "overrules", "applies", "clarifies", "questions"}
PARTS_KEYS = {"sections", "briefs", "shorts", "notes", "concise", "roles"}
# Logistical or meta phrasing: prose must state the law, not talk about the sources, the class or the page.
META = re.compile(r"\b(packet|excerpts?|the materials|in the materials|not in the|the professor|professor’s|"
                  r"professor's|in class|the class|class notes?|Class \d+|review session|this section|the section|"
                  r"other readings|this reading|the reading|tab\b|summari[sz]ed|the notes? (?:says?|calls?)|"
                  r"omitted|omits|the page|see the|discussed above|discussed below|as noted)\b", re.I)
WORDS = {"concise": 70, "short": 140, "note": 170, "summary": 230, "synthesis": 240, "field": 190, "Reasoning": 280}


def words(s):
    return len(re.sub(r"<[^>]+>", "", s).split())


def name_rx(name):
    """A pattern for a case's first party, as tiers.py does, to find a case named in prose."""
    sys.path.insert(0, HERE)
    from tiers import pattern  # noqa: E402
    return re.compile(pattern(name))


def check_text(where, s, kind, probs, meta=True):
    if not isinstance(s, str) or not s.strip():
        probs.append("%s: empty" % where)
        return
    bad_tags = [t for t in re.findall(r"</?([a-zA-Z0-9]+)[^>]*>", s) if t not in ("i", "b")]
    if bad_tags:
        probs.append("%s: tags other than <i>/<b>: %s" % (where, bad_tags))
    if re.search(r"[\uac00-\ud7a3]", s):
        probs.append("%s: Korean text" % where)
    if "@" in s:
        probs.append("%s: contains @" % where)
    if meta:
        m = META.search(re.sub(r"<[^>]+>", "", s))
        if m:
            probs.append("%s: logistical phrasing %r" % (where, m.group(0)))
    lim = WORDS.get(kind)
    if lim and words(s) > lim:
        probs.append("%s: %d words (limit %d)" % (where, words(s), lim))


def check(target_path, part_path):
    t = json.load(open(target_path, encoding="utf-8"))
    try:
        d = json.load(open(part_path, encoding="utf-8"))
    except Exception as e:  # noqa: BLE001
        print("cannot read %s: %s" % (part_path, e))
        return 1
    probs, warns = [], []
    tiers = json.load(open(os.path.join(HERE, "tiers.json"), encoding="utf-8"))
    for tu in t["units"]:
        uid = tu["unit"]
        c = d.get(uid)
        if c is None:
            probs.append("%s: unit missing" % uid)
            continue
        extra = set(c) - PARTS_KEYS
        if extra:
            probs.append("%s: unexpected top-level keys %s" % (uid, sorted(extra)))
        for k in PARTS_KEYS:
            c.setdefault(k, {})
        non_main = [cd["name"] for cd in tu["cards"] if cd["tier"] != "main"]
        # also non-main cards of the whole unit (sections written by other parts)
        non_main += [r["name"] for r in tiers.values() if r["unit"] == uid and r["tier"] != "main"]
        non_main_rx = [(n, name_rx(n)) for n in sorted(set(non_main))]
        for s in tu["sections"]:
            sec = c["sections"].get(s["code"])
            if not sec:
                probs.append("%s section %s: missing" % (uid, s["code"]))
                continue
            for f in s["needs"]:
                if f.endswith("source"):
                    if not sec.get(f):
                        probs.append("%s section %s: %s missing" % (uid, s["code"], f))
                else:
                    check_text("%s section %s %s" % (uid, s["code"], f), sec.get(f), f, probs)
                    txt = re.sub(r"<[^>]+>", "", sec.get(f) or "")
                    for n in tu["main_cases_of_unit"]:  # a main case's full name may share a party with another
                        txt = txt.replace(re.sub(r"\s*\(.*?\)", "", n), "")
                    for n, rx in non_main_rx:
                        if rx.search(txt):
                            probs.append("%s section %s %s: names a non-main case (%s)" % (uid, s["code"], f, n))
            check_text("%s section %s key" % (uid, s["code"]), sec.get("key"), "concise", probs)
            if s["type"] != "leaf-with-cases" and sec.get("synthesis"):
                probs.append("%s section %s: has synthesis but no cases" % (uid, s["code"]))
        allk = tu["items"] + tu["cards"] + tu["class_notes_and_problems"]
        for it in allk:
            k = it["key"]
            for need in it["needs"]:
                if need == "concise":
                    check_text("%s concise %s" % (uid, k), c["concise"].get(k), "concise", probs)
                elif need == "briefs":
                    b = c["briefs"].get(k)
                    if not b:
                        probs.append("%s brief %s: missing" % (uid, k))
                        continue
                    for f in FIELDS:
                        check_text("%s brief %s %s" % (uid, k, f), b.get(f), "Reasoning" if f == "Reasoning"
                                   else "field", probs)
                    if not b.get("source"):
                        probs.append("%s brief %s: source missing" % (uid, k))
                    extra_f = set(b) - set(FIELDS) - {"source"}
                    if extra_f:
                        probs.append("%s brief %s: unexpected fields %s" % (uid, k, sorted(extra_f)))
                elif need in ("shorts", "notes"):
                    e = c[need].get(k)
                    if not e:
                        probs.append("%s %s %s: missing" % (uid, need, k))
                        continue
                    check_text("%s %s %s" % (uid, need, k), e.get("summary"), "short" if need == "shorts"
                               else "note", probs)
                    if not e.get("source"):
                        probs.append("%s %s %s: source missing" % (uid, need, k))
                elif need == "roles":
                    r = c["roles"].get(k)
                    if r not in ROLES:
                        probs.append("%s role %s: %r not one of %s" % (uid, k, r, sorted(ROLES)))
        wanted = {it["key"] for it in allk}
        for part in ("briefs", "shorts", "notes", "concise", "roles"):
            for k in c[part]:
                if k not in wanted:
                    warns.append("%s %s %s: not in the target list" % (uid, part, k))
    for p in probs:
        print("PROBLEM", p)
    for w in warns:
        print("warning", w)
    print("%d problems, %d warnings" % (len(probs), len(warns)))
    return 1 if probs else 0


def merge():
    merged = {}
    for f in sorted(glob.glob(os.path.join(HERE, "parts", "*.json"))):
        d = json.load(open(f, encoding="utf-8"))
        for uid, c in d.items():
            m = merged.setdefault(uid, {k: {} for k in PARTS_KEYS})
            for k in PARTS_KEYS:
                for key, v in c.get(k, {}).items():
                    assert key not in m[k] or k == "concise" and m[k][key] == v, (uid, k, key, f)
                    m[k][key] = v
    for uid, m in merged.items():
        m["_note"] = ("Merged from work/v2/parts/*.json by check_content.py. Sources: the unit's packet and class "
                      "notes only. Rules: work/v2/CONTENT_BRIEF.md.")
        path = os.path.join(HERE, "content_%s.json" % uid)
        json.dump(m, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
        print("wrote", path, {k: len(v) for k, v in m.items() if isinstance(v, dict)})


if __name__ == "__main__":
    if sys.argv[1] == "check":
        sys.exit(check(sys.argv[2], sys.argv[3]))
    merge()
