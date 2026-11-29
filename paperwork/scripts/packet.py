import sys, pymupdf
cover, ov, app, out = sys.argv[1:5]
d = pymupdf.open()
for f in (cover, ov, app): d.insert_pdf(pymupdf.open(f))
N = len(d)
for i, p in enumerate(d):
    hits = [r for r in p.search_for("Page ") if r.y0 > p.rect.height - 80]
    assert hits, i
    for r in hits: p.add_redact_annot(pymupdf.Rect(r.x0-2, r.y0-1, r.x1+20, r.y1+1), fill=(1,1,1))
    p.apply_redactions(images=pymupdf.PDF_REDACT_IMAGE_NONE)
    r = hits[0]; t = f"Page {i+1} of {N}"
    w = pymupdf.get_text_length(t, fontname="tiro", fontsize=7.5)
    p.insert_text((p.rect.width/2 - w/2, r.y1 - 1.5), t, fontname="tiro", fontsize=7.5, color=(0.47,0.47,0.47))
d.save(out, garbage=3, deflate=True); print("pages", N)
