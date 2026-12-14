import re, json
t=open('/home/claude/pdf/uk2.txt').read().replace('\r','')
L=[l.strip() for l in t.split('\n') if l.strip() and not re.match(r'^\d{1,2}$',l.strip())]
tema=None; items=[]; cur=None
for l in L:
    m=re.match(r'^Preguntas (\w+)',l)
    if m: tema=m.group(1); cur=None; continue
    l=re.sub(r'\s\d{1,2}$','',l)
    newq = cur is None or (re.match(r'^[¿A-ZÁÉÍÓÚ]',l) and re.search(r'[\?\.]\s*$',cur['q']) and not re.match(r'^[a-h]\s*[\.\)\-]',l))
    if newq:
        cur={'t':tema,'q':l}; items.append(cur)
    else: cur['q']+=('\n' if re.match(r'^[a-h]\s*[\.\)\-]',l) else ' ')+l
# merge items that are pure context (no '?' and no imperative) into next
out=[]; carry=''
for it in items:
    q=(carry+' '+it['q']).strip() if carry else it['q']
    if '?' not in q and not re.match(r'(?i)^(explique|describa|mencione|defina|indique|compare|enumere|cite|desarrolle|esquematice|qu[eé]|c[oó]mo|cu[aá]l)',q) and len(q)<400 and not re.search(r'\n[a-h]',q):
        carry=q; continue
    carry=''; out.append({'t':it['t'],'q':q})
SPL=re.compile(r'(?:^|(?<=[\?\.\s]))\s*\d{1,2}\s*(?:\.-|\.|-|\))\s+(?=[¿A-ZÁÉÍÓÚ])')
out2=[]
for x in out:
    q=re.sub(r'-{5,}',' ',x['q']); q=re.sub(r'\((?:dos|2|1|un) rengl[oó]n(?:es)?\)\.?|\b(?:1|2|dos) renglones?\.?','',q,flags=re.I)
    segs=[g.strip() for g in SPL.split(q) if g and g.strip()]
    head=''
    for g in segs:
        hm=re.match(r'^(.{3,60}?:)\s*$',g)
        if hm: head=hm.group(1); continue
        mh=re.match(r'^((?:Virus de |Respecto a |Con respecto a )?[^:\?]{2,45}:)\s+(.*)$',g,re.S)
        if mh and len(g)>len(mh.group(1))+10 and not re.search(r'\?',mh.group(1)):
            head=mh.group(1)
        txt=g if (not head or g.startswith(head)) else head+' '+g
        if len(re.sub(r'\W','',g))<12: continue
        out2.append({'t':x['t'],'q':txt.strip()})
seen=set(); out=[]
for x in out2:
    k=re.sub(r'\W+','',x['q'].lower())[:120]
    if k in seen: continue
    seen.add(k); out.append(x)
fn='site/data/micro.json'; D=json.load(open(fn))
keep=[i for i in D['items'] if not i['id'].startswith('micU')]
T={'Parasitología':'Parasitología','Micología':'Micología','Virología':'Virología','Bacteriología':'Bacteriología clínica'}
new=[{'id':'micU-%03d'%(k+1),'m':'micro','k':'open','t':T.get(x['t'],x['t']),'q':x['q'],'a':'','src':'Preguntas de 2.º parcial de Microbiología (Kennedy) · sin respuesta: la arma Claude'} for k,x in enumerate(out)]
D['items']=keep+new; json.dump(D,open(fn,'w'),ensure_ascii=False)
B=json.load(open('site/bank.json'))
for m in B['materias']:
    if m['key']=='micro': m['n']=len(D['items'])
json.dump(B,open('site/bank.json','w'),ensure_ascii=False)
import collections; print(len(new),collections.Counter(i['t'] for i in new),len(D['items']))
for i in new[::9]: print('-',i['q'][:200].replace('\n',' | '))
