import html, re, sys

page_path, data_path, brief_dir = sys.argv[1], sys.argv[2], sys.argv[3]

def inline(text):
    t = html.escape(text, quote=False)
    return re.sub(r"_([^_]+)_", r"<i>\1</i>", t)

units, cur, line = {}, None, None
for raw in open(data_path, encoding="utf8"):
    s = raw.rstrip("\n")
    if s.startswith("## "):
        cur = s[3:].strip(); units[cur] = []
    elif s.startswith("# "):
        line = {"q": s[2:].strip(), "cards": []}; units[cur].append(line)
    elif s.startswith("* "):
        parts = [p.strip() for p in s[2:].split(" | ")]
        assert len(parts) == 5, s
        name, year, role, rule, idea = parts
        brief = None
        m = re.search(r"\s*\[brief:(\w+)\]$", idea)
        if m:
            idea = idea[: m.start()]
            brief = open(f"{brief_dir}/brief_{m.group(1)}.html", encoding="utf8").read().strip()
        line["cards"].append(dict(name=name, year=year, role=role, rule=rule, idea=idea, brief=brief))

def card_html(c):
    b = ""
    if c["brief"]:
        b = ('\n                <details class="brief"><summary>Full brief</summary>\n'
             + "\n".join("                  " + l for l in c["brief"].splitlines())
             + "\n                </details>")
    return f'''              <li>
                <article class="ccard">
                  <div class="ccard-head"><span class="ccard-name">{inline(c["name"])}</span><span class="ccard-year">{html.escape(c["year"])}</span><span class="role role-{c["role"]}">{c["role"]}</span></div>
                  <p class="ccard-rule">{inline(c["rule"])}</p>
                  <p class="ccard-idea"><span class="lbl">Key idea</span>{inline(c["idea"])}</p>{b}
                </article>
              </li>'''

s = open(page_path, encoding="utf8").read()
total = 0
for uid, lines in units.items():
    body = []
    for ln in lines:
        total += len(ln["cards"])
        cards = "\n".join(card_html(c) for c in ln["cards"])
        body.append(f'''          <div class="dline">
            <h3 class="dline-q">{inline(ln["q"])}</h3>
            <ol class="chain">
{cards}
            </ol>
          </div>''')
    inner = '<div class="synthesis">\n' + "\n".join(body) + "\n          </div>"
    pat = re.compile(r'(<div class="panel" role="tabpanel" id="' + re.escape(uid) + r'-s"[^>]*>\s*)(.*?)(\s*</div>\s*</section>)', re.S)
    s, n = pat.subn(lambda m: m.group(1) + inner + m.group(3), s, count=1)
    assert n == 1, uid

css = """
/* Synthesis: doctrinal lines of case cards */
.synthesis { display: grid; gap: var(--s-xl); }
.dline { display: grid; gap: var(--s-md); min-width: 0; }
.dline-q { font-size: var(--s-lg); font-weight: 600; line-height: 1.35; margin: 0; text-wrap: balance; }
.chain { list-style: none; margin: 0; padding: 0; display: grid; }
.chain > li { position: relative; padding-left: 1.75rem; padding-bottom: var(--s-sm); min-width: 0; }
.chain > li::before { content: ""; position: absolute; left: 5px; top: 0; bottom: 0; width: 1px; background: var(--rule); }
.chain > li:first-child::before { top: 1.25rem; }
.chain > li:last-child::before { bottom: auto; height: 1.25rem; }
.chain > li:only-child::before { display: none; }
.chain > li::after { content: ""; position: absolute; left: 0; top: 1.05rem; width: 11px; height: 11px; background: var(--bg); border: 1px solid var(--fg); border-radius: 1px; }
.ccard { border: 1px solid var(--rule); border-radius: var(--radius); padding: var(--s-md) var(--s-lg); display: grid; gap: 0.4rem; min-width: 0; }
.ccard-head { display: flex; flex-wrap: wrap; align-items: baseline; gap: 0.25rem 0.75rem; }
.ccard-name { font-weight: 600; font-style: italic; }
.ccard-name i { font-style: normal; }
.ccard-year { font-family: var(--mono); font-size: var(--s-xs); color: var(--muted); }
.role { margin-left: auto; font-family: var(--mono); font-size: 0.6875rem; letter-spacing: 0.08em; text-transform: uppercase; padding: 0.05rem 0.45rem; border: 1px solid var(--fg); border-radius: var(--radius); color: var(--fg); line-height: 1.5; }
.role-establishes { background: var(--fg); color: var(--bg); }
.role-limits { border-style: dashed; }
.role-overrules { background: var(--fg); color: var(--bg); text-decoration: line-through; text-decoration-thickness: 1px; }
.role-applies, .role-clarifies, .role-questions { border-color: var(--rule); color: var(--muted); }
.ccard-rule { margin: 0; }
.ccard-idea { margin: 0; font-size: var(--s-sm); color: var(--muted); }
.ccard-idea .lbl { font-family: var(--mono); font-size: 0.6875rem; letter-spacing: 0.08em; text-transform: uppercase; margin-right: 0.6rem; color: var(--fg); }
details.brief { border-top: 1px solid var(--rule); margin-top: 0.35rem; padding-top: 0.5rem; }
details.brief summary { cursor: pointer; font-family: var(--mono); font-size: var(--s-xs); letter-spacing: 0.08em; text-transform: uppercase; color: var(--muted); }
details.brief summary:hover { color: var(--fg); }
details.brief summary:focus-visible { outline: 2px solid var(--fg); outline-offset: 2px; }
.brief-list { margin: var(--s-sm) 0 0; display: grid; gap: 0.6rem; font-size: var(--s-sm); }
.brief-list > div { display: grid; gap: 0.1rem; }
.brief-list dt { font-weight: 600; }
.brief-list dd { margin: 0; }
.roles-key { display: flex; flex-wrap: wrap; gap: 0.5rem 1rem; align-items: center; font-size: var(--s-xs); color: var(--muted); }
.roles-key .role { margin-left: 0; }
"""
if "/* Synthesis: doctrinal lines" not in s:
    s = s.replace("\nfooter {", css + "\nfooter {", 1)

open(page_path, "w", encoding="utf8").write(s)
print("units", len(units), "cards", total)
