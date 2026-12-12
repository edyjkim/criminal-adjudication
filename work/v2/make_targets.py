"""Write one target list per writing part (work/v2/targets/<part>.json): exactly which keys a part's content file must hold.

A part covers some sections of one or more units. For each unit in the part it lists the sections to write (with
whether each is a parent, a leaf with cases, or a leaf without cases), the readings and cards in those sections with
their tiers, the unit's main cases, its class notes and packet files, and (for the part that owns them) the unit's
class-notes and problem-set items. Content rules are in work/v2/CONTENT_BRIEF.md.

Usage: python3 -I work/v2/make_targets.py
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_skeleton import parse_code, PARENT  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
UNIT_NOTES = {"intro": [1], "u1": [2, 3], "u2": [4, 5, 6, 7, 8, 9, 10], "u3": [11, 12, 13],
              "u4": [14, 15, 16, 17, 18, 19, 20], "u5": [19, 20, 21], "u6": [21, 22, 24], "u7": [23],
              "u8": [25], "u9": [24, 25]}
PACKETS = {"intro": ["Unit 1-4 Introduction 2026.pdf"], "u1": ["Unit 1 2026.pdf"], "u2": ["Unit 2 2026.pdf"], "u3": ["Unit 3 2026.pdf"],
           "u4": ["Unit 4 A&B 2026.pdf", "Unit 4 C&D&E 2026.pdf"], "u5": ["Unit 5 2026.pdf"],
           "u6": ["Unit 6 2026.pdf"], "u7": ["Unit 7 and 8 2026.pdf"], "u8": ["Unit 7 and 8 2026.pdf"],
           "u9": ["Unit 9 HABEAS CORPUS 2026.pdf"]}
# part -> list of (unit, section codes or None for all, owns the unit's class notes and problem sets)
PARTS = {
    "p1-intro-u8-u9": [("intro", None, True), ("u8", None, True), ("u9", None, True)],
    "p2-u2-abc": [("u2", ["A", "A.1", "A.2", "B"], True)],
    "p3-u2-cde": [("u2", ["C", "D", "D.1", "D.2", "E"], False)],
    "p4-u3": [("u3", None, True)],
    "p5-u4-ab": [("u4", ["A", "A.1", "A.2", "A.3", "B"], False)],
    "p6-u4-c123": [("u4", ["C", "C.1", "C.2", "C.3"], True)],
    "p7-u4-c45d": [("u4", ["C.4", "C.4.a", "C.4.b", "C.5", "D"], False)],
    "p8-u5-u7": [("u5", None, True), ("u7", None, True)],
    "p9-u6": [("u6", None, True)],
}


def main():
    m = json.load(open(os.path.join(HERE, "manifest.json"), encoding="utf-8"))
    tiers = json.load(open(os.path.join(HERE, "tiers.json"), encoding="utf-8"))
    units = {u["id"]: u for u in m["units"]}
    os.makedirs(os.path.join(HERE, "targets"), exist_ok=True)
    seen = {}
    for part, specs in PARTS.items():
        out = {"part": part, "output": "work/v2/parts/%s.json" % part, "units": []}
        for uid, codes, owns_extra in specs:
            u = units[uid]
            main_cases = sorted({tiers[c["key"]]["name"] for s in u["sections"] for c in s["cards"]
                                 if tiers.get(c["key"], {}).get("tier") == "main"})
            leaves = {}
            for s in u["sections"]:
                code, title = parse_code(s["heading"])
                leaves[code or "all"] = (title, s)
            parents = {}
            for code in leaves:
                parts_ = code.split(".") if code != "all" else []
                for d in range(1, len(parts_)):
                    pc = ".".join(parts_[:d])
                    parents[pc] = PARENT[(uid, pc)]
            want = codes or sorted(set(leaves) | set(parents))
            sections, items, cards = [], [], []
            for code in want:
                if code in parents and code not in leaves:
                    kids = [c for c in leaves if c.startswith(code + ".")]
                    sections.append({"code": code, "title": parents[code], "type": "parent",
                                     "children": kids, "needs": ["summary", "source"]})
                    continue
                title, s = leaves[code]
                has_cards = bool(s["cards"])
                sections.append({"code": code, "title": title, "type": "leaf-with-cases" if has_cards else
                                 "leaf-without-cases", "needs": ["summary", "source"] +
                                 (["synthesis", "synthesis_source"] if has_cards else [])})
                named = {}
                for c in s["cards"]:
                    if c.get("via"):
                        named.setdefault(c["via"], []).append(c["key"])
                for it in s["items"]:
                    tier = tiers.get(it["key"], {}).get("tier") if it["kind"] == "Case" else None
                    need = ["concise"]
                    if it["kind"] == "Case":
                        need += {"main": ["briefs"], "discussed": ["shorts"]}.get(tier, [])
                    elif not named.get(it["key"]) or any(tiers[k]["tier"] != "none" for k in named[it["key"]]):
                        need += ["notes"]
                    items.append({"key": it["key"], "kind": it["kind"], "title": re.sub(r"<[^>]+>", "", it["title"]),
                                  "meta": re.sub(r"<[^>]+>", "", it["meta"]), "src": it["src"], "section": code,
                                  "tier": tier, "names_cards": named.get(it["key"], []), "needs": need})
                for c in s["cards"]:
                    tr = tiers.get(c["key"], {})
                    need = ["concise"] + (["roles"] if tr.get("tier") in ("main", "discussed") else [])
                    cards.append({"key": c["key"], "name": c["name"], "section": code, "tier": tr.get("tier"),
                                  "why": tr.get("why"), "own_item": c["item"], "named_in": c.get("via"),
                                  "needs": need})
            extra = []
            if owns_extra:
                for it in u["lectures"] + u["problems"]:
                    extra.append({"key": it["key"], "kind": it["kind"], "title": it["title"], "meta": it["meta"],
                                  "src": it["src"], "needs": ["notes", "concise"]})
            for k in [s["code"] for s in sections]:
                assert (uid, k) not in seen, (uid, k)
                seen[(uid, k)] = part
            out["units"].append({
                "unit": uid, "unit_title": u["title"], "class_notes": UNIT_NOTES[uid],
                "packets": ["OCR text/%s.txt" % p for p in PACKETS[uid]],
                "pdfs": ["Reading Materials/%s" % p for p in PACKETS[uid]],
                "main_cases_of_unit": main_cases, "sections": sections, "items": items, "cards": cards,
                "class_notes_and_problems": extra})
        json.dump(out, open(os.path.join(HERE, "targets", part + ".json"), "w", encoding="utf-8"),
                  ensure_ascii=False, indent=1)
        n = sum(len(x["items"]) + len(x["cards"]) + len(x["class_notes_and_problems"]) for x in out["units"])
        print(part, "units", [x["unit"] for x in out["units"]], "sections",
              sum(len(x["sections"]) for x in out["units"]), "entries", n)
    for uid, u in units.items():
        if uid == "u1":
            continue
        codes = {parse_code(s["heading"])[0] or "all" for s in u["sections"]}
        missing = [c for c in codes if (uid, c) not in seen]
        assert not missing, (uid, missing)


if __name__ == "__main__":
    main()
