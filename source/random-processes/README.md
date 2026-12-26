# דף נוסחאות — מבוא לתהליכים אקראיים

The only editable source of the course formula sheet (Hebrew). Built PDF: `random-processes.pdf` at the root of the repo. **How to edit and build: `source/README.md`.**

## The fixed format of this course's sheets (chosen by Yotam, 25.12.2026)
This arrangement replaced the earlier topic-by-topic one. Keep it for every update and for any new help sheet in this course.

1. **Page 1, task index** "מה מבקשים בשאלה?": question wording, first move, method box, concept box. Then a chapter list by part.
2. **חלק א, מושגים והגדרות** (blue): definitions, properties, theorems.
3. **חלק ב, שיטות** (brown): what to do, by what the question asks.
4. **חלק ג, אקסטרה** (grey): tables, known examples, and the results that were not taught.
5. **Order inside every part = the order the course taught things, with connected topics grouped** (e.g. the Gaussian process sits with the Gaussian vector). The index rows follow the same order. Part א chapter bands carry the lecture numbers (`<span class="lec">`).
6. **Each fact is written once.** Other places point to its box: `<a class="ref" href="#box-id"></a>` becomes page.box automatically (`<!-- number-cards -->`). Every card needs an `id`.
7. **No pitfalls chapter:** a pitfall sits next to the formula it is about (`<li class="warn">`).
8. Each part starts a new page (`<div class="part pa|pb|pc">`), and its `h2` has the same class.

Where new material goes: a definition or theorem in part א, in its teaching place or its existing group; a procedure in part ב; an example or table in part ג; and an index row if it answers a new kind of question.

## Rules for the content
- **Yotam approves additions before they are made.**
- No references to homework assignments. Add the general tool, never the homework claim.
- `req` (red, "דרישות") under a formula: its conditions. Omit when self-evident from the title or notation, or purely technical.
- `why` (green, "כותבים"): the one-line justification to copy in the exam ("X, ולכן Y"). Grading rules behind it: https://claude.ai/artifact/9G1VhdUPAuC6p1A5R68ZLm
- `<span class="ext"></span>` writes the grey label "לא נלמד": true, but not found in the summaries of lectures 1–10 / tutorials 1–10, so prove it briefly and do not cite it. Homework and recordings were not checked. These results are in the last chapter, where the box title carries the label; a labelled tip inside another box keeps its own. When a lecture covers one, move it to its place in part א and drop the label.
- `card key` = ★ central topic; `card exam` = light-blue procedure.
- "PSD" means power spectral density; for matrices the sheet says "חיובית למחצה".
- Yotam prefers general "what it is" / "how to answer this type of question" boxes, concise.
- No general exam-advice boxes (how to approach a question, time budget, answer layout): Yotam had them removed (26.12.2026) because they are not read while solving.

## Files
- `sheet.html`: the source. `extra.css`: this sheet's own style, on top of `tools/sheet.css`.
- `make_page.py` + `page_template.html`: make the pinned page below. They need chapter ids `ch1`, `ch2`... in order: renumber the ids and links when a chapter is added.

## Pinned quick-access page: republish after EVERY sheet update
Yotam opens the sheet through a pinned private artifact: https://claude.ai/artifact/YW8gFzX51uu3RfZ7DKKNFu (slug `ff1c994c-dcd7-4c6c-bf11-e92a9d729044`). It does not update by itself. Never create a second one: the link must not change.
1. `python3 source/random-processes/make_page.py random-processes.pdf /mnt/project-files/formula-sheet-page` (needs poppler, pypdf, pillow).
2. `get_artifact` for the live version, then `publish_files` with that slug and base_version: `index.html`, `sheet.pdf`, and every `pages/NN.png`. If the page count dropped, put the leftover `pages/NN.png` in `remove`.
3. `list_files` and check that the served `sheet.pdf` has the same sha256 as `random-processes.pdf`.

## Pitfalls when editing
- No Hebrew inside `\text{}`. `\lt` for `<` in math. No `\tag{}`: write `\qquad(n)`.
- Implication arrows between two Latin words flip in Hebrew lines: write "גורר" / "לא גורר", or ⟸ / ⇍ between Hebrew words. Look at the rendered line.
- Patching with Python: raw strings for LaTeX; triple quotes for Hebrew with an apostrophe (צ'רנוף).
- Long formulas: `\begin{gathered}..\\..\end{gathered}`.
- Convention: lectures 5 and 8 use R_xy(τ)=E[x_t y_{t+τ}]; tutorials and lecture 7 use R_XY(τ)=E[X(t+τ)Y(t)]. Wiener H = S_YX/S_Y in the lecture-5 convention (= S_xy/S_y in the lecture-7 one).
- White-noise normalization varies (N0·δ or N0/2·δ): see the conventions box. Lecture 8's echo example uses R_n = N0·δ.

## State
Through lecture 10 and tutorial 10, 16 pages, 18 chapters. The arrangement before 25.12.2026 is in the git history only (`git log -- source/random-processes/sheet.html`).
