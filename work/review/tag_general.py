"""Tag general-knowledge and outline-only content on the page.

Usage: python -I work/review/tag_general.py course-concepts.html work/review [--dry]

Reads every flags_*.json in the review folder, takes the records with verdict
`general` or `outline`, finds each claim on the page (inside its materials item,
its synthesis card or its unit's Overview), and appends one muted tag
"Outside the materials" to the smallest element holding it (a brief field <dd>,
a summary <p>, a card <p> or an Overview <li>). The reviewer's note becomes the
tag's tooltip. Rerunnable: existing tags are removed first.
"""
import glob
import html
import json
import re
import sys

TAG_RE = re.compile(r'<span class="gk"[^>]*>Outside the materials</span>')
CSS = ('.gk { display: inline-block; margin-left: 0.4rem; padding: 0 0.3rem; border: 1px solid var(--rule); '
       'border-radius: var(--radius); font-family: var(--mono); font-size: var(--s-xs); font-weight: 400; '
       'font-style: normal; letter-spacing: 0.08em; text-transform: uppercase; color: var(--muted); '
       'white-space: nowrap; cursor: help; vertical-align: 0.1em; line-height: 1.5; }\n'
       '.gk:focus-visible { outline: 2px solid var(--fg); outline-offset: 2px; }\n')
CSS_MARK = '/* gk: outside-the-materials tag */\n'
NOTE = (' <b>Outside the materials</b> marks text that comes from general legal knowledge or a prior '
        'student\'s outline rather than the course materials; hover over the tag for the reviewer\'s note.')
NOTE_ANCHOR = 'marks items that have no card of their own.'


def norm(s):
    s = html.unescape(s)
    s = s.replace('’', "'").replace('‘', "'").replace('“', '"').replace('”', '"')
    s = s.replace('–', '-').replace('—', '-').replace(' ', ' ')
    return re.sub(r'\s+', ' ', s).lower()


def plain_with_map(raw):
    """Strip tags; return (normalized text, list mapping text index -> raw index)."""
    out, idx = [], []
    i = 0
    while i < len(raw):
        if raw[i] == '<':
            j = raw.find('>', i)
            if j < 0:
                break
            i = j + 1
            continue
        if raw[i] == '&':
            m = re.match(r'&[#a-zA-Z0-9]+;', raw[i:])
            if m:
                ch = html.unescape(m.group(0))
                for c in ch:
                    out.append(c)
                    idx.append(i)
                i += len(m.group(0))
                continue
        out.append(raw[i])
        idx.append(i)
        i += 1
    text = ''.join(out)
    # normalize char by char so indexes stay aligned
    t2, i2 = [], []
    for c, k in zip(text, idx):
        c = norm(c) if c not in ' \n\t' else ' '
        if c == ' ' and t2 and t2[-1] == ' ':
            continue
        t2.append(c)
        i2.append(k)
    return ''.join(t2), i2


def fragments(claim):
    c = claim.strip().strip('"').strip("'").strip()
    parts = re.split(r'\s*(?:\.\.\.|…)\s*', c)
    parts = [norm(p).strip(' ."\'') for p in parts]
    parts = [p for p in parts if len(p) >= 12]
    parts.sort(key=len, reverse=True)
    out = []
    for p in parts:
        out += [p, p[:45], p[-45:]]
    return [p for p in out if len(p) >= 12]


def regions(page):
    units = [(m.group(1), m.start()) for m in re.finditer(r'<section id="([a-z0-9]+)" class="unit"', page)]
    reg = {}
    for n, (u, s) in enumerate(units):
        e = units[n + 1][1] if n + 1 < len(units) else len(page)
        o, mm, ss = (page.find(f'id="{u}-{x}"', s, e) for x in 'oms')
        reg[u] = dict(overview=(o, mm), materials=(mm, ss), synthesis=(ss, e))
    return reg


