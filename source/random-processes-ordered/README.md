# דף נוסחאות לפי סדר עבודה — מבוא לתהליכים אקראיים

A second arrangement of the `random-processes` sheet, asked for by its owner on 24.12.2026. The original sheet, `source/random-processes`, is unchanged and still the main one until the owner chooses.

- **Part א, concepts** (ch. 1–10): definitions, properties, theorems. **Part ב, methods** (ch. 11–15): what to do, by what the question asks. **Part ג, extra** (ch. 16–18): tables, known examples, and the "לא נלמד" results.
- **Inside every part the order is the order of teaching, with connected topics grouped** (asked for 25.12.2026; e.g. the Gaussian process sits with the Gaussian vector). The lecture numbers on the part א chapter bands come from the topic map and the lecture 9 summary. Put a new topic in its place in that order, unless it belongs to an existing group.
- Each fact is written once; other places point to its box with `<a class="ref" href="#id"></a>` (automatic page.box numbers, from `<!-- number-cards -->`). Do not add a fact in two places.
- Results not found in lectures 1–9 / tutorials 1–10 go in ch. 18, where the box title carries the label. A labelled tip inside a method keeps its own label.
- There is no pitfalls chapter: each pitfall sits next to the formula it is about.
- Until one arrangement is chosen, a content change must be made in both sheets.
- Build: `python3 tools/build.py random-processes-ordered`. Format rules: `source/README.md` and `source/random-processes/README.md`.
