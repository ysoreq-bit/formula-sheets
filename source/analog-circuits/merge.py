import sys
from pypdf import PdfReader, PdfWriter
orig = PdfReader("/home/claude/pdfwork/orig.pdf")
overlays = {int(a.split('=')[0]): a.split('=')[1] for a in sys.argv[2:]}
w = PdfWriter()
for i, page in enumerate(orig.pages):
    if i in overlays:
        page.merge_page(PdfReader(overlays[i]).pages[0])
    w.add_page(page)
w.add_metadata({"/Title": "דפי עזר – מעגלים אנלוגיים"})
with open(sys.argv[1], "wb") as f: w.write(f)
