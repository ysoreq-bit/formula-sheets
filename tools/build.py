"""Build the formula-sheet PDFs: source/<course>/sheet.html -> <course>.pdf

usage: python3 tools/build.py [course ...]      (no argument = every course)
needs: node, Google Chrome/Chromium, pip install pypdf, and once: npm ci --prefix tools
sheet.html is an HTML body with TeX in $..$ / $$..$$. tools/sheet.css is shared;
an optional source/<course>/extra.css is added after it.
"""
import json, os, re, shutil, subprocess, sys, tempfile, time
from pathlib import Path
from pypdf import PdfReader

TOOLS = Path(__file__).resolve().parent
ROOT = TOOLS.parent
MATH = re.compile(r'\$\$(.+?)\$\$|\$(.+?)\$', re.S)
CHROME = os.environ.get('CHROME') or next(
    (p for p in map(shutil.which, ('google-chrome', 'google-chrome-stable', 'chromium', 'chromium-browser')) if p), None)


def render_math(body, course):
    import html
    items = [{'tex': html.unescape((m[1] or m[2]).strip()), 'display': m[1] is not None} for m in MATH.finditer(body)]
    r = subprocess.run(['node', str(TOOLS / 'tex2svg.js')], input=json.dumps(items), capture_output=True, text=True, cwd=TOOLS)
    if r.returncode:
        sys.exit(r.stderr)
    svgs, errors = iter(json.loads(r.stdout)), []

    def put(m):
        svg = next(svgs)
        if 'data-mjx-error' in svg or 'merror' in svg:
            errors.append(m[0][:120])
        svg = re.sub(r'(-?\d*\.?\d+)ex', lambda x: f'{float(x[1]) * 0.45:.4f}em', svg)
        return f'<div class="dm">{svg}</div>' if m[1] is not None else f'<span class="m">{svg}</span>'

    body = MATH.sub(put, body)
    for e in errors:
        print(f'{course}: TeX error: {e}', file=sys.stderr)
    return body, bool(errors)


def print_pdf(body, css, src, out):
    fonts = ''.join(f'<link rel="stylesheet" href="{(TOOLS / "node_modules/@fontsource/heebo" / f"{w}.css").as_uri()}">' for w in (400, 700))
    page = (f'<!doctype html><html lang="he" dir="rtl"><head><meta charset="utf-8"><base href="{src.as_uri()}/">'
            f'{fonts}<style>{css}</style></head><body>{body}</body></html>')
    with tempfile.TemporaryDirectory() as tmp:
        f = Path(tmp, 'page.html')
        f.write_text(page, encoding='utf-8')
        subprocess.run([CHROME, '--headless=new', '--no-sandbox', '--disable-gpu', '--no-pdf-header-footer',
                        '--allow-file-access-from-files', '--disable-background-networking', f'--user-data-dir={tmp}/p',
                        '--virtual-time-budget=8000', f'--print-to-pdf={out}', f.as_uri()],
                       check=True, capture_output=True, timeout=180)


def build(course):
    t, src = time.time(), ROOT / 'source' / course
    css = (TOOLS / 'sheet.css').read_text(encoding='utf-8')
    if (src / 'extra.css').exists():
        css += (src / 'extra.css').read_text(encoding='utf-8')
    body, bad = render_math((src / 'sheet.html').read_text(encoding='utf-8'), course)
    out = ROOT / f'{course}.pdf'
    print_pdf(body.replace('href="#', 'data-page="00" href="#'), css, src, out)
    if 'href="#' in body:                       # second pass: real page numbers in the index
        reader = PdfReader(out)
        pages = {k.lstrip('/'): reader.get_destination_page_number(d) + 1 for k, d in reader.named_destinations.items()}
        body = re.sub(r'href="#([^"]+)"', lambda m: f'data-page="{pages.get(m[1], "?")}" href="#{m[1]}"', body)
        print_pdf(body, css, src, out)
    print(f'{course}: {len(PdfReader(out).pages)} pages, {time.time() - t:.1f}s')
    return bad


if __name__ == '__main__':
    todo = sys.argv[1:] or sorted(p.parent.name for p in (ROOT / 'source').glob('*/sheet.html'))
    sys.exit(any([build(c) for c in todo]))
