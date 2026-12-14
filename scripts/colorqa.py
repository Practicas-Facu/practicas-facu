import sys, re, docx, collections
from docx.shared import RGBColor
def pcolor(p):
    cnt=collections.Counter()
    for r in p.runs:
        t=r.text.strip()
        if not t: continue
        c=None
        try:
            if r.font.color is not None and r.font.color.type is not None and r.font.color.rgb is not None: c=str(r.font.color.rgb)
        except Exception: c=None
        if r.font.highlight_color: c=(c or '')+'/HL'
        cnt[c]+=len(t)
    return cnt
def iscol(c):
    if not c: return False
    if c.endswith('/HL'): return True
    h=c[:6]
    try: r,g,b=int(h[0:2],16),int(h[2:4],16),int(h[4:6],16)
    except: return False
    return (r>150 and g<110 and b<110) or (b>150 and r<100) or (g>120 and r<90 and b<90)
def colors(path):
    d=docx.Document(path); tot=collections.Counter()
    for p in d.paragraphs: tot.update(pcolor(p))
    return tot
def parse(path):
    d=docx.Document(path); out=[]; q=[]; a=[]
    def flush():
        if q and a: out.append({'q':' '.join(q).strip(),'a':a[:]})
    for p in d.paragraphs:
        t=p.text.strip()
        if not t: continue
        cnt=pcolor(p); tot=sum(cnt.values()) or 1
        col=sum(v for k,v in cnt.items() if iscol(k))/tot
        if col>=0.5:
            a.append(t)
        else:
            if a: flush(); q.clear(); a.clear()
            # mixed paragraph: question part + colored answer part
            if 0.15<col<0.5:
                qs=''.join(r.text for r in p.runs if not iscol(next(iter(pcolor_r(r)),None)))
            q.append(t)
    flush(); return out
def pcolor_r(r):
    try:
        if r.font.color is not None and r.font.color.rgb is not None: return [str(r.font.color.rgb)]
    except Exception: pass
    return [None]
if __name__=='__main__':
    for f in sys.argv[1:]:
        c=colors(f); r=parse(f)
        print(f.split('/')[-1], dict(c.most_common(4)), len(r))
        for x in r[:2]: print('   Q:',x['q'][:90],'\n   A:',' '.join(x['a'])[:90])
