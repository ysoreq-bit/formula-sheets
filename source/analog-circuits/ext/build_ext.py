import sys, json
sys.path.insert(0,'/home/claude/build/ext'); from snips import SN
H = json.load(open('/home/claude/build/ext/h.json'))
BLUE = '#1B3FA8'; GRAY = '#9AA3B5'
# (page_idx, snippet, x0, y0, x1, y1_old, color, width, radius)
RED = '#C2392B'
# (page_idx, snippet, x0, y0, x1, y1_old, color, width, radius, strip_color)
EXT = [
 (4, 'A51', 303.0, 39.75, 578.25, 326.25, BLUE, 1.5, 2.25, '#fff'),
 (4, 'S56', 303.0, 482.25 + H['d5'], 578.25, 736.5 + H['d5'], BLUE, 1.5, 2.25, '#fff'),
 (5, 'A63', 18.0, 183.75, 293.25, 370.5, BLUE, 1.5, 2.25, '#fff'),
 (5, 'A64', 17.625, 373.875 + H['d6'], 293.625, 705.375 + H['d6'], GRAY, 0.75, 2.625, '#fff'),
 (0, 'A15', 17.625, 343.875, 293.625, 466.875, GRAY, 0.75, 2.625, '#fff'),
 (0, 'S14', 302.625, H['top14'], 578.625, H['top14'] + 167.25, GRAY, 0.75, 2.625, '#fff'),
 (9, 'S103', 17.625, 339.375, 293.625, 539.625, RED, 0.75, 2.625, '#FFF1F0'),
]
BARS = {0: [(392.2, 61.5, 76.2, 'כלים כלליים: מודלים, dB, מגברים, משוב'), (533.1, 609.0, 623.7, 'הדיודה')],
        2: [(457.3, 328.5, 343.2, 'טרנזיסטור ביפולרי (BJT)')],
        4: [(524.1, 20.3, 35.0, 'MOSFET')],
        5: [(500.2, 165.0, 179.7, 'זוג דיפרנציאלי')],
        6: [(442.0, 20.3, 35.0, 'תגובת תדר וקיבולים פנימיים')],
        7: [(530.8, 20.3, 35.0, 'מתנדים')],
        8: [(510.3, 20.3, 35.0, 'מגברי הספק'), (472.5, 360.8, 375.5, 'מגבר שרת (Op-Amp)')],
        9: [(447.2, 320.3, 335.0, 'השוואות, מלכודות וטיפים')]}
newrects = {}
pages = []
for pi in range(10):
    items = []
    svg = []
    for (pno, key, x0, y0, x1, y1, col, w, r, sc) in EXT:
        if pno != pi: continue
        h = H[key]; top = y1 - 1.5; Y1 = top + h + 2.5
        newrects[key] = [x0, y0, x1, Y1]
        items.append(f'<div style="position:absolute;left:{x0-w-0.6:.2f}pt;top:{y1-r-1.2:.2f}pt;width:{x1-x0+2*w+1.2:.2f}pt;height:{r+w+1.8:.2f}pt;background:{sc}"></div>')
        if sc != '#fff': items.append(f'<div style="position:absolute;left:{x0+0.4:.2f}pt;top:{y1:.2f}pt;width:{x1-x0-0.8:.2f}pt;height:{(y1-1.5+h+2.5)-y1-0.4:.2f}pt;background:{sc}"></div>')
        kind, html = SN[key]
        inner = f'<ul style="margin:0;padding-right:10pt">{html}</ul>' if kind=='ul' else html
        items.append(f'<div style="position:absolute;left:{x0+4.75:.2f}pt;top:{top:.2f}pt;width:{275.2-9.5}pt">{inner}</div>')
        svg.append(f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{Y1-y0}" rx="{r}" ry="{r}" fill="none" stroke="{col}" stroke-width="{w}"/>')
    for (bx0, by0, by1, t) in BARS.get(pi, []):
        items.append(f'<div style="position:absolute;left:{bx0-3:.1f}pt;top:{by0+1.6:.1f}pt;width:{576-bx0+3:.1f}pt;height:{by1-by0-2.4:.1f}pt;background:{BLUE}"></div>')
        items.append(f'<div style="position:absolute;right:{594.96-574.5:.2f}pt;top:{by0:.1f}pt;line-height:{by1-by0:.1f}pt;font-size:10pt;font-weight:700;color:#fff;white-space:nowrap">{t}</div>')
    s = f'<svg style="position:absolute;left:0;top:0" width="594.96pt" height="841.92pt" viewBox="0 0 594.96 841.92">{"".join(svg)}</svg>' if svg else ''
    pages.append('<section class="pg">' + ''.join(items) + s + '</section>')
doc = f'''<!DOCTYPE html><html lang="he" dir="rtl"><head><meta charset="utf-8">
<link rel="stylesheet" href="/home/claude/pdfwork/web/node_modules/katex/dist/katex.min.css">
<link rel="stylesheet" href="/home/claude/build/common.css">
<style>body{{height:auto;overflow:visible}} .pg{{position:relative;width:594.96pt;height:841.92pt;break-after:page;overflow:hidden}}</style></head><body>{"".join(pages)}</body></html>'''
open('/home/claude/build/ext/ext.src.html', 'w', encoding='utf8').write(doc)
json.dump(newrects, open('/home/claude/build/ext/newrects.json', 'w'))
print(newrects)
