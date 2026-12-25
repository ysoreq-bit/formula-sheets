# Source of the formula sheets

One folder per course. `source/<course>/sheet.html` is the **only** source of `<course>.pdf`; never edit a PDF directly.

## Quick edit (the normal case)

1. `git pull`, then find the place: `grep -n "<h2\|<h4" source/<course>/sheet.html`. Read only that card or chapter, not the whole file.
2. Change only the lines that need changing.
3. Build and look only at the changed page:
   ```
   npm ci --prefix tools --silent && pip install -q pypdf    # once per session
   python3 tools/build.py <course>                            # seconds
   pdftoppm -r 90 -png -f P -l P <course>.pdf /tmp/pg
   ```
4. Update the date in the root `README.md` table, commit `sheet.html` and the PDF together, push to `main`.

If only the source is pushed (for example an edit on github.com), the workflow `.github/workflows/build.yml` builds the PDF and commits it. The PDF names must not change: people hold links to them.

## Format

- HTML body with TeX: `$inline$`, `$$display$$`. `<` inside math is `\lt`. No Hebrew inside `\text{}`. No `\tag{}`.
- Shared look: `tools/sheet.css` (affects every course). Course-only rules: `source/<course>/extra.css`.
- Card sheets: `<h2 id="chN">` band, then `<div class="cols">` with `<div class="card">`; `key` = central topic (★), `exam` = procedure / exam box.
- Items: `<ul class="b"><li><b>name:</b> $formula$</li></ul>`, steps `<ol class="s">`, tables `<table class="t">`, conditions `<div class="req">`, citable reason `<div class="why">`.
- An LTR expression that is not TeX, inside Hebrew: `<bdi>f = O(g)</bdi>`.
- Implication arrows in Hebrew text point left (`⇐`), or write "גורר".
- This repo is public: no names, IDs, scans of exams or books.

Automatic box numbers: a sheet that starts with `<!-- number-cards -->` (analog circuits) gets `page.number` badges on every card that has an `id`; refer to a box with `<a class="ref" href="#id"></a>`.

Friends listed in `FRIENDS` in `.github/workflows/friends-auto-merge.yml` publish without review, but only inside `community/<course>/<their GitHub username>/` (checked every 15 minutes). Their pull requests to any other file wait for the owner. That folder belongs to them: do not edit it.
