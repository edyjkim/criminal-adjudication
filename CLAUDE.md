# Criminal Adjudication study page — handoff for a new session

Owner: a Columbia Law student, "Criminal Adjudication", Fall 2026, Prof. Paul Shechtman. The deliverable is the single
page `course-concepts.html`, published by GitHub Pages at https://edyjkim.github.io/criminal-adjudication/
(repo `edyjkim/criminal-adjudication`, branch `main`, Pages builds from the root; `index.html` redirects to the page).

**Update (2026-12-12): v1 is retired.** The published guide is `v2/course-concepts.html` (+ `v2/print.html` and three PDFs);
`index.html` and the old `course-concepts.html` address are redirects to it. The v1 page moved to
`work/v1/course-concepts.html` and is only the input to the v2 build:
`python3 -I work/v2/build_skeleton.py work/v1/course-concepts.html work/v2/manifest.json v2/course-concepts.html`,
then `sh work/v2/make_pdf.sh`. Where the notes below say `course-concepts.html`, read `work/v1/course-concepts.html`.

**Status (2026-12-11, Mac session): Steps 1 and 2 below are DONE.** The git wipe was force-pushed (main rebuilt
on df58920 without course materials; the old commit may still be reachable by SHA until GitHub purges it). The
provenance review covers all units (Intro–Unit 9); every `wrong`/`misattributed` fix was verified and applied to the
page and the data modules; general-knowledge content carries an "Outside the materials" tag (`work/review/tag_general.py`,
rerunnable); inaccurate general content was rewritten from the materials (records marked `"applied": true`); the summary
is `work/review/REVIEW.md` (`build_review.py` regenerates it). Every unit's data module was checked to rebuild its
Overview and Materials byte-for-byte. View transitions were added (tab fade, drawer slide-out, drawer content swap,
and a sequenced item → Synthesis jump). Only "Open items" below remain, plus the two "Left open" points in REVIEW.md.

Mac notes: the preview server cannot read ~/Desktop (macOS privacy), so open the page as a file:// URL instead;
`work/txt/` was regenerated from the local sources with textutil/pdftotext. The repo belongs to `edyjkim`; push over
HTTPS with that account's gh token if the active gh account or SSH key is a different user.

Earlier instructions, kept for reference: the previous session ran out on another Claude account on 2026-12-10/11 and
listed the steps below for "continue".

---

## On "continue"

### Step 1 — Git wipe (do once; skip if `git log origin/main` no longer contains the commit "Transfer: all course materials and working files")
The transfer commit put the course materials (copyrighted packets, class notes, outlines, OCR text) into the PUBLIC repo
only so the user could clone them. Remove them from the branch history, keep them on disk.

1. `git fetch origin && git status` — the tree should be clean and `main` should equal `origin/main`.
   Note the pre-transfer commit: `BASE=df58920` (message "Fill in all units, add central-only filter and visual hierarchy").
   Confirm with `git log --oneline -3`. If any commit other than the transfer commit (and possibly this handoff's own
   follow-ups) sits on top of BASE, stop and ask the user.
