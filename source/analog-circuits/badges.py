import json
boxes = json.load(open("boxes.json"))
red = {("10", 3)}
pages = []
for pg in sorted(boxes, key=int):
    items = []
    for i, b in enumerate(boxes[pg], 1):
        x0, y0, x1, y1 = b["rect"]
        col = "#C2392B" if (pg, i) in red else "#1B3FA8"
        items.append(f'<div class="bd" style="left:{x0+4:.1f}pt; top:{y0+3.4:.1f}pt; background:{col};">{pg}.{i}</div>')
    pages.append('<section class="pg">' + "".join(items) + "</section>")
html = f'''<!DOCTYPE html><html lang="he"><head><meta charset="utf-8">
<link rel="stylesheet" href="/home/claude/build/common.css">
<style>
body {{ height:auto; overflow:visible; direction:ltr; }}
.pg {{ position:relative; width:594.96pt; height:841.92pt; page-break-after:always; break-after:page; overflow:hidden; }}
.bd {{ position:absolute; color:#fff; font-family:Heebo; font-weight:700; font-size:7.4pt; line-height:9pt; height:9pt; padding:0 3.2pt; border-radius:4.5pt; }}
</style></head><body>{"".join(pages)}</body></html>'''
open("badges.html", "w", encoding="utf8").write(html)
