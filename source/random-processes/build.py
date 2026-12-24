"""Hebrew PDF builder: HTML body with $..$ / $$..$$ TeX -> MathJax SVG -> WeasyPrint.
usage: python3 build.py body.html out.pdf [style.css]"""
import json, re, subprocess, sys, os
from weasyprint import HTML
HERE = os.path.dirname(os.path.abspath(__file__))
src, out = sys.argv[1], sys.argv[2]
cssf = sys.argv[3] if len(sys.argv) > 3 else os.path.join(HERE, 'style.css')
body = open(src, encoding='utf-8').read()
pat = re.compile(r'\$\$(.+?)\$\$|\$(.+?)\$', re.S)
items = [{'tex': (m.group(1) or m.group(2)).strip(), 'display': m.group(1) is not None} for m in pat.finditer(body)]
env = dict(os.environ, MJ_DIR=os.environ.get('MJ_DIR', os.path.join(HERE, 'mj')))
res = subprocess.run(['node', os.path.join(HERE, 'tex2svg.js')], input=json.dumps(items), capture_output=True, text=True, env=env)
if res.returncode: sys.exit(res.stderr)
svgs = iter(json.loads(res.stdout))
def ex2em(svg): return re.sub(r'(-?\d*\.?\d+)ex', lambda m: f'{float(m.group(1))*0.45:.4f}em', svg)
def rep(m):
    svg = ex2em(next(svgs))
    if 'data-mjx-error' in svg or 'merror' in svg: print('TeX error:', m.group(0)[:90], file=sys.stderr)
    return f'<div class="dm">{svg}</div>' if m.group(1) is not None else f'<span class="m">{svg}</span>'
body = pat.sub(rep, body)
css = open(cssf, encoding='utf-8').read()
HTML(string=f'<!doctype html><html lang="he" dir="rtl"><head><meta charset="utf-8"><style>{css}</style></head><body>{body}</body></html>',
     base_url=os.path.dirname(os.path.abspath(src))).write_pdf(out)
print('wrote', out)
