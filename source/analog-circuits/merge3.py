import sys
from pypdf import PdfReader, PdfWriter
base = PdfReader(sys.argv[1]); w = PdfWriter()
ov = {int(a.split('=')[0]): a.split('=')[1] for a in sys.argv[3:]}
for i, p in enumerate(base.pages):
    if i in ov: p.merge_page(PdfReader(ov[i]).pages[0])
    w.add_page(p)
w.write(sys.argv[2])
