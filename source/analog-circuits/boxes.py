import pymupdf as fitz, json, sys
d = fitz.open(sys.argv[1])
BLUE = 0x1b3fa8
out = {}
for pno, p in enumerate(d):
    cands = []
    for g in p.get_drawings():
        r = g["rect"]; c = g.get("color")
        if not c or (g.get("width") or 0) < 0.7: continue
        if r.width < 60 or r.height < 25: continue
        if r.width > 570: continue
        cands.append(fitz.Rect(r))
    # dedupe and drop rects inside others
    uniq = []
    for r in sorted(cands, key=lambda r: -r.get_area()):
        if any(abs(r.x0-u.x0)<2 and abs(r.y0-u.y0)<2 and abs(r.x1-u.x1)<2 and abs(r.y1-u.y1)<2 for u in uniq): continue
        if any(u.contains(fitz.Rect(r.x0+1, r.y0+1, r.x1-1, r.y1-1)) for u in uniq): continue
        uniq.append(r)
    spans = []
    for b in p.get_text("dict")["blocks"]:
        for l in b.get("lines", []):
            for s in l["spans"]:
                if s["color"] == BLUE and "Bold" in s["font"] and s["size"] < 9.5:
                    spans.append((fitz.Rect(s["bbox"]), s["text"]))
    boxes = []
    for r in uniq:
        t = [(sr, tx) for sr, tx in spans if sr.y0 >= r.y0 - 1 and sr.y1 <= r.y0 + 16 and sr.x0 >= r.x0 - 1 and sr.x1 <= r.x1 + 1]
        title = " ".join(tx for sr, tx in sorted(t, key=lambda z: -z[0].x1)).strip()
        tminx = min((sr.x0 for sr, _ in t), default=r.x1)
        boxes.append(dict(rect=[round(v, 1) for v in r], title=title, tminx=round(tminx, 1)))
    # reading order: top y, then right first
    boxes.sort(key=lambda b: (round(b["rect"][1] / 6), -b["rect"][2]))
    out[pno + 1] = boxes
json.dump(out, open("boxes.json", "w"), ensure_ascii=False, indent=0)
for k, v in out.items():
    print("page", k)
    for i, b in enumerate(v, 1):
        print(f"  {k}.{i}", b["rect"], "tminx", b["tminx"], b["title"][:60])
