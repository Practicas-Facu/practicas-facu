import json,re,sys,difflib
sys.path.insert(0,'/home/claude/ans')
from qbt_items2 import I,I2
from qbt_items3 import I3,OPEN
from qbt_items4 import I4
from qbt_items5 import I5
from qbt_items6 import I6
from qbt_items7 import I7
from qbt_items8 import I8
fn='site/data/qbio.json'; D=json.load(open(fn))
keep=[i for i in D['items'] if not i['id'].startswith('qbT-')]
nk=lambda s: re.sub(r'\W+',' ',s.lower()).strip()
def sig(q,o): o=o or []; return nk(q)+' | '+' '.join(sorted(nk(x)[:40] for x in o))
seen=[sig(i['q'],i.get('o',[])) for i in keep]
new=[];dup=0
for src,t,k,q,o,c,w,ojo in I+I2+I3+I4+I5+I6+I7+I8:
    s=sig(q,o)
    if any(difflib.SequenceMatcher(None,s,x).quick_ratio()>0.9 and difflib.SequenceMatcher(None,s,x).ratio()>0.88 for x in seen): dup+=1; continue
    seen.append(s)
    if k=='open':
        it={'id':'qbT-%03d'%(len(new)+1),'m':'qbio','src':src+' · respuesta redactada por Claude','k':'open','t':t,'q':q,'a':OPEN.get(q) or w}
    else:
        a='; '.join(o[j] for j in c) if isinstance(c,list) else o[c]
        it={'id':'qbT-%03d'%(len(new)+1),'m':'qbio','src':src+' · respuesta verificada por Claude','k':k,'t':t,'q':q,'o':o,'c':c,'a':a,'w':w}
    if ojo: it['ojo']=ojo
    new.append(it)
D['items']=keep+new; json.dump(D,open(fn,'w'),ensure_ascii=False)
B=json.load(open('site/bank.json'))
for m in B['materias']:
    if m['key']=='qbio': m['n']=len(D['items'])
json.dump(B,open('site/bank.json','w'),ensure_ascii=False)
print('nuevas',len(new),'duplicadas',dup,'total',len(D['items']))
