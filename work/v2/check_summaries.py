"""Check the v2 main-case summaries (work/v2/summary_<unit>.json) against work/v2/summary_targets.json.

Flags: a missing or extra item; length outside 30-85 words or more than 3 sentences; tags other than <i>/<b>;
Korean text; no source; an italicised name that is not one of the unit's main cases.

Usage: python3 -I work/v2/check_summaries.py work/v2
"""
import json
import os
import re
import sys

SKIP = {"United", "States", "In", "Co", "State", "The"}


def main(folder):
    targets = json.load(open(os.path.join(folder, "summary_targets.json"), encoding="utf-8"))
    problems = 0
    for uid, rows in targets.items():
        path = os.path.join(folder, "summary_%s.json" % uid)
        if not os.path.exists(path):
            print(uid, "MISSING FILE")
            problems += 1
            continue
        got = json.load(open(path, encoding="utf-8"))
        words = {w for r in rows for n in r["main_cases"]
                 for w in re.findall(r"[A-Z][A-Za-z'’-]+", re.sub(r"\(.*?\)", "", n)) if w not in SKIP}
        want = [r["item"] for r in rows]
        flags = []
        for k in want:
            if k not in got:
                flags.append("%s: missing" % k)
        for k in got:
            if k not in want:
                flags.append("%s: not a target" % k)
        lengths = []
        for k, v in got.items():
            text = v.get("summary", "")
            plain = re.sub(r"<[^>]+>", "", text)
            n = len(plain.split())
            lengths.append(n)
            sentences = len(re.findall(r"[.?!](?:\"|”|’)?(?:\s|$)", plain.replace("v. ", "v ").replace("U.S. ", "US ")))
            if not 30 <= n <= 85:
                flags.append("%s: %d words" % (k, n))
            if sentences > 3:
                flags.append("%s: %d sentences" % (k, sentences))
            bad_tags = set(re.findall(r"</?([a-z]+)", text)) - {"i", "b"}
            if bad_tags:
                flags.append("%s: tags %s" % (k, sorted(bad_tags)))
            if re.search("[\uac00-\ud7a3]", text):
                flags.append("%s: Korean text" % k)
            if not v.get("source"):
                flags.append("%s: no source" % k)
            for name in re.findall(r"<i>(.*?)</i>", text):
                if not any(w in name for w in words):
                    flags.append("%s: names <i>%s</i>, not a main case" % (k, name))
        avg = sum(lengths) / len(lengths) if lengths else 0
        print("%-6s %2d/%2d items, avg %d words" % (uid, len(got), len(want), avg))
        for f in flags:
            print("   ", f)
        problems += len(flags)
    print("problems:", problems)


if __name__ == "__main__":
    main(sys.argv[1])
