"""Build the v2 item list (work/v2/manifest.json) from the two syllabus tables of contents.

Inclusion rule for v2:
  * Every entry in the syllabus tables of contents (Units 1-4 and Units 5-9), in syllabus order, under its syllabus
    section. Rules supplements go in the section where the syllabus lists them.
  * Class notes (Lectures) and the packets' problem sets, which are course materials in their own right.
  * Everything else v1 carried (packet extras the syllabus does not name) is "held back": listed per unit so the
    owner can pull items in, but not part of the v2 page.
Synthesis cards: one per case the syllabus names, either as its own entry or inside a "Note on ..." title.
Item keys, titles, metadata and packet pages are taken from v1 (course-concepts.html), which the provenance review
checked. No descriptions are carried over.

Usage: python3 -I work/v2/make_manifest.py work/v1/course-concepts.html work/v2/manifest.json
"""
import html
import json
import re
import sys

# (section heading, [entries]). An entry is a v1 key, or (v1 key, {overrides}).
# Overrides: kind, title, cases (case names the entry's title names, each gets a synthesis card).
SYLLABUS = {
    "intro": ("Introduction", "Incorporation", [
        # The syllabus gives the Introduction no lettered sections: one section, as in the table of contents.
        ("Introduction", [
            ("first-revolution", {}), "powell", "palko", "timbs",
            ("vladeck-slaughterhouse", {"cases": ["Slaughterhouse Cases"]}),
        ]),
    ]),
    "u1": ("Unit 1", "Bail and preventive detention", [
        ("A. Initial appearance", ["mclaughlin"]),
        ("B. Traditional considerations", ["stack", "bandy", "odonnell", "boustani"]),
        ("C. Preventive detention", ["salerno", "watkins", "daniels", "furgal",
                                     ("hendricks-note", {"cases": ["Kansas v. Hendricks"]})]),
        ("D. Right to counsel at a bail hearing", ["counsel-bail-notes", "frcp-3-5"]),
    ]),
    "u2": ("Unit 2", "The charging decision", [
        ("A.1 Prosecutorial discretion: general principles",
         ["jackson-prosecutor", "batchelder", "attica", "pataki", "in-re-us", "frampton", "cvra-3771"]),
        ("A.2 Selective prosecution", ["oyler", "armstrong", "yick-wo"]),
        ("B. Grand jury screening", [
            ("hurtado-note", {"cases": ["Hurtado v. California", "Lem Woon"]}), "costello",
            ("calandra-note", {"cases": ["United States v. Calandra"]}),
            "williams", "nova-scotia", "mechanik", "harmon", "grand-jury-rules"]),
        ("C. The charging instrument",
         ["russell", "resendiz", "stirone", "samuels", "miller", "bell", "pleading-rules"]),
        ("D.1 Joinder: general principles", ["zafiro", "joinder-rules"]),
        ("D.2 Bruton issues", ["bruton", "gray", "samia", "ricardo-b"]),
        ("E. Venue and vicinage", ["smith", "cabrales", "rodriguez-moreno", "abouammo", "ramirez-amaya",
                                   "hart-williams",
                                   ("venue-law", {"title": "Federal Rules of Criminal Procedure 18 and 21"})]),
    ]),
    "u3": ("Unit 3", "Right to counsel", [
        ("A. The right to appointed counsel", [
            "betts", "gideon", "douglas", "scott",
            ("nichols-shelton", {"cases": ["Nichols v. United States", "Alabama v. Shelton"]}),
            "ross",
            ("halbert-note", {"cases": ["Halbert v. Michigan"]}),
            ("gagnon-note", {"cases": ["Gagnon v. Scarpelli"]}),
            ("ake-note", {"cases": ["Ake v. Oklahoma"]}),
            ("fuller-note", {"cases": ["Fuller v. Oregon"]}),
            "rule-44"]),
        ("B. The right to self-representation", ["faretta", "post-faretta"]),
        ("C. The right to effective assistance of counsel", [
            "strickland",
            ("cronic-sullivan", {"cases": ["United States v. Cronic", "Cuyler v. Sullivan"]}),
            "hinton", "muniz", "garza", "hurrell-harring"]),
        ("D. Client control", [("gonzalez-note", {"cases": ["Gonzalez v. United States"]}), "mccoy"]),
        ("E. Other", [("geders-perry", {"cases": ["Geders v. United States", "Perry v. Leeke",
                                                  "Villarreal v. Texas"]})]),
    ]),
    "u4": ("Unit 4", "Trial rights", [
        ("A.1 Statutory discovery for the defense",
         ["brennan-discovery-note", "jencks", "ny-discovery-note", "rule-16", "rule-26-2"]),
        ("A.2 Brady and missing evidence", [
            ("glossip-note", {"cases": ["Glossip v. Oklahoma"]}), "brady", "giglio", "bagley", "kyles",
            ("wood-note", {"cases": ["Wood v. Bartholomew"]}), "jordan", "carter-burch", "olsen", "youngblood",
            ("fisher-note", {"cases": ["Illinois v. Fisher"]}), "morales"]),
        ("A.3 Discovery for the prosecution", ["taylor-illinois", "rules-12-1-3"]),
        ("B. The right to a speedy disposition", [
            "klopfer", "barker", ("doggett-note", {"cases": ["Doggett v. United States"]}), "ferreira",
            ("macdonald-loud-hawk-note", {"cases": ["United States v. MacDonald", "United States v. Loud Hawk"]}),
            "strunk", "lovasco", ("speedy-trial-act", {"skim": True})]),
        ("C.1 Right to jury trial", [
            "duncan", "baldwin",
            ("blanton-lewis-note", {"cases": ["Blanton v. City of North Las Vegas", "Lewis v. United States"]}),
            "ramos", "williams-fla",
            ("ballew-burch-note", {"cases": ["Ballew v. Georgia", "Burch v. Louisiana"]}),
            "khorrami", ("patton-note", {"cases": ["Patton v. United States"]}), "singer", "sparf", "dougherty",
            ("shannon-note", {"cases": ["Shannon v. United States"]}), "valdivias"]),
        ("C.2 Jury selection: the venire", ["venire-note", "taylor-la", "berghuis"]),
        ("C.3 Voir dire", [
            ("ham-ristaino-note", {"cases": ["Ham v. South Carolina", "Ristaino v. Ross"]}), "swain", "batson",
            ("alvarado-note", {"cases": ["Alvarado v. United States"]}),
            ("powers-note", {"cases": ["Powers v. Ohio"]}), "mccollum", "purkett",
            ("miller-el-note", {"title": "A Note on Miller-El, Snyder, Foster and Flowers",
                                "cases": ["Miller-El", "Snyder v. Louisiana", "Foster v. Chatman",
                                          "Flowers v. Mississippi"]}),
            "us-hinton", "davis-mn", "wa-gr37"]),
        ("C.4a Reasonable doubt", [
            "winship", "hall", ("cage-victor-note", {"cases": ["Cage v. Louisiana", "Victor v. Nebraska"]}),
            "davenport"]),
        ("C.4b Unanimity and inconsistent verdicts", ["us-powell", ("schad-note", {"cases": ["Schad v. Arizona"]})]),
        ("C.5 The Apprendi revolution", [
            ("mcmillan-at-note", {"cases": ["McMillan v. Pennsylvania", "Almendarez-Torres v. United States"]}),
            "guideline-note", "apprendi", ("ring-note", {"cases": ["Ring v. Arizona"]}), "blakely",
            ("booker-note", {"cases": ["United States v. Booker"]}),
            ("cunningham-note", {"cases": ["Cunningham v. California"]}), "rangel",
            ("ice-su-note", {"cases": ["Oregon v. Ice", "Southern Union Co. v. United States"]}),
            "alleyne", "erlinger", "rimlawi"]),
        ("D. Right to remain silent", ["griffin", "post-griffin-note"]),
    ]),
    "u5": ("Unit 5", "Sentencing", [
        ("A. Basic principles", ["williams-ny", "rule-32"]),
        ("B. Guideline sentencing", [
            ("mistretta-note", {"cases": ["Mistretta v. United States"]}), ("booker-remedy-note", {"cases": ["United States v. Booker"]}), "adelson",
            ("guideline-provisions", {"skim": True}), "relevant-conduct-note"]),
        ("C. First Step Act", [
            ("fsa-intro", {}), "compassionate-provisions", "beck",
            ("rutherford-fernandez", {"cases": ["Rutherford v. United States", "Fernandez v. United States"]})]),
        ("D. Victims' rights", ["antrobus"]),
        ("E. Cruel and unusual punishment", [
            ("weems-note", {"cases": ["Weems v. United States"]}), "harmelin", "fain", "punitive-damages-note"]),
    ]),
    "u6": ("Unit 6", "Plea bargaining", [
        ("A. Background", ["boykin", "alford", "cross", "werker", "rule11"]),
        ("B. Constitutional considerations", [
            "early-cases",
            ("jackson-brady", {"kind": "Commentary", "cases": ["United States v. Jackson", "Brady v. United States"]}),
            "pearce",
            ("perry", {"kind": "Commentary", "cases": ["Blackledge v. Perry"]}),
            "bordenkircher",
            ("wasman-mccullough", {"kind": "Commentary", "cases": ["Wasman v. United States", "Texas v. McCullough"]}),
            ("goodwin", {"kind": "Commentary", "cases": ["United States v. Goodwin"]})]),
        ("C. Broken promises", [
            "santobello",
            ("benchimol", {"kind": "Commentary", "cases": ["United States v. Benchimol"]})]),
        ("D. Plea bargaining and Brady", ["ruiz", "alvarez"]),
        ("E. Plea bargaining and ineffective assistance", [
            ("padilla", {"kind": "Commentary", "cases": ["Padilla v. Kentucky"]}), "frye",
            ("lafler", {"kind": "Commentary", "cases": ["Lafler v. Cooper"]})]),
    ]),
    "u7": ("Unit 7", "Double jeopardy", [
        ("A. Reprosecution after a mistrial", [
            "somerville", "washington", "allen", "kennedy", ("crist-note", {"cases": ["Crist v. Bretz"]})]),
        ("B. Reprosecution after an acquittal", [
            "fong-foo", ("mcelrath-note", {"cases": ["McElrath v. Georgia"]}),
            ("wilson-note", {"cases": ["United States v. Wilson"]}), "us-v-scott"]),
        ("C. Reprosecution after a reversal of a conviction", [
            ("ball-burks-lockhart", {"cases": ["United States v. Ball", "Burks v. United States", "Lockhart v. Nelson"]}),
            "smith-2023-dj"]),
        ("D. Multiple punishment", ["missouri-hunter", ("barrett-note", {"cases": ["Barrett v. United States"]})]),
        ("E. Double jeopardy and joinder", ["harris-oklahoma", "ashe", "harris-washington", "currier"]),
        ("F. Reprosecution by a different sovereign", ["dual-sovereignty-note"]),
    ]),
    "u8": ("Unit 8", "Appeals", [
        ("Appeals", [
            "appeals-history-note", "right-to-appeal-note", "interlocutory-note", "midland", "olano",
            ("kotteakos-note", {"cases": ["Kotteakos v. United States"]}), "chapman", "harrington",
            "sullivan-louisiana", "neder", "weaver", "public-trial-note", "dominguez-benitez", "griffith",
            "hunter-2026", ("class-note", {"cases": ["Class v. United States"]})]),
    ]),
    "u9": ("Unit 9", "Habeas", []),  # the syllabus lists the heading only, with no readings
}

