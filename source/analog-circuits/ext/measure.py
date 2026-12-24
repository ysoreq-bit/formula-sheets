import sys, subprocess, json
sys.path.insert(0,'/home/claude/build/ext'); from snips import SN
W = 275.2 - 9.5
secs=[]
for k,(kind,html) in SN.items():
    if len(sys.argv)>1 and k not in sys.argv[1:]: continue
    inner = f'<ul style="margin:0;padding-right:10pt">{html}</ul>' if kind=='ul' else html
    secs.append(f'<section class="pg"><div style="position:absolute;right:20pt;top:20pt;width:{W}pt">{inner}</div></section>')
doc=f'''<!DOCTYPE html><html lang="he" dir="rtl"><head><meta charset="utf-8">
<link rel="stylesheet" href="/home/claude/pdfwork/web/node_modules/katex/dist/katex.min.css">
<link rel="stylesheet" href="/home/claude/build/common.css">
<style>body{{height:auto;overflow:visible}} .pg{{position:relative;width:594.96pt;height:841.92pt;break-after:page}}</style></head><body>{"".join(secs)}</body></html>'''
open('/home/claude/build/ext/m.src.html','w',encoding='utf8').write(doc)
