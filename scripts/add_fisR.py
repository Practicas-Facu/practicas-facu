import json,re,sys,difflib
sys.path.insert(0,'/home/claude/ans')
from fisR import I
fn='site/data/fisiologia.json'; D=json.load(open(fn))
keep=[i for i in D['items'] if not i['id'].startswith('fisioR-')]
nk=lambda s: re.sub(r'\W+',' ',s.lower()).strip()
seen=[nk(i['q']+' '+' '.join(i.get('o') or []))[:250] for i in keep]
new=[];dup=0
for src,t,k,q,o,c,w,ojo in I:
    s=nk(q+' '+' '.join(o or []))[:250]
    if any(difflib.SequenceMatcher(None,s,x).quick_ratio()>0.9 and difflib.SequenceMatcher(None,s,x).ratio()>0.9 for x in seen): dup+=1; continue
    seen.append(s)
    if k=='open': it={'k':'open','t':t,'q':q,'a':w}
    else: it={'k':k,'t':t,'q':q,'o':o,'c':c,'a':'; '.join(o[j] for j in c) if isinstance(c,list) else o[c],'w':w}
    it.update(id='fisioR-%03d'%(len(new)+1),m='fisiologia',src=src+' · respuesta verificada por Claude')
    if ojo: it['ojo']=ojo
    new.append(it)
D['items']=keep+new; json.dump(D,open(fn,'w'),ensure_ascii=False)
B=json.load(open('site/bank.json'))
for m in B['materias']:
    if m['key']=='fisiologia': m['n']=len(D['items'])
json.dump(B,open('site/bank.json','w'),ensure_ascii=False)
print('nuevas',len(new),'dup',dup,'total',len(D['items']))
