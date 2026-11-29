"""Graft the letterhead's header/footer (with logo) into a generated docx."""
import re, sys, zipfile, shutil

LH = 'lh/x/word'
src, dst = sys.argv[1], sys.argv[2]

zin = zipfile.ZipFile(src)
files = {n: zin.read(n) for n in zin.namelist() if not n.endswith('/')}

hdr = open(f'{LH}/header1.xml', encoding='utf-8').read()
ftr = open(f'{LH}/footer1.xml', encoding='utf-8').read()
hdr_rels = open(f'{LH}/_rels/header1.xml.rels', encoding='utf-8').read()
logo = open(f'{LH}/media/image1.png', 'rb').read()

# Add a small page-number line to the footer, after its last paragraph
page_p = ('<w:p><w:pPr><w:spacing w:before="40" w:after="0"/><w:jc w:val="center"/></w:pPr>'
          '<w:r><w:rPr><w:rFonts w:ascii="Georgia" w:hAnsi="Georgia"/><w:color w:val="777777"/><w:sz w:val="15"/></w:rPr><w:t xml:space="preserve">Page </w:t></w:r>'
          '<w:r><w:rPr><w:rFonts w:ascii="Georgia" w:hAnsi="Georgia"/><w:color w:val="777777"/><w:sz w:val="15"/></w:rPr><w:fldChar w:fldCharType="begin"/></w:r>'
          '<w:r><w:rPr><w:rFonts w:ascii="Georgia" w:hAnsi="Georgia"/><w:color w:val="777777"/><w:sz w:val="15"/></w:rPr><w:instrText xml:space="preserve"> PAGE </w:instrText></w:r>'
          '<w:r><w:rPr><w:rFonts w:ascii="Georgia" w:hAnsi="Georgia"/><w:color w:val="777777"/><w:sz w:val="15"/></w:rPr><w:fldChar w:fldCharType="separate"/></w:r>'
          '<w:r><w:rPr><w:rFonts w:ascii="Georgia" w:hAnsi="Georgia"/><w:color w:val="777777"/><w:sz w:val="15"/></w:rPr><w:t>1</w:t></w:r>'
          '<w:r><w:rPr><w:rFonts w:ascii="Georgia" w:hAnsi="Georgia"/><w:color w:val="777777"/><w:sz w:val="15"/></w:rPr><w:fldChar w:fldCharType="end"/></w:r></w:p>')
ftr = ftr.replace('</w:ftr>', page_p + '</w:ftr>')

files['word/headerLH.xml'] = hdr.encode('utf-8')
files['word/footerLH.xml'] = ftr.encode('utf-8')
files['word/_rels/headerLH.xml.rels'] = hdr_rels.encode('utf-8')
m = re.search(r'Target="media/([^"]+)"', hdr_rels)
files['word/media/' + m.group(1)] = logo

# relationships
rels = files['word/_rels/document.xml.rels'].decode('utf-8')
rels = rels.replace('</Relationships>',
  '<Relationship Id="rIdLHh" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/header" Target="headerLH.xml"/>'
  '<Relationship Id="rIdLHf" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/footer" Target="footerLH.xml"/></Relationships>')
files['word/_rels/document.xml.rels'] = rels.encode('utf-8')

# content types
ct = files['[Content_Types].xml'].decode('utf-8')
if 'Extension="png"' not in ct:
    ct = ct.replace('<Default ', '<Default Extension="png" ContentType="image/png"/><Default ', 1)
ct = ct.replace('</Types>',
  '<Override PartName="/word/headerLH.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.header+xml"/>'
  '<Override PartName="/word/footerLH.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.footer+xml"/></Types>')
files['[Content_Types].xml'] = ct.encode('utf-8')

# section properties: strip any existing header/footer refs, add ours first
doc = files['word/document.xml'].decode('utf-8')
doc = re.sub(r'<w:(header|footer)Reference [^>]*/>', '', doc)
doc = re.sub(r'(<w:sectPr[^>]*>)', r'\1<w:headerReference w:type="default" r:id="rIdLHh"/><w:footerReference w:type="default" r:id="rIdLHf"/>', doc)
files['word/document.xml'] = doc.encode('utf-8')

with zipfile.ZipFile(dst, 'w', zipfile.ZIP_DEFLATED) as z:
    order = ['[Content_Types].xml'] + [n for n in files if n != '[Content_Types].xml']
    for n in order:
        z.writestr(n, files[n])
print('ok', dst)

# --- keep the final signature block together instead of forcing a page break ---
def keep_block(xml, marker):
    i = xml.find(marker)
    if i < 0: return xml
    start = xml.rfind('<w:p>', 0, i)
    if start < 0: start = xml.rfind('<w:p ', 0, i)
    end = xml.rfind('<w:sectPr')
    block = xml[start:end]
    paras = re.findall(r'<w:p[ >].*?</w:p>', block, flags=re.S)
    out = []
    for k, p in enumerate(paras):
        last = (k == len(paras) - 1)
        p = re.sub(r'<w:keepNext[^>]*/>|<w:keepLines[^>]*/>|<w:pageBreakBefore[^>]*/>', '', p)
        ins = ('' if last else '<w:keepNext/>') + '<w:keepLines/>'
        if '<w:pPr>' in p:
            m = re.search(r'<w:pPr>(<w:pStyle [^>]*/>)?', p)
            p = p[:m.end()] + ins + p[m.end():]
        else:
            p = re.sub(r'^(<w:p[^>]*>)', r'\1<w:pPr>' + ins + '</w:pPr>', p)
        out.append(p)
    return xml[:start] + ''.join(out) + xml[end:]

if len(sys.argv) > 3:
    with zipfile.ZipFile(dst) as zr:
        fs2 = {n: zr.read(n) for n in zr.namelist()}
    x = fs2['word/document.xml'].decode('utf-8')
    x = keep_block(x, sys.argv[3])
    fs2['word/document.xml'] = x.encode('utf-8')
    with zipfile.ZipFile(dst, 'w', zipfile.ZIP_DEFLATED) as z:
        for n in ['[Content_Types].xml'] + [n for n in fs2 if n != '[Content_Types].xml']:
            z.writestr(n, fs2[n])
    print('kept block from', sys.argv[3])
