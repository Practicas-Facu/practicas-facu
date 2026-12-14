import sys,collections
from docx import Document
def flags(r):
    f=[]
    if r.bold: f.append('B')
    if r.italic: f.append('I')
    if r.underline: f.append('U')
    if r.font.highlight_color: f.append('H:'+str(r.font.highlight_color).split()[0])
    try:
        if r.font.color and r.font.color.type and r.font.color.rgb and str(r.font.color.rgb) not in ('000000',): f.append('C:'+str(r.font.color.rgb))
    except Exception: pass
    x=r._r.xml
    if 'w:shd ' in x and 'w:fill="auto"' not in x: f.append('SHD')
    return ''.join(f)
d=Document(sys.argv[1]); n=int(sys.argv[2]) if len(sys.argv)>2 else 60
c=collections.Counter(); out=[]
for p in d.paragraphs:
    t=p.text.strip()
    if not t: continue
    fs=set(flags(r) for r in p.runs if r.text.strip())
    ps='PSHD' if ('w:shd' in p._p.xml and 'w:fill="auto"' not in p._p.xml) else ''
    num='N' if p._p.pPr is not None and p._p.pPr.numPr is not None else ''
    out.append(f"{num}{ps}{sorted(fs)} {t[:90]}")
    for f in fs: c[f]+=1
print(c.most_common(10)); print('\n'.join(out[:n]))