GROUP = {"Case": "From the courts", "Rule or document": "On the books", "Commentary": "Commentary",
         "Lecture": "Lectures", "Problem set": "Problems and hypos"}


def v1_items(page):
    s = open(page, encoding="utf-8").read()
    out = {}
    for m in re.finditer(r'<li class="mitem[^"]*"([^>]*)>(.*?)<template', s, re.S):
        a, b = m.groups()
        ga = lambda k: (re.search(k + r'="([^"]*)"', a) or [None, ""])[1]
        get = lambda cls: (re.search(r'class="' + cls + r'">(.*?)</span>', b, re.S) or [None, ""])[1]
        title = re.search(r'class="mitem-title">(.*?)</span><span', b, re.S).group(1)
        out[ga("data-key")] = dict(key=ga("data-key"), unit=ga("data-unit"), kind=ga("data-kind"),
                                   title=title, meta=get("mitem-meta"), src=get("mitem-src"))
    return out


def plain(h):
    return html.unescape(re.sub(r"<[^>]+>", "", h)).strip()


def slug(name):
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")


def main(page, dest):
    v1 = v1_items(page)
    used, units, card_keys = set(), [], set()  # card ids must be unique across the whole page
    for uid, (num, title, sections) in SYLLABUS.items():
        secs = []
        for heading, entries in sections:
            items, cards = [], []
            for e in entries:
                key, ov = (e, {}) if isinstance(e, str) else e
                if key not in v1:
                    sys.exit("unknown v1 key: %s" % key)
                if v1[key]["unit"] != uid:
                    sys.exit("key %s is in %s, not %s" % (key, v1[key]["unit"], uid))
                used.add(key)
                it = dict(v1[key])
                it["kind"] = ov.get("kind", it["kind"])
                if "title" in ov:
                    it["title"] = ov["title"]
                it["skim"] = bool(ov.get("skim"))
                it["section"] = heading
                items.append(it)
                if it["kind"] == "Case":
                    cards.append(dict(key=key, name=plain(it["title"]), item=key))
                for name in ov.get("cases", []):
                    ck = slug(name)
                    if ck in card_keys or ck in v1:
                        ck = uid + "-" + ck
                    cards.append(dict(key=ck, name=name, item=None, via=key))
                for c in cards:
                    card_keys.add(c["key"])
            secs.append(dict(heading=heading, items=items, cards=cards))
        extra = lambda kind: [dict(v1[k], section=None, skim=False) for k in v1
                              if v1[k]["unit"] == uid and v1[k]["kind"] == kind]
        lectures, problems = extra("Lecture"), extra("Problem set")
        for it in lectures + problems:
            used.add(it["key"])
        held = [dict(v1[k]) for k in v1 if v1[k]["unit"] == uid and k not in used]
        units.append(dict(id=uid, num=num, title=title, sections=secs, lectures=lectures, problems=problems,
                          held=held))
    json.dump(dict(units=units), open(dest, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    n_items = sum(len(s["items"]) for u in units for s in u["sections"])
    n_cards = sum(len(s["cards"]) for u in units for s in u["sections"])
    print("syllabus items %d, synthesis cards %d, lectures %d, problem sets %d, held back %d" % (
        n_items, n_cards, sum(len(u["lectures"]) for u in units), sum(len(u["problems"]) for u in units),
        sum(len(u["held"]) for u in units)))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
