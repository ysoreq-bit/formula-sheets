import pymupdf as fitz, sys, json
# usage: shift.py in out page x0 x1 y0 y1 dy  (repeatable via json list)
src = fitz.open(sys.argv[1]); doc = fitz.open(sys.argv[1])
for pno, x0, x1, y0, y1, dy in json.loads(sys.argv[3]):
    p = doc[pno]
    p.add_redact_annot(fitz.Rect(x0, y0, x1, y1), fill=(1, 1, 1))
    p.apply_redactions(images=fitz.PDF_REDACT_IMAGE_NONE, graphics=fitz.PDF_REDACT_LINE_ART_REMOVE_IF_COVERED)
    clip = fitz.Rect(x0, y0, x1, y1)
    p.show_pdf_page(clip + (0, dy, 0, dy), src, pno, clip=clip)
doc.save(sys.argv[2])
