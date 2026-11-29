import sys, re, pymupdf
src, dst = sys.argv[1], sys.argv[2]
d = pymupdf.open(src)
used = {}
def uname(base):
    base = re.sub(r'[^A-Za-z0-9 ]', '', base).strip()[:40] or 'Line'
    used[base] = used.get(base, 0) + 1
    return base if used[base] == 1 else f"{base} {used[base]}"
nt = nc = 0
for pno, p in enumerate(d):
    for b in p.get_text("rawdict")["blocks"]:
        for l in b.get("lines", []):
            chars = [c for s in l["spans"] for c in s["chars"]]
            i = 0; label = ""
            while i < len(chars):
                c = chars[i]
                if c["c"] == "_":
                    j = i
                    while j < len(chars) and chars[j]["c"] == "_": j += 1
                    if j - i >= 3:
                        x0 = chars[i]["bbox"][0]; x1 = chars[j-1]["bbox"][2]
                        y1 = max(ch["bbox"][3] for ch in chars[i:j]); h = 14
                        w = pymupdf.Widget()
                        w.field_type = pymupdf.PDF_WIDGET_TYPE_TEXT
                        w.field_name = uname(label.strip(" :") or f"Line p{pno+1}")
                        w.rect = pymupdf.Rect(x0 + 1, y1 - h + 1, x1, y1 + 0.5)
                        w.text_font = "Helv"; w.text_fontsize = 0
                        w.border_width = 0; w.fill_color = None
                        p.add_widget(w); nt += 1
                    label = ""; i = j; continue
                if c["c"] == "☐":
                    k = i + 1; opt = ""
                    while k < len(chars) and chars[k]["c"] != "☐" and len(opt) < 30:
                        opt += chars[k]["c"]; k += 1
                    bb = pymupdf.Rect(c["bbox"])
                    cx, cy = (bb.x0 + bb.x1) / 2, (bb.y0 + bb.y1) / 2 + 1
                    s = 9
                    w = pymupdf.Widget()
                    w.field_type = pymupdf.PDF_WIDGET_TYPE_CHECKBOX
                    w.field_name = uname(f"{label.strip()[:28]} {opt.strip()[:12]}")
                    w.rect = pymupdf.Rect(cx - s/2, cy - s/2, cx + s/2, cy + s/2)
                    w.border_width = 0; w.fill_color = None
                    p.add_widget(w); nc += 1
                    i += 1; continue
                label += c["c"]; i += 1
d.save(dst, garbage=3, deflate=True)
print(src.split('/')[-1][:30], "text fields:", nt, "checkboxes:", nc)
