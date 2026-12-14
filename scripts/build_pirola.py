import re, json
t=open('/home/claude/pdf/pirola.txt').read().replace('\r','')
T=re.sub(r'\n\s*\d{1,3}\s*\n','\n',t)
def isq(pos):
    seg=T[pos:pos+400]
    a=[x for x in (seg.find('?'),seg.find('(Secci')) if x>=0]
    if not a: return None
    e=min(a); c=seg.find(':')
    if (0<=c<e and c<40) or e<12: return None
    return e
last=0; starts=[]
for m in re.finditer(r'(?<![\d,])(\d{1,3})\.\s+',T):
    n=int(m.group(1)); p=m.end()
    if starts and p<starts[-1][0]+15: continue
    if not ((last<n<=last+8) or (n<=2 and last>=5 and T[p]=='¿')): continue
    e=isq(p)
    if e is None or any(ch in T[p:p+e] for ch in '●○■'): continue
    if isq(p) is None: continue
    starts.append((p,n,m.start())); last=n
qs=[]
for k,(p,n,s0) in enumerate(starts):
    j=starts[k+1][2] if k+1<len(starts) else len(T)
    body=T[p:j]
    e=isq(p); 
    # extend question to include following '?' sentences in the same paragraph-ish
    qend=e
    seg=body[:500]
    for m in re.finditer(r'\?',seg):
        if m.start()<=qend+160: qend=max(qend,m.start())
    sec=re.match(r'\s*\(Secci[oó]n[^)]*\)',body[qend+1:])
    qtxt=body[:qend+1]; rest=body[qend+1:]
    rest=re.sub(r'^\s*\(Secci[oó]n[^)]*\)?','',rest)
    q=re.sub(r'\s+',' ',re.sub(r'(?i)\(secci[oó]n[^)]*\)','',qtxt)).strip(' .')
    a=re.sub(r'[ \t]+',' ',rest).strip()
    a=re.sub(r'^[○●■▪◦]\s*','- ',a,flags=re.M); a=re.sub(r'([^\n])[●○■]\s*',r'\1\n- ',a)
    qs.append((n,q,a))
print(len(qs), [n for n,_,_ in qs][:120])
TEMA=lambda n: 'Estructura y fisiología bacteriana' if n<=9 and 'virus' not in '' else 'Virología'
items=[]
for n,q,a in qs:
    ql=q.lower()
    t='Virología' if any(w in ql+a[:300].lower() for w in ['virus','viral','vira','fago','interfer','vector']) else 'Bacteriología: estructura, crecimiento y control'
    items.append({'id':'micP-%03d'%(len(items)+1),'m':'micro','k':'open','t':t,'q':q,'a':a,'src':'Cuestionario 1.er parcial Microbiología General (Pirola 2024), respondido por alumnos'})
fn='/home/claude/build/site/data/micro.json'; D=json.load(open(fn))
D['items']=[i for i in D['items'] if not i['id'].startswith('micP-')]+items
json.dump(D,open(fn,'w'),ensure_ascii=False)
B=json.load(open('/home/claude/build/site/bank.json'))
for m in B['materias']:
    if m['key']=='micro': m['n']=len(D['items'])
json.dump(B,open('/home/claude/build/site/bank.json','w'),ensure_ascii=False)
import statistics
print(len(D['items']), statistics.median(len(i['a']) for i in items), max(len(i['a']) for i in items))
for i in items[::15]: print(i['t'],'|',i['q'][:120],'|',i['a'][:100].replace('\n',' / '))
# post-proceso
D=json.load(open(fn))
for i in D['items']:
    if i['id'].startswith('micP'):
        i['q']=re.sub(r'\s*\((?i:secci[oó]n)[^)]*\)?','',i['q']).strip().rstrip('(').strip()
        a=re.sub(r'^\s*\((?i:secci[oó]n)[^)]*\)\s*','',i['a'])
        i['a']=re.sub(r'\s*\n(?=[a-záéíóúñ(])',' ',a).strip()
json.dump(D,open(fn,'w'),ensure_ascii=False)
