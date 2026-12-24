"""Install the Heebo font as 'HeeboX' (Hebrew+Latin merged) for the formula-sheet build.
usage: (cd /tmp && npm i @fontsource/heebo) ; python3 setup_fonts.py /tmp/node_modules/@fontsource/heebo/files
WeasyPrint garbles text when two embedded fonts share a PostScript name, so the Hebrew and Latin
subsets are merged into one font per weight and renamed."""
import os, sys, subprocess
from fontTools.ttLib import TTFont
from fontTools.merge import Merger
src = sys.argv[1]; dst = os.path.expanduser('~/.fonts'); os.makedirs(dst, exist_ok=True)
names = {'400': 'Regular', '500': 'Medium', '700': 'Bold'}
for w, name in names.items():
    parts = []
    for sub in ('hebrew', 'latin'):
        t = TTFont(os.path.join(src, f'heebo-{sub}-{w}-normal.woff')); t.flavor = None
        p = f'/tmp/heebo-{sub}-{w}.ttf'; t.save(p); parts.append(p)
    m = Merger().merge(parts)
    fam = 'HeeboX Medium' if w == '500' else 'HeeboX'
    for rec in m['name'].names:
        if rec.nameID in (1, 16): rec.string = fam
        if rec.nameID in (2, 17): rec.string = name
        if rec.nameID == 4: rec.string = 'HeeboX ' + name
        if rec.nameID == 6: rec.string = 'HeeboX-' + name
    m['OS/2'].usWeightClass = int(w)
    m.save(os.path.join(dst, f'HeeboX-{name}.ttf'))
subprocess.run(['fc-cache', '-f'])
print('installed HeeboX into', dst)
