# Brief: writing a unit's Materials data file for the Criminal Adjudication study page

## Background

The project is a study page for Columbia Law's Criminal Adjudication course (Prof. Paul Shechtman, Fall 2026). The page is a single HTML file:
`.\course-concepts.html`

Each unit has three tabs: **Overview**, **Materials** and **Synthesis**. A Python data file per unit is turned into the Overview and Materials panels by:
`SP\build_unit.py`

`SP` stands for the scratchpad:
`work`

**Your job:** write the data file(s) for your assigned unit, and test them against a private copy of the page. **Never write to `course-concepts.html` itself**; other agents are working in parallel, and the lead agent builds into the real page.

## Templates

Read these finished examples first and copy their format, voice and level of detail exactly:

- `SP\data_u1.py` (Unit 1)
- `SP\data_u3.py` (Unit 3)
- `SP\data_u2.py` (Unit 2, the largest)

## Data file format

Read `SP\build_unit.py` to see exactly how each field is consumed.

### `B`: case briefs

`B` is a dict mapping a key to `dict(name=..., basis=..., f=[...])`, where `f` has exactly **12** strings in this order:

1. Citation and court
2. Facts
3. Procedural posture
4. Issue
5. Arguments of the parties
6. Rule
7. Holding
8. Reasoning
9. Disposition
10. Remedy
11. Separate opinions
12. Subsequent history

`basis` is an honest source note, e.g. "Written from the packet text (Unit 5 pp. 12–15); Class 20 also covered it."

### `ITEMS`: the Materials list

`ITEMS` is a dict with these groups:

- `"courts"`: cases. Each has a full brief (`briefs=[key]`).
- `"books"`: rules, statutes, official policy documents.
- `"commentary"`: the professor's "A Note on X" items, articles, news, charts, primary-source supplements.
- `"lectures"`: one item per class session.
- `"problems"`: the packet's problem sets.

Each item has:

| Field | Meaning |
|---|---|
| `k` | Unique key, lowercase-hyphenated. |
| `g` | Pipe-separated aliases: full case names **plus** the short name used in prose (e.g. `"Barker v. Wingo\|Barker"`). The page's linker turns any italicized mention matching an alias, and any synthesis card whose name matches an alias, into a link to this item. For a "Note on A and B" item, list both cases' full and short names. |
| `t` | Title (HTML; italicize case names with `<i>`). |
| `m` | Meta line, e.g. `"U.S. · 1972"`, `"2d Cir. · 2019"`, `"Professor's note"`, `"Nov 2, 2026"`. |
| `s` | One- or two-sentence summary in plain words. |
| `src` | Where to find it, e.g. `"Packet pp. 396–398 · Class 15"`. |
| `line` | The synthesis line id it belongs to (see below). |
| `briefs` or `html` | Cases get `briefs=[key]`. Everything else gets `html`: usually a `<dl class="brief-list">` of `<div><dt>…</dt><dd>…</dd></div>` rows. Lectures use `<h4>Key points</h4><ul>…</ul>`. |

Notes and smaller cases:

- **Notes:** "A Note on X" items are commentary with `html` (not full briefs), unless the note is long and really a case summary. In that case you may still use `html`, with rows for Facts / Holding / Reasoning / Significance.
- **Short excerpts:** a case excerpted only briefly, such as a dissent, can still get a full brief if the packet gives enough to fill it honestly. Otherwise make it a commentary item.

### `SYN_ADD`: synthesis cards for cases that lack one

`SYN_ADD` is a list of tuples:

`(line_id, after_card_name or None, "Case Name", "court year", role, rule_sentence, key_idea)`

- **Purpose:** every case in `"courts"` must have a synthesis card. Where no existing card matches one of the case's aliases, add one here. Existing cards are listed in `SP\cards.txt`.
- **`after_card_name`:** an exact existing card name to place the new card after; `None` appends it to the end of the line.
- **`role`:** one of establishes / extends / limits / overrules / applies / clarifies / questions.
- **"court year":** for a Supreme Court case, give only the year (e.g. "1972"); for other courts, the court and year (e.g. "2d Cir. 2019").

### `OVERVIEW`: the Overview tab

`OVERVIEW` is an HTML string. Match the structure in the templates exactly:

- a `<p class="ov-lede">`
- an `<div class="ov-grid">` holding two `<section>`s: "What the unit covers" (bulleted, bold lead-ins) and "Questions to be ready for"
- a `<p class="ov-lines">` with `<a class="goto" href="#LINEID">short label</a>` for every synthesis line of the unit

## Synthesis line ids

The line ids are in `SP\cards.txt` (format: `lineid card; card; ...`). Cards are listed with their year.

- Unit 4: `u4-l1` … `u4-l11`
- Unit 5: `u5-l1` … `u5-l5`
- Unit 7: `u7-l1` … `u7-l6`
- Unit 8: `u8-l1` … `u8-l4`
- Unit 9: `u9-l1` … `u9-l5`

## Sources

### OCR text of the reading packets

Folder: `SP\ocr\out\<pdf name>.txt`

