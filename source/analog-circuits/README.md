# Analog circuits sheet

Edit `sheet.html` (figures in `fig/`), then `python3 tools/build.py analog-circuits` (about 4 s). General rules: `../README.md`.

- Limit: 10 pages. Density is set at the end of `extra.css`.
- Box numbers (`page.number`) are automatic. Give every card an `id`, and refer to a box with
  `<a class="ref" href="#id"></a>`; the number is filled in at build time. Never type a box number by hand.
- `card key` = central topic (★), `card exam` = procedure / exam box, `card trap` = pitfalls, `wide` = both columns.
- Figure numbers are those of the lecture booklet.
