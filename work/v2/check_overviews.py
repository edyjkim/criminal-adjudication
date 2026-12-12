"""Check the v2 overview drafts: shape, allowed markup, and that every italicised case name is on the unit's v2 list.

Usage: python3 -I work/v2/check_overviews.py work/v2
"""
import glob
import html
import json
import os
import re
import sys


def short_names(unit):
    """Every word a case or item could be referred to by: full names, the parts on each side of "v.", and words
    from item titles."""
    names = set()
    full = [c["name"] for s in unit["sections"] for c in s["cards"]]
    full += [html.unescape(re.sub(r"<[^>]+>", "", it["title"])) for s in unit["sections"] for it in s["items"]]
    for n in full:
        n = re.sub(r"\(.*?\)", "", n).strip()
        names.add(n.lower())
        for part in re.split(r"\s+v\.\s+|,|;| and ", n):
            part = re.sub(r"^(A Note on|Notes on|United States|In re|State|People)\s*", "", part.strip())
            if part:
                names.add(part.lower())
                names.update(w.lower() for w in re.findall(r"[A-Z][A-Za-z'’-]+", part))
    return names


def main(folder):
    manifest = json.load(open(os.path.join(folder, "manifest.json"), encoding="utf-8"))
    units = {u["id"]: u for u in manifest["units"]}
    problems = 0
    for path in sorted(glob.glob(os.path.join(folder, "overview_*.json"))):
        o = json.load(open(path, encoding="utf-8"))
        uid = o.get("id")
        out = []
        if uid not in units:
            out.append("unknown id %r" % uid)
            print(path, out)
            problems += 1
            continue
        for k in ("lede", "covers", "questions", "sources"):
            if k not in o:
                out.append("missing " + k)
        texts = [("lede", o.get("lede", ""))]
        texts += [("covers.%d" % i, c.get("head", "") + " " + c.get("text", "")) for i, c in enumerate(o.get("covers", []))]
        texts += [("questions.%d" % i, q) for i, q in enumerate(o.get("questions", []))]
        names = short_names(units[uid])
        for key, t in texts:
            if key not in o.get("sources", {}):
                out.append("%s: no source" % key)
            for tag in re.findall(r"</?([a-zA-Z0-9]+)", t):
                if tag not in ("i", "b"):
                    out.append("%s: tag <%s>" % (key, tag))
            if re.search(r"[\uac00-\ud7a3]", t):
                out.append("%s: Korean text" % key)
            for it in re.findall(r"<i>(.*?)</i>", t):
                n = re.sub(r"['’]s$", "", html.unescape(it)).strip()
                n = re.sub(r"^(the|The)\s+", "", n)
                if n.lower() in names or all(w.lower() in names for w in re.findall(r"[A-Z][A-Za-z'’-]+", n) if w not in ("v",)):
                    continue
                out.append("%s: <i>%s</i> is not on the unit's v2 list" % (key, it))
        for i, q in enumerate(o.get("questions", [])):
            if not q.strip().endswith("?"):
                out.append("questions.%d: does not end with ?" % i)
        print("%-6s covers %d, questions %d%s" % (uid, len(o.get("covers", [])), len(o.get("questions", [])),
                                                   "" if not out else ""))
        for line in out:
            print("   ", line)
        problems += len(out)
    print("problems:", problems)


if __name__ == "__main__":
    main(sys.argv[1])