def find_region(page, reg, r):
    u, key = r['unit'], r['key']
    if u not in reg:
        return None
    if key == 'overview':
        return reg[u]['overview']
    if key == 'card' or 'Synthesis card' in r.get('field', ''):
        s0, e0 = reg[u]['synthesis']
        names = [r['item']] if key == 'card' else [r['item']]
        for nm in names:
            p = page.find(f'<span class="ccard-name">{nm}', s0, e0)
            if p < 0:
                p = page.find(f'<span class="ccard-name">{html.escape(nm, quote=False)}', s0, e0)
            if p >= 0:
                return (page.rfind('<article', 0, p), page.find('</article>', p))
        if key == 'card':
            return (s0, e0)  # search the whole synthesis tab
    s = page.find(f'data-key="{key}" data-unit="{u}"')
    if s < 0:
        return None
    s = page.rfind('<li', 0, s)
    e = page.find('</template>\n                </li>', s)
    if e < 0:
        e = page.find('<li class="mitem"', s + 10)
    return (s, e)


CLOSERS = ('</dd>', '</p>', '</li>')


def insertion_point(page, pos, end):
    best = None
    for c in CLOSERS:
        q = page.find(c, pos, end + 12)
        if q >= 0 and (best is None or q < best):
            best = q
    return best


def main():
    page_path, review_dir = sys.argv[1], sys.argv[2]
    dry = '--dry' in sys.argv
    page = open(page_path, encoding='utf-8').read()
    page = TAG_RE.sub('', page)
    reg = regions(page)
    recs = []
    for f in sorted(glob.glob(f'{review_dir}/flags_*.json')):
        recs += [r for r in json.load(open(f, encoding='utf-8'))
                 if r['verdict'] in ('general', 'outline') and not r.get('applied')]  # applied: content was corrected from the materials
    points = {}  # raw insertion index -> list of records
    unplaced = []
    for r in recs:
        rg = find_region(page, reg, r)
        if not rg or rg[0] < 0 or rg[1] < 0:
            unplaced.append((r, 'no region'))
            continue
        s, e = rg
        text, imap = plain_with_map(page[s:e])
        hit = None
        for fr in fragments(r['claim']):
            k = text.find(fr)
            if k >= 0:
                hit = s + imap[k + len(fr) - 1]
                break
        if hit is None:
            # fallback: the brief field named first in `field`
            fld = re.split(r'\s*[/(]', r.get('field', ''))[0].strip()
            q = page.find(f'<dt>{fld}</dt><dd>', s, e) if fld else -1
            if q >= 0:
                hit = q + len(f'<dt>{fld}</dt><dd>')
                r = dict(r, _fallback=True)
        if hit is None:
            unplaced.append((r, 'claim not found'))
            continue
        ip = insertion_point(page, hit, e)
        if ip is None:
            unplaced.append((r, 'no closing element'))
            continue
        points.setdefault(ip, []).append(r)
    for ip in sorted(points, reverse=True):
        rs = points[ip]
        lines = []
        for r in rs:
            lead = ('Found only in a prior student\'s outline, not in the course materials.' if r['verdict'] == 'outline'
                    else 'Not in the course materials (general knowledge).')
            lines.append(f"{lead} {r['note']}".strip())
        title = html.escape(' | '.join(dict.fromkeys(lines)), quote=True)
        tag = f'<span class="gk" tabindex="0" title="{title}">Outside the materials</span>'
        page = page[:ip] + tag + page[ip:]
    if CSS_MARK not in page:
        page = page.replace('</style>', CSS_MARK + CSS + '</style>', 1)
    # add the explanation to every unit's Materials note that lacks it
    page = re.sub(re.escape(NOTE_ANCHOR) + '(?!' + re.escape(NOTE) + ')', lambda m: NOTE_ANCHOR + NOTE, page)
    print(f'records: {len(recs)}  tags: {len(points)}  unplaced: {len(unplaced)}  '
          f'fallbacks: {sum(1 for v in points.values() for r in v if r.get("_fallback"))}')
    for r, why in unplaced:
        print(f"  UNPLACED [{why}] {r['unit']}/{r['key']} {r['field']}: {r['claim'][:90]}")
    if not dry:
        open(page_path, 'w', encoding='utf-8').write(page)


if __name__ == '__main__':
    main()
