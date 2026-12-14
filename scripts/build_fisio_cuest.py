import json, re, sys, difflib, docx
sys.path.insert(0,'/home/claude/build')
import colorqa, qa_docx
CQ='/home/claude/fisio/cq/'
D=json.load(open('site/data/fisiologia.json'))
items=[i for i in D['items'] if not i['id'].startswith('fisioC')]
seen=[re.sub(r'\W+',' ',i['q'].lower()).strip() for i in items]
def dup(q):
    n=re.sub(r'\W+',' ',q.lower()).strip()
    for s in seen:
        if difflib.SequenceMatcher(None,n,s).ratio()>0.85: return True
    seen.append(n); return False
new=[]; cnt=[0]
def add(it):
    if dup(it['q']): return
    cnt[0]+=1; it['id']='fisioC-%03d'%cnt[0]; it['m']='fisiologia'; new.append(it)
def clean(q):
    q=re.sub(r'^(CUESTIONARIO[A-ZÁÉÍÓÚ0-9 ]+?\s)(?=[¿A-Z][a-záéíóú])','',q.strip())
    q=re.sub(r'^\d+\s*[\)\.-]\s*','',q); return q.strip()
L='ABCDEFGH'
# 1) primer parcial (choice con explicación + desarrollo)
ps=[]
for p in docx.Document(CQ+'primer_parcial.docx').paragraphs:
    ps+= [x.strip() for x in p.text.split('\n') if x.strip()]
blocks=[]; cur=None
for x in ps:
    if re.match(r'^\d+\.\s',x): cur={'stem':re.sub(r'^\d+\.\s*','',x),'o':[],'ok':'','exp':[],'des':[],'mode':'o'}; blocks.append(cur); continue
    if not cur: continue
    if x.startswith('✔️'): cur['ok']=x; cur['mode']='ok'; continue
    if x.startswith('❌') and cur['mode']=='ok': continue
    if x.startswith('🧠'): cur['mode']='exp'; continue
    if x.startswith('📌'): cur['mode']='des'; continue
    if cur['mode']=='o' and re.match(r'^[A-H]-',x): cur['o'].append(x); continue
    if cur['mode']=='exp': cur['exp'].append(x)
    if cur['mode']=='des': cur['des'].append(x)
TP='Primer parcial: SN, músculo, sangre y cardiovascular'
SRC='Primer parcial de Fisiología resuelto (con explicación)'
for b in blocks:
    opts=[re.sub(r'\s*[✅❌]\s*$','',re.sub(r'^[A-H]-\s*','',o)).strip() for o in b['o']]
    letters=re.findall(r'\b([A-H])\b',b['ok'].split(':',1)[-1]) if b['ok'] else []
    if opts and letters and '→' not in ' '.join(b['o']) and all(L.index(l)<len(opts) for l in letters):
        c=[L.index(l) for l in letters]
        it={'k':'ms' if len(c)>1 or 'más de una' in b['stem'].lower() else 'mc','t':TP,'src':SRC,'q':b['stem'],'o':opts,
            'c':c if (len(c)>1 or 'más de una' in b['stem'].lower()) else c[0],'a':'; '.join(opts[i] for i in c),'w':' '.join(b['exp'])}
        add(it)
    elif b['o']:
        add({'k':'open','t':TP,'src':SRC,'q':b['stem']+'\n'+'\n'.join(re.sub(r'\s*[✅❌]','',o) for o in b['o']),'a':' '.join(b['exp']) or b['ok']})
    if len(b['des'])>=2:
        add({'k':'open','t':TP,'src':SRC,'q':b['des'][0],'a':'\n'.join(b['des'][1:])})
# 2) rejuntes 2.º parcial con SI/NO por opción
MK=re.compile(r'(?:^|[.\s])\s*(SI|SÍ|Si|Sí|NO)\b[.,:]?\s*(.*)$')
for f,tema in [('rej_resp','Respiratorio'),('rej_dig','Digestivo y metabolismo'),('rej_renal','Renal')]:
    d=docx.Document(CQ+f+'.docx'); groups=[]; stem=None
    for p in d.paragraphs:
        t=p.text.strip()
        if not t or t.lower().startswith('rejunte'): continue
        cn=colorqa.pcolor(p); tot=sum(cn.values()) or 1
        col=sum(v for k,v in cn.items() if colorqa.iscol(k))/tot
        has=re.search(r'\.\s*(SI|SÍ|Si|Sí|NO)\b',t) or re.search(r'\s(SI|NO)\b',t)
        if col==0 and not has:
            stem={'q':t,'l':[]}; groups.append(stem)
        elif stem: stem['l'].append(t)
    src='Rejunte 2.º parcial Fisiología ('+tema.lower()+') con respuestas'
    for g in groups:
        if not g['l']: continue
        parsed=[]
        for x in g['l']:
            m=re.search(r'\.\s*(SI|SÍ|Si|Sí|NO)\b[.,:]?\s*(.*)$',x) or re.search(r'\s(SI|NO)\b[.,:]?\s*(.*)$',x)
            parsed.append((x[:m.start()].strip(' .'),m.group(1).upper().replace('Í','I')=='SI',m.group(2).strip()) if m else None)
        good=[p for p in parsed if p]
        if len(good)>=2 and len(good)>=0.7*len(parsed) and any(p[1] for p in good):
            opts=[p[0] for p in good]; c=[i for i,p in enumerate(good) if p[1]]
            multi=len(c)>1 or 'más de una' in g['q'].lower() or 'mas de una' in g['q'].lower()
            w=' '.join(f'«{p[0]}»: {p[2]}' for p in good if p[2])
            add({'k':'ms' if multi else 'mc','t':'Fisiología '+tema.lower(),'src':src,'q':g['q'],'o':opts,'c':c if multi else c[0],
                 'a':'; '.join(opts[i] for i in c),'w':w})
        elif not good:
            add({'k':'open','t':'Fisiología '+tema.lower(),'src':src,'q':g['q'],'a':'\n'.join(g['l'])})
# 3) cuestionarios con respuestas en rojo
for f,tema in [('renal','Renal'),('resp3a','Respiratorio')]:
    for x in colorqa.parse(CQ+f+'.docx'):
        q=clean(x['q']); a='\n'.join(x['a'])
        if q.startswith('•') or re.match(r'^[a-e]\)',x['a'][0]) or len(q)<12 or len(a)<8: continue
        add({'k':'open','t':'Fisiología '+tema.lower(),'src':'Cuestionario de Fisiología '+tema.lower()+' (respuestas en rojo)','q':q,'a':a})
for x in qa_docx.parse(CQ+'hierro.docx'):
    if 'marque' in x['q'].lower(): continue
    add({'k':'open','t':'Sangre: hierro, B12 y ácido fólico','src':'Cuestionario de metabolismo del hierro, B12 y ácido fólico','q':x['q'],'a':'\n'.join(x['a'])})
D['items']=items+new
json.dump(D,open('site/data/fisiologia.json','w'),ensure_ascii=False)
B=json.load(open('site/bank.json'))
for m in B['materias']:
    if m['key']=='fisiologia': m['n']=len(D['items'])
json.dump(B,open('site/bank.json','w'),ensure_ascii=False)
import collections
print(len(new), len(D['items']), collections.Counter((i['src'][:40],i['k']) for i in new))
