import sys
from pypdf import PdfReader, PdfWriter
base = PdfReader(sys.argv[1]); ov = PdfReader(sys.argv[2])
w = PdfWriter()
for p, o in zip(base.pages, ov.pages):
    p.merge_page(o); w.add_page(p)
w.add_metadata({"/Title": "דפי עזר – מעגלים אנלוגיים"})
w.write(sys.argv[3])
