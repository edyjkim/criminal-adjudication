# Brief: write v2 Materials summaries for the main cases

You are writing the short summary that appears under a reading in the Materials tab of a law student's study page for
"Criminal Adjudication" (Columbia Law, Fall 2026, Prof. Paul Shechtman). The page ("v2") covers only what the syllabus
names, and its prose discusses only each unit's **main cases**: the cases the class notes show were discussed most.
Work only in the repository root (all paths below are relative to it).

## What to summarize
`work/v2/summary_targets.json` → for your unit id, a list of items. Each has `item` (the key), `title`, `kind`
(`Case` or `Commentary`, a packet note), `src` (packet pages and the classes that discussed it), `section` (syllabus
section) and `main_cases` (the main case or cases the item stands for). Write one summary per item.
- For a `Case`, summarize that case.
- For a `Commentary` note, summarize what the note says about the case(s) in `main_cases`. You may say "The note on
  …" or "The packet's note …". Do not name other cases from the note unless they are main cases of the same unit
  (the unit's main cases are every name in its `main_cases` lists).

## Sources you may use (and nothing else)
1. **Packet text:** `OCR text/<packet>.txt`. Page numbers are the packet's own footers. Packets:
   `Unit 1-4 Introduction 2026.pdf.txt` (Introduction), `Unit 1 2026.pdf.txt`, `Unit 2 2026.pdf.txt`,
   `Unit 3 2026.pdf.txt`, `Unit 4 A&B 2026.pdf.txt` (discovery, speedy trial), `Unit 4 C&D&E 2026.pdf.txt` (jury,
   Apprendi), `Unit 5 2026.pdf.txt`, `Unit 6 2026.pdf.txt`, `Unit 7 and 8 2026.pdf.txt`.
2. **Class notes:** `work/txt/class notes__*.txt` (the file name contains the class number). These matter most: say
   what the professor emphasized about the case. Class 26 (review session) is exam guidance.
3. `work/v2/manifest.json` and `work/v2/overview_<unit>.json` (already checked against the sources) for context.

Do NOT use: general legal knowledge, prior students' outlines (`Outline/`, `Yale Outline (more recent)/`,
`work/txt/Outline__*`, `work/txt/Yale*`), the v1 page (`course-concepts.html`), or the web. If a fact (a date, a vote,
a name, a procedural step) is not in the sources above, leave it out. Every sentence must be traceable to a packet page
or a class-notes passage. Where the packet and the class notes disagree, follow the packet and report the
disagreement in your final message.

## Writing rules (the owner set these; follow them strictly)
- **Short:** 2–3 sentences, about 40–70 words. The owner found earlier text too long.
- Sentence 1: what happened, in plain words (the facts that matter). Sentence 2: the holding or rule. Optional
  sentence 3: what the professor stressed in class, or why the case matters in the line of cases.
- Plain, explicit sentences. One idea per sentence. No compressed noun phrases ("the occasions finding").
- Define each term of art in plain words the first time it appears in the summary (for example: indictment, grand
  jury, venue, peremptory challenge, impeachment evidence, harmless error, mistrial, manifest necessity).
- Italicise case names with `<i>…</i>`. Name only main cases of the same unit. Use only the tags `<i>` and `<b>`.
- No Korean text, no personal details.
- 2025–26 cases: use the packet text only.

## Output
Write one JSON file per unit: `work/v2/summary_<id>.json`, mapping each item key to its summary and sources:
```json
{"stack": {"summary": "...", "source": "Unit 1 packet pp. 12-15; Class 2 notes"}}
```
Validate it with `python3 -c "import json;json.load(open('work/v2/summary_u1.json'))"`. Do not edit any other file.
In your final message, list per item anything you were unsure of, and any disagreement between the packet and the
class notes.
