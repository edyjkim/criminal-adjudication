# Brief: write v2 unit overviews

You are writing the Overview tab for one or more units of a law student's study page for "Criminal Adjudication"
(Columbia Law, Fall 2026, Prof. Paul Shechtman). The page is being rebuilt as "v2", which may include only what the
course syllabus names. Work only in the repository root (all paths below are relative to it).

## Sources you may use (and nothing else)
1. **The unit's v2 item list:** `work/v2/manifest.json` → `units[]` with `id` = your unit. `sections[].heading` are
   the syllabus sections; `sections[].items[]` are the syllabus readings (title, packet pages in `src`);
   `sections[].cards[]` are the cases the syllabus names. `lectures[]` are the class notes for the unit.
   Ignore `held` (items deliberately left out of v2).
2. **Class notes:** `work/txt/class notes__<date>...txt`. The `lectures[].src` field gives the date (e.g. 260914).
   These are the most important source: the professor says he will not test anything not discussed in class.
3. **Packet text:** `OCR text/<packet>.txt`. Page numbers are the packet's own footers ("Page N" or a bare number).
   Packets: `Unit 1-4 Introduction 2026.pdf.txt` (Introduction), `Unit 1 2026.pdf.txt`, `Unit 2 2026.pdf.txt`,
   `Unit 3 2026.pdf.txt`, `Unit 4 A&B 2026.pdf.txt` (discovery, speedy trial), `Unit 4 C&D&E 2026.pdf.txt` (jury,
   Apprendi, silence), `Unit 5 2026.pdf.txt`, `Unit 6 2026.pdf.txt`, `Unit 7 and 8 2026.pdf.txt`,
   `Unit 9 HABEAS CORPUS 2026.pdf.txt`.
4. **Exam guidance:** `work/txt/class notes__261207_Class 26 (Review Session).docx.txt`.

Do NOT use: general legal knowledge, the prior students' outlines (`Outline/`, `Yale Outline (more recent)/`,
`work/txt/Outline__*`, `work/txt/Yale*`), the v1 page (`course-concepts.html`), or the web. If a point you want to
make is not in the sources above, leave it out. Every sentence must be traceable to a class-notes passage or a packet
page.

## Scope
- Mention only cases and items in the unit's v2 list (readings and `cards`). Do not name other cases, even if the
  packet or class notes mention them.
- Weight the overview toward what the class notes show was discussed and emphasized. Readings the class notes never
  touch can be mentioned briefly or skipped.
- Not on the exam (per Class 26 / course rules): habeas, successive prosecutions in double jeopardy, state cases, the
  justices' behind-the-scenes politics, anything not discussed in class. Do not build the overview around these; where
  a unit is mostly excluded (Unit 9), say so plainly.
- 2025–26 cases: use the packet text only.

## Writing rules (the owner set these; follow them strictly)
- Plain, explicit sentences. One idea per sentence. No compressed noun phrases ("the occasions finding").
- Define each term of art in plain words the first time it appears in the overview (for example: cert, harmless
  error, venue, bill of particulars, peremptory challenge, Brady material, preventive detention).
- Italicise case names with `<i>…</i>`, using the short name after first mention (`<i>Salerno</i>`).
- Use only these HTML tags: `<i>`, `<b>`. No other markup. Use straight quotes or the typographic ones consistently.
- No Korean text, no personal details.

## What to write, per unit
- `lede`: 2–4 sentences. What the unit is about and the central tension the class kept returning to.
- `covers`: 4–7 bullets, roughly one per syllabus section (merge or skip thin sections). Each bullet has a short bold
  `head` (2–5 words) and `text` of 2–4 sentences naming the key readings and the rule or idea each stands for.
- `questions`: 3–5 questions a student should be ready to answer, in the style of the exam (true/false on rules
  discussed in class; essays on course themes). Each one sentence, ending with "?".
- `sources`: for every bullet and question and for the lede, the class-notes file(s) and/or packet pages that support
  it. Keys: `lede`, `covers.0`, `covers.1`, …, `questions.0`, …; values: short strings like
  `"Class 3 notes; Unit 1 packet pp. 60-66"`.

## Output
Write one JSON file per unit: `work/v2/overview_<id>.json` (id = intro, u1 … u9), exactly this shape:
```json
{"id": "u1", "lede": "...", "covers": [{"head": "...", "text": "..."}], "questions": ["..."],
 "sources": {"lede": "...", "covers.0": "...", "questions.0": "..."}}
```
Validate it with `python3 -c "import json;json.load(open('work/v2/overview_u1.json'))"`. Do not edit any other file.
In your final message, list for each unit any point you were unsure of and any reading you left out on purpose.
