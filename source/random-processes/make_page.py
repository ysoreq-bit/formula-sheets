"""Builds the pinned quick-access page from sheet.pdf (content is taken as is, nothing is edited).
usage: python3 make_page.py sheet.pdf OUT_DIR   -> OUT_DIR/index.html, OUT_DIR/pages/NN.png, OUT_DIR/sheet.pdf
needs: poppler (pdftoppm), pip install pypdf pillow"""
import datetime, glob, html, json, os, re, shutil, subprocess, sys
from zoneinfo import ZoneInfo
import pypdf
from PIL import Image
pdf, out = sys.argv[1], sys.argv[2]
shutil.rmtree(os.path.join(out, 'pages'), ignore_errors=True)
os.makedirs(os.path.join(out, 'pages'))
r = pypdf.PdfReader(pdf)
W, H = map(float, (r.pages[0].mediabox.width, r.pages[0].mediabox.height))
subprocess.run(['pdftoppm', '-r', '220', '-png', pdf, os.path.join(out, 'pages', 'p')], check=True)
for i, f in enumerate(sorted(glob.glob(os.path.join(out, 'pages', 'p-*.png'))), 1):
    Image.open(f).convert('RGB').quantize(128, dither=Image.Dither.NONE).save(os.path.join(out, 'pages', f'{i:02}.png'))
    os.remove(f)
shutil.copyfile(pdf, os.path.join(out, 'sheet.pdf'))
dests = {k.lstrip('/'): [r.get_destination_page_number(d) + 1, round(1 - float(d.top) / H, 4)] for k, d in r.named_destinations.items()}
pages = ''
for i, p in enumerate(r.pages, 1):
    links = ''
    for a in p.get('/Annots') or []:
        a = a.get_object(); d = str(a.get('/Dest') or a.get('/A', {}).get('/D', '')).lstrip('/')
        if d not in dests: continue
        x0, y0, x1, y1 = map(float, a['/Rect']); x0, x1 = sorted((x0, x1)); y0, y1 = sorted((y0, y1))
        links += (f'<a href="#{html.escape(d)}" aria-label="מעבר {"לפרק " + d[2:] if d.startswith("ch") else "לתיבה"}" style="left:{x0/W:.2%};top:{1-y1/H:.2%};'
                  f'width:{(x1-x0)/W:.2%};height:{(y1-y0)/H:.2%}"></a>')
    pages += f'<section id="p{i}"><img src="pages/{i:02}.png" alt="עמוד {i}" width="1819" height="2573"{"" if i < 3 else " loading=lazy"}>{links}</section>\n'
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sheet.html'), encoding='utf-8').read()
opts, n = '<option value="p1">תחילת הדף</option>', 0
for part, title in re.findall(r'<div class="part[^>]*>(.*?)</div>|<h2 [^>]*>(.*?)</h2>', src):
    if part:
        opts += ('</optgroup>' if n else '') + f'<optgroup label="{part}">'
    else:
        n += 1
        opts += f'<option value="ch{n}">{re.sub("<[^>]+>", "", re.sub(r"<span class=.lec.*", "", title)).strip()}</option>'
opts += '</optgroup>'
assert n and all(f'ch{k}' in dests for k in range(1, n + 1)), 'chapter ids ch1, ch2... do not match the PDF'
date = datetime.datetime.fromtimestamp(os.path.getmtime(pdf), ZoneInfo('Asia/Jerusalem')).strftime('%-d.%-m.%Y')
t = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'page_template.html'), encoding='utf-8').read()
for k, v in {'@@PAGES@@': pages, '@@OPTS@@': opts, '@@DATE@@': date, '@@DESTS@@': json.dumps(dests), '@@N@@': str(len(r.pages))}.items():
    t = t.replace(k, v)
open(os.path.join(out, 'index.html'), 'w', encoding='utf-8').write(t)
print('pages:', len(r.pages), 'links ok, date', date)
