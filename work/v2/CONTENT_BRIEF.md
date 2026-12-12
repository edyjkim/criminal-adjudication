# Brief: write one part of the v2 study page's content

You are writing study-page text for a law student's course "Criminal Adjudication" (Columbia Law, Fall 2026). The page
follows the syllabus: Unit → section (A., B., …, sub-sections 1., a.). Work only in
the repository root (all paths below are relative to it). **Unit 1 is finished and approved: it is your model.** Read
`work/v2/content_u1.json` first and match its kind of writing, length and tone.

## Your inputs
- **Your target list:** `work/v2/targets/<part>.json`. It says exactly which keys you must write: per unit, the
  `sections` (each with `needs`), `items` (readings), `cards` (case cards) and `class_notes_and_problems`, each with
  `needs`. It also gives each case's discussion tier (`main`, `discussed`, `none`), the unit's `main_cases_of_unit`, its
  class-note numbers and its packet text files.
- **Sources you may use, and nothing else:**
  1. The packet text: the `packets` files in your target list (`OCR text/…txt`). Each page's text comes *before* its
     footer line `Page 0NN` (NN = the packet's own page number), after a `=== page K ===` marker (K = PDF page).
     If a page is garbled (OCR noise), re-OCR it: `pdftoppm -f K -l K -r 300 -png "<pdf>" <scratch>/p && tesseract
     <scratch>/p-*.png -` (the `pdfs` entry gives the PDF; use your scratch folder
     a scratch folder outside the repository).
  2. Class notes: `work/txt/class notes__*.txt` (the file name has the class number; use the numbers in
     `class_notes`). Class 26 (review session) is `work/txt/class notes__261207_Class 26 (Review Session).docx.txt`:
     check it for your cases. The notes are the best guide to what matters.
  3. Course handouts in `OCR text/` that are not packets (articles, briefs, orders), only where your unit's class notes
     or packet use them.
- **Never use:** general legal knowledge, prior students' outlines (`Outline/`, `Yale Outline (more recent)/`,
  `work/txt/Outline__*`, `work/txt/Yale*`), the v1 page (`course-concepts.html`), old drafts (`work/data_*.py`,
  `work/v2/summary_*.json`, `card_rules.json`, `overview_*.json`) or the web. If a fact is not in the sources, leave it
  out. For 2025–26 cases use the packet text only. Where the packet and the class notes disagree, follow the packet and
  report it in your final message.

## Output
Write **one JSON file**: the `output` path in your target list (`work/v2/parts/<part>.json`). Shape:
```json
{"<unit id>": {
  "sections": {"<code>": {"summary": "...", "source": "...", "synthesis": "...", "synthesis_source": "..."}},
  "briefs":   {"<item key>": {"Citation and court": "...", "Facts": "...", ..., "Subsequent history": "...", "source": "..."}},
  "shorts":   {"<item key>": {"summary": "...", "source": "..."}},
  "notes":    {"<item key>": {"summary": "...", "source": "..."}},
  "concise":  {"<item or card key>": "..."},
  "roles":    {"<card key>": "establishes"}
}}
```
Section codes are exactly as in the target list (`"A"`, `"A.1"`, `"C.4.a"`, or `"all"` for a unit with no lettered
sections). A card whose key equals an item key shares one `concise` entry. Brief field names, in order:
Citation and court, Facts, Procedural posture, Issue, Arguments of the parties, Rule, Holding, Reasoning, Disposition,
Remedy, Separate opinions, Subsequent history. `source` values look like `"Packet pp. 41–42; Class 2 notes"`.

Then run the checker until it reports 0 problems:
`python3 -I work/v2/check_content.py check work/v2/targets/<part>.json work/v2/parts/<part>.json`
Do not edit any other file.

## What each entry is
- **Section `summary`** (Overview tab): the principles that govern the section's topic, 4–8 sentences, about 90–200
  words. What the law is, stated directly, with the leading cases named.
- **Section `synthesis`** (Synthesis tab; only for `leaf-with-cases`): how the section's cases connect, 4–8 sentences.
  Which case sets the rule, which extends, narrows, applies or overrules it, and what question each later case answers.
  Not a repeat of the summary: Unit 1 section B's summary states the bail rules; its synthesis traces *Stack*'s premise
  through *Bandy* and the modern cases and names the limit *Salerno* later set.
- **Parent section** (`type: parent`): a `summary` only, covering what its sub-sections share.
- **`briefs`** (main cases with their own reading): all 12 fields, each 1–5 sentences (Reasoning may be longer). Use
  "None." for Separate opinions or Subsequent history only when the sources show none.
- **`shorts`** (cases mentioned in class): 3–5 sentences: facts, holding, and the point the class notes make.
- **`notes`** (non-case readings: packet notes, rules, articles, class notes, problem sets): 2–6 sentences on the
  substance. For a class-notes item: the points of law that class covered. For a problem set: what each problem asks.
- **`concise`** (every reading and every card, including undiscussed cases): 1–3 sentences, under 60 words: the key
  facts and the holding or point. This is the collapsible summary on each row and card.
- **`roles`** (main and discussed cards): one of `establishes`, `extends`, `limits`, `overrules`, `applies`,
  `clarifies`, `questions`: the case's role in its section's line.

## Writing rules (the owner set these; the checker enforces some)
- **Substance only.** No logistical or meta commentary: never write about the packet, an excerpt, "the materials",
  the professor, "in class", the class notes, the review session, "this section", tabs or what is missing. Not "The
  packet omits…", "The professor stressed…", "This section has one case". State the point itself: what the professor
  stressed becomes a plain statement of the law or of why the case matters. Sources go only in `source` fields.
- **Main cases only in section prose.** A section `summary` or `synthesis` may name only cases in
  `main_cases_of_unit` (or main cases of other units). Describe other cases without naming them ("a later case held
  that…"). Briefs, shorts, notes and concise entries may name any case.
- **Plain, explicit sentences.** One idea per sentence. No compressed noun phrases ("the occasions finding"). Define
  each term of art in plain words the first time it appears in an entry (indictment, grand jury, venue, vicinage,
  severance, harmless error, peremptory challenge, mistrial, manifest necessity, certiorari, habeas corpus…).
- **Pronouns:** do not use he/she/his/her for judges, Justices, lawyers or the professor; use names or "the Court",
  "the dissent". For parties, follow the packet's own usage or use the name.
- Italicise case names with `<i>…</i>`; `<b>` only for sub-labels inside a long Reasoning field. No other HTML.
  Use typographic quotes (“ ” ’). No Korean text, no personal details, no student names from outlines.
- Exam context (for emphasis, never stated on the page): ~40 true/false + 2 policy essays; habeas, double jeopardy
  (successive prosecution), state cases and the Justices' behind-the-scenes politics are not tested.

## Final message
Report briefly: entries written, checker result, anything you were unsure of (with the packet page), and every
disagreement between the packet and the class notes. Do not paste the content.