2. Set a repo-local git identity for this account (keep the user's real email out of commits):
   `git config user.name "<GitHub login from: gh api user --jq .login>"` and
   `git config user.email "<id>+<login>@users.noreply.github.com"` (id from `gh api user --jq .id`).
3. Replace `.gitignore` with the post-wipe allow-list (content in "Post-wipe .gitignore" below).
4. Rebuild the branch on BASE without the materials:
   ```
   git reset --soft df58920
   git rm -r --cached -q .
   git add -A
   git status --short   # must show NO files under: Reading Materials/, class notes/, Outline/, Yale Outline (more recent)/, Extra Materials/, OCR text/, work/txt/
   git commit -m "Add handoff notes and working files (no course materials)"
   git push --force-with-lease origin main
   ```
5. Verify: `git ls-tree -r origin/main --name-only` lists only the allow-listed files; the Pages build for the new
   commit finishes (`gh api repos/edyjkim/criminal-adjudication/pages/builds/latest --jq .status` → `built`); the live page loads.
6. Tell the user the wipe is done, and this caveat: GitHub can still serve the old transfer commit by its SHA for a while
   (unreferenced objects are not purged immediately). A full purge needs GitHub Support ("remove cached views / unreferenced
   objects") or deleting and recreating the repo. Offer that as an option; don't do it unasked.

Everything that was pushed stays on disk after the wipe (it is just untracked and ignored), so the work below still has
all its sources.

### Step 2 — Finish the content review (provenance)
Goal set by the user: "do a thorough review of the contents that have been written to validate the contents. Check where
the information came from and flag those that came from general knowledge, rather than the materials provided."

Done: Units 3–9 reviewed by six agents following `work/review/REVIEW_BRIEF.md`. Results in `work/review/flags_*.json`
(one record per claim: unit, key = the page's `data-key` or `card`/`overview`, item, field, claim, verdict, source, note,
fix) and human summaries `work/review/report_*.md`. Verdicts: `wrong`, `misattributed`, `general`, `outline`
(only in a prior student's outline), and `packet`/`class`/`extra` (supported; mostly clearing false automated flags).
Totals so far: about 26 wrong, 17 misattributed, about 130 general.

Remaining, in order:
1. **Review Intro, Unit 1 and Unit 2** (the agent for these was stopped with no output). Same brief; output
   `work/review/flags_intro-u1-u2.json`. Subagents cannot write `.md` files in this harness — have them return the
   report text in their final message and save it yourself as `work/review/report_intro-u1-u2.md`.
   `work/review/prov.json` is the automated pass (regenerate with `python -I work/review/provenance.py course-concepts.html "OCR text" work/txt work/review/prov.json` if the page changed).
2. **Apply the `wrong` and `misattributed` fixes** to `course-concepts.html` (each record has a `fix`). Verify each fix
   against the cited packet page before applying — the reviewers were careful but are not infallible; one fix
   (u6 jackson-brady: Brady's § 2255 motion was filed in 1967, before Jackson) comes from general knowledge, and one
   item (u6 alvarez procedural posture) is marked "verify before relying on it". The page is the source of truth now;
   when the changed text lives in a Materials item, also patch the same string in `work/data_*.py` so a unit rebuild
   would not undo it.
3. **Mark general-knowledge content on the page** (the user asked for flags). No design was agreed yet. Suggested:
   a small muted mono tag "Outside the materials" on each brief field / summary / card that holds a `general` or
   `outline` claim, with the reviewer's note as a tooltip, plus one line in each Materials note explaining the tag.
   Also correct basis notes the reviewers marked `misattributed`. Show the user one example before rolling out to all
   units if the design is not obvious.
4. Write `work/review/REVIEW.md` combining all reports (counts per unit, every wrong item and its fix, general items by
   item), verify the page (see "Checks"), commit, and push — the live site currently shows the errors, and the user
   asked on 2026-12-10 for everything to be pushed.

### Step 3 — Report, and mention what's left
After step 2: report results (counts, worst errors fixed). Then mention, once, the open items below; don't start them
unasked.

## Open items (not yet approved — mention, don't start)
- **Visual hierarchy pass 3: DONE (2026-12-12).** The sidebar rail marks the current section (`aria-current="location"`,
  red bar; an IntersectionObserver on the top 30% of the viewport), and the drawer's brief field labels are small sans
  headings with rules and more space between fields.
- **Peripheral rule question** (asked once; the user passed over it — do not ask again unless they bring it up):
  Class 26 notes say the professor won't test "anything not discussed in class". Under the approved rule, 72
  assigned-but-undiscussed readings are still "central".

---

## Files
- `course-concepts.html` — the page (single file, inline CSS/JS). `index.html`, `README.md`.
- `work/` — working files (tracked after the wipe, except `work/txt/`):
  - `build_unit.py PAGE UID work/data_UID.py` — builds one unit's Materials panel (and Overview, synthesis-card
    additions via `SYN_ADD`) from a data module. `data_u4.py` merges `data_u4a.py` + `data_u4b.py`.
    `u6_data.py` is Unit 6's data. Data modules define `B` (12-field briefs), `ITEMS` (groups courts/books/commentary/
    lectures/problems), optional `SYN_ADD`, `OVERVIEW`.
  - `tier.py PAGE "OCR text"` — tags every materials item central/peripheral and re-adds the per-list switch. **Rerun
    after every `build_unit.py` run.** Rules: central = assigned in the syllabus (not "skim") OR the item's source line
    cites a Class OR it is class notes; peripheral otherwise; Unit 9 (habeas) and the Unit 7 successive-prosecution items
    (`EXCLUDE` set) are forced peripheral; state-court cases stay central with a "State case" tag.
  - `review/` — provenance review (above). `AGENT_BRIEF.md` — the brief used to write unit data (writing rules).
  - `ocr/` — OCR helpers. `pg.py FILE START END` prints packet pages by footer number; `force.py` force-OCRs PDF pages.
    They need a venv: `python -m venv work/ocrenv` then `work/ocrenv/Scripts/pip install pymupdf rapidocr onnxruntime numpy`.
  - `txt/` — older text extraction of every source file, including class notes (`class notes__*.txt`) and prior outlines.
  - `synthesis.txt` + `build_synthesis.py` — original source of the Synthesis tab (the page has since been edited
    directly; do not regenerate the synthesis from it).
  - `backup-before-hierarchy.html` — the page before the visual-hierarchy passes.
- Course sources (local only after the wipe): `Reading Materials/` (unit packets + 2 syllabus TOCs), `class notes/`
  (26 .docx), `Extra Materials/`, `Outline/` and `Yale Outline (more recent)/` (prior students' outlines — NOT course
  materials), `OCR text/` (full OCR of every packet; page numbers are the packet's own footers), `INDEX.md` (map).
- `.claude/launch.json` — preview server "concepts" (python http.server on 8765). Add `?v=N` to the URL to bust cache.

## Checks after any page change (run in the browser preview)
No duplicate ids; every `a[href^="#"]` resolves; every `.mitem[data-kind=Case]` has an `a.goto` to `#c-…`; 10 Overview
tabs render; the central-only switch hides `[data-tier=peripheral]` and updates counts. Search the page for the user's
email and local paths before pushing; no Korean text on the page.

## Rules the user set (keep following them)
- **Readability:** plain, explicit sentences; define each term of art in plain words the first time it appears (cert,
  amicus, harmless error, ACCA, bifurcation…); no compressed noun phrases like "the occasions finding"; one idea per sentence.
- **Grounding:** content must come from the course materials; anything from general knowledge must be disclosed (basis
  notes) — that is what the review is enforcing. Key themes only with strong support in class notes and materials.
  2025–26 cases: packet text only.
- **Exam:** ~40 true/false + 2 policy essays, 2½ hours. Not on the exam: habeas, successive prosecutions (double
  jeopardy), state cases, the justices' behind-the-scenes politics, anything not discussed in class (Classes 23, 24, 26).
- **Page design:** light mode only, off-white #f7f6f2 / off-black #1d1c1a, IBM Plex Sans + Plex Mono, 2px radii. Role
  chips colour-coded (establishes green, extends blue, limits amber, overrules solid red, others grey). Type: use only the
  `--s-xs/sm/md/lg/xl` scale; uppercase mono labels = `--s-xs`, letter-spacing 0.08em; weights 400/500/600 only (no 700).
  Hierarchy: unit band (dark rule, red "Unit N", ~2.4rem title) > sans tabs > 20px section headings > 16px item titles >
  16px body > 12px grey mono metadata. The generic `section {display:grid}` rule means nested sections need `display:block`.
- **Materials:** five labels (From the courts / On the books / Commentary / Lectures / Problems and hypos), packet order;
  cases get the 12-part brief (Citation and court, Facts, Procedural posture, Issue, Arguments, Rule, Holding,
  Reasoning, Disposition, Remedy, Separate opinions, Subsequent history) in the side drawer. Every case in Materials must
  have its own synthesis card (`#c-<key>`); non-case items link to their doctrinal line ("Related line"). Keep the user's
  smooth-scroll + yellow flash on Synthesis links.
- **Git:** commit messages end with `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>` (or the current model's
  attribution line); noreply identity only. After the wipe, never commit course materials again.
- The old claude.ai artifact (NSRdLfDXfkefnzmrR6ESyW) belongs to the previous account; GitHub Pages is the published copy now.

## Post-wipe .gitignore
```
# Allow-list: the page, handoff notes and working files. Course materials stay local.
/*
!/.gitignore
!/index.html
!/course-concepts.html
!/README.md
!/CLAUDE.md
!/work/
/work/txt/
/work/ocrenv/
!/.claude/
/.claude/*
!/.claude/launch.json
__pycache__/
```
