R = {3: [(355.3, 216.9, 384.0, 229.3, 'בתיבה 5.2.'), (204.6, 755.4, 234.0, 768.9, 'תיבה 7.7).')],
     9: [(501.2, 520.6, 532.3, 534.1, '3.4 ו-4.5.'), (389.0, 546.1, 436.5, 559.6, '5.5, 5.6 ו-6.4.')]}
pages = []
for i in range(10):
    it = []
    for x0, y0, x1, y1, t in R.get(i, []):
        it.append(f'<div style="position:absolute;left:{x0-0.3}pt;top:{y0+0.3}pt;width:{x1-x0+0.6}pt;height:{y1-y0-0.6}pt;background:#fff"></div>')
        it.append(f'<div style="position:absolute;right:{594.96-x1:.2f}pt;top:{y0}pt;line-height:{y1-y0:.1f}pt;white-space:nowrap">{t}</div>')
    pages.append('<section class="pg">' + ''.join(it) + '</section>')
open('refs.html', 'w', encoding='utf8').write(f'''<!DOCTYPE html><html lang="he" dir="rtl"><head><meta charset="utf-8">
<link rel="stylesheet" href="/home/claude/build/common.css">
<style>body{{height:auto;overflow:visible}} .pg{{position:relative;width:594.96pt;height:841.92pt;break-after:page;overflow:hidden}}</style></head><body>{"".join(pages)}</body></html>''')
