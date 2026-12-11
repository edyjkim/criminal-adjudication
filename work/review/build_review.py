"""Combine every flags_*.json into work/review/REVIEW.md.

Usage: python -I work/review/build_review.py work/review
"""
import collections
import glob
import json
import sys

UNIT_ORDER = ['intro', 'u1', 'u2', 'u3', 'u4', 'u5', 'u6', 'u7', 'u8', 'u9']
UNIT_NAME = {'intro': 'Introduction', **{f'u{i}': f'Unit {i}' for i in range(1, 10)}}
VERDICTS = ['wrong', 'misattributed', 'general', 'outline', 'packet', 'class', 'extra']

d = sys.argv[1]
recs = []
for f in sorted(glob.glob(f'{d}/flags_*.json')):
    recs += json.load(open(f, encoding='utf-8'))
recs.sort(key=lambda r: (UNIT_ORDER.index(r['unit']) if r['unit'] in UNIT_ORDER else 99))

out = ['# Provenance review of the study page', '',
       'Every piece of written content on `course-concepts.html` was checked against the course materials '
       '(unit packets, class notes, extra materials and the syllabus). Prior students\' outlines do not count as '
       'materials. One record per claim is in the `flags_*.json` files; the per-reviewer summaries are the '
       '`report_*.md` files.', '',
       '**What was done with the results**', '',
       '- `wrong` and `misattributed`: each fix was checked against the cited packet page or class notes, then '
       'applied to the page (and to the `work/data_*.py` module that builds the unit, where the text lives there).',
       '- `general` and `outline`: the page marks each such field, summary, card or Overview point with an '
       '"Outside the materials" tag; hovering over the tag shows the reviewer\'s note. Where the outside content was '
       'also inaccurate or contradicted the packet, it was rewritten from the materials instead (marked "corrected" below).',
       '- `packet`, `class`, `extra`: supported by the materials (recorded mainly to clear false automated flags).',
       '', 'The "Fix" quoted below is the reviewer\'s suggestion. The wording applied on the page sometimes differs '
       '(shortened, or fitted to the rest of the field); the page is the source of truth.', '',
       '**Left open (tagged, not changed)**', '',
       '- Unit 6, *Alvarez v. City of Brownsville*, procedural posture: the reviewer believes the district court granted '
       'summary judgment on the Brady claim before a jury awarded damages, but the packet does not show the posture. '
       'Check before relying on it.',
       '- Unit 3, *Hinton v. Alabama*, remedy: the page says Hinton spent nearly 30 years on death row (public record); '
       'the Class 13 notes say 25.',
       '', '## Counts by unit', '',
       '| Unit | ' + ' | '.join(VERDICTS) + ' | total |', '|---|' + '---|' * (len(VERDICTS) + 1)]
by_unit = collections.defaultdict(collections.Counter)
for r in recs:
    by_unit[r['unit']][r['verdict']] += 1
tot = collections.Counter()
for u in UNIT_ORDER:
    c = by_unit.get(u)
    if not c:
        continue
    tot.update(c)
    out.append(f'| {UNIT_NAME[u]} | ' + ' | '.join(str(c.get(v, 0)) for v in VERDICTS) + f' | {sum(c.values())} |')
out.append('| **All** | ' + ' | '.join(f'**{tot.get(v, 0)}**' for v in VERDICTS) + f' | **{sum(tot.values())}** |')

for title, vs in (('Errors corrected (wrong)', ['wrong']), ('Attributions corrected (misattributed)', ['misattributed'])):
    out += ['', f'## {title}', '']
    n = 0
    for r in recs:
        if r['verdict'] in vs:
            n += 1
            out.append(f"{n}. **{UNIT_NAME.get(r['unit'], r['unit'])}, {r['item']}** ({r['field']}). "
                       f"Was: \"{r['claim']}\". {r['note']} Source: {r['source']}."
                       + (f" Fix: \"{r['fix']}\"" if r['fix'] else ''))

out += ['', '## Content from outside the materials (tagged on the page)', '',
        'Grouped by item. "Outline" marks content found only in a prior student\'s outline.', '']
cur = None
for r in recs:
    if r['verdict'] not in ('general', 'outline'):
        continue
    u = UNIT_NAME.get(r['unit'], r['unit'])
    if u != cur:
        out += ['', f'### {u}', '']
        cur = u
    tag = ' (outline)' if r['verdict'] == 'outline' else ''
    if r.get('applied'):
        tag += ' (corrected from the materials; no tag)'
    out.append(f"- **{r['item']}**, {r['field']}{tag}: \"{r['claim']}\". {r['note']}")

open(f'{d}/REVIEW.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('records', len(recs), dict(tot))
