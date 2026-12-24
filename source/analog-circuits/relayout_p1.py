import pymupdf as fitz, sys
src = fitz.open(sys.argv[1])
doc = fitz.open(sys.argv[1])
p = doc[0]
# remove the whole right column of chapter 1 (old 1.1, 1.3, 1.5, 1.7)
p.add_redact_annot(fitz.Rect(300.2, 78.6, 580.5, 607.6), fill=(1, 1, 1))
p.apply_redactions(images=fitz.PDF_REDACT_IMAGE_NONE, graphics=fitz.PDF_REDACT_LINE_ART_REMOVE_IF_COVERED)
# move the dB box (old 1.7) up, under the new merged box
top = float(sys.argv[3])
clip = fitz.Rect(301.8, 437.6, 579.4, 606.4)
dest = fitz.Rect(clip.x0, top - 0.8, clip.x1, top - 0.8 + clip.height)
p.show_pdf_page(dest, src, 0, clip=clip)
doc.save(sys.argv[2])
