import json,re,sys
from docx import Document
d=Document(sys.argv[1])
BLUE={'4472C4','2F5496'}
lines=[]
for p in d.paragraphs:
    runs=[]
    for r in p.runs:
        t=r.text
        if not t: continue
        col=str(r.font.color.rgb) if (r.font.color and r.font.color.type and r.font.color.rgb) else ''
        runs.append((t,col in BLUE,bool(r.bold)))
    txt=''.join(t for t,_,_ in runs)
    if not txt.strip(): continue
    n=sum(len(t.strip()) for t,_,_ in runs) or 1
    blue=sum(len(t.strip()) for t,b,_ in runs if b)
    bold=sum(len(t.strip()) for t,_,bb in runs if bb)
    lines.append(dict(t=re.sub(r'\s+',' ',txt).strip(),blue=blue/n,bold=bold/n))
OPT=re.compile(r'^([a-eA-E])\s*[-\.\)]\s*(.*)$')
qs=[];tema='Generalidades';cur=None
for L in lines:
    t=L['t']
    m=OPT.match(t)
    if m and cur is not None:
        cur['o'].append(dict(x=m.group(2).strip(),ans=L['blue']>0.5))
        continue
    if t.isupper() and len(t)<45 and not t.endswith(':'):
        tema=t.title(); continue
    if t.startswith('pág') or t.startswith('ARACAMA'): continue
    if cur is not None and not cur['o'] and not m:
        cur['q']+=' '+t; continue
    cur=dict(tema=tema,q=t,o=[]); qs.append(cur)
json.dump(qs,open(sys.argv[2],'w'),ensure_ascii=False,indent=1)
print(len(qs))
for i,q in enumerate(qs):
    na=sum(o['ans'] for o in q['o'])
    if na!=1: print(i,na,q['tema'],q['q'][:80])