- **Page markers:** "=== page N [OCR] ===" (or without [OCR]). Each page ends with the packet's own footer, "Page NNN".
- **Still being produced:** a background OCR job is working through the remaining packets in this order: Unit 4 C&D&E, Unit 5, Unit 7 and 8, Unit 9. Progress is shown in `SP\..\tasks\b6r4pq52b.output`. **Do not start another full OCR run.** If your packet's file is not there yet, you may:
  - wait for it, checking now and then; or
  - use the older plain-text extraction, which is fine for pages that had a text layer but empty or garbled for scanned pages:
    `work\txt\Reading Materials__<pdf name>.txt`
  - OCR individual pages yourself:
    `cd SP\ocr && ..\ocrenv\Scripts\python -I force.py "<full path to the PDF in ...\criminal adjudication\Reading Materials\>" <pdf page numbers, 1-based>`
    About 4–9 seconds per page. Run it in the background for many pages.
- **Garbled text layers:** some pages have a text layer in a broken font encoding (lines like "> Q«½l «© QlÆ"). OCR those pages with force.py.

### Helper scripts

Run each with `SP\ocrenv\Scripts\python -I` or plain `python -I`.

- `SP\ocr\index.py "<txt>"`: one line per page, giving the packet page number and its first lines. Lines marked `*` look like case headers.
- `SP\ocr\pg.py "<txt>" START END [maxlines]`: prints packet pages START..END, using the packet's own page numbers.
- `SP\ocr\where.py "<txt>" "regex" ...`: shows the packet page of each pattern's first match.

### Class notes

Folder: `work\txt\class notes__*.txt`. Some notes are partly in Korean. Translate their substance; never include Korean text on the page.

| Class | Date | Topic |
|---|---|---|
| 14 | Oct 26 | Discovery |
| 15 | Oct 28 | Disclosure, lost evidence, speedy trial |
| 16 | Nov 2 | Speedy trial wrap-up and jury trial |
| 17 | Nov 4 | Jury (and the Strunk correction) |
| 18 | Nov 9 | Jury selection; review notes |
| 19 | Nov 11 | Apprendi; reasonable doubt; unanimity |
| 20 | Nov 16 | Silence and sentencing (check) |
| 21 | Nov 18 | Plea bargaining (Unit 6); check |
| 22 | Nov 23 | Plea bargaining (Unit 6) |
| 23 | Nov 27 | Double jeopardy (Zoom recording) |
| 24 | Nov 30 | Check (Unit 6 and others) |
| 25 | Dec 2 | Check (Units 8–9?) |
| 26 | Dec 7 | Review session |

Open the notes to confirm which units each covers. Only cite a class for an item if that class's notes actually discuss it.

### Extra materials

The OCR folder `SP\ocr\out\` also holds:

- the Abrego government brief
- Holmes
- the Bannon order
- Goldsmith on Comey's vindictive-prosecution claim
- Davis on the Adani FCPA dismissal
- the example exam questions
- Free Crabtree

If one clearly belongs to your unit, add it as a commentary item marked "Extra materials".

## Writing rules

These come from the user; follow them strictly.

- **Plain, precise English.** Define legal terms the first time they appear in an item. No compressed shorthand or jargon labels (bad: "the occasions finding"; good: "the finding that the crimes were committed on separate occasions").
- **Objective doctrine only.** No anecdotes, color or speculation. No empirical claims or statistics unless the packet or notes state them, and then attribute them ("the note reports…").
- **Accuracy over completeness.** Use your own knowledge of well-known cases for citations, votes and separate opinions only when you are confident. Where the packet shows the facts, follow the packet.
  - **Post-2025 cases:** for any case decided in 2025–2026, or any case you are unsure about, rely **only** on the packet text, and say so in `basis`.
  - **Unknowns:** if something cannot be determined, write "Not stated in the packet excerpt." Never invent it.
- **Synthesis jumps:** the synthesis card text must state the rule accurately in one sentence.
- **Packet coverage:** cover every reading listed for your unit in the table of contents, in packet order within each group. Also cover the supplements in the packet: rules, statutes, charts, articles and the problem pages.
- **Page references:** every `src` must give real packet page numbers from the footers.
- **HTML:** use `&` sparingly (a plain "and" is better). Use `<i>` for case names. Escape double quotes inside Python strings as `\"`, as the templates do.

## Testing (required before you report)

1. Copy the real page to a private file:
   `cp ".\course-concepts.html" "SP\test_<yourunit>.html"`
2. Build into the copy:
   `python -I SP\build_unit.py "SP\test_<yourunit>.html" <uid> "SP\data_<yourunit>.py"`
   It must print "ok N items; M briefs" with no assertion errors.
   - **Every brief must have 12 fields.**
   - **Every key must be unique.**
   - **Every `SYN_ADD` `after` name must exist.**
3. Check that every `"courts"` item is matched by a synthesis card:
   - **Matching rule:** a card is matched when its card name equals one of the item's aliases (the linker lowercases, strips periods and collapses spaces).
   - **What to compare:** list the card names on your unit's lines from `SP\cards.txt` plus your `SYN_ADD` names, and compare them with your aliases.
4. Report back with:
   - the file path(s) you wrote;
   - item and brief counts;
   - any reading you could not cover, and why;
   - any facts you were unsure of.

   Keep the report short.
