import json,re,difflib
def lines(p):
    b=open(p,'rb').read()
    try: t=b.decode('utf-8')
    except: t=b.decode('latin-1')
    return t
QN=re.compile(r'^\s*(?:\d{1,2}\s*[-\.\)]|[a-h]\s*[-\.\)]|PREGUNTA\s*\d+)\s*(.*)',re.I)
def qa(t, min_a=40):
    out=[]; cur=None
    for raw in t.split('\n'):
        l=re.sub(r'\s+',' ',raw).strip()
        if not l or set(l)<=set('` '): continue
        if re.match(r'(?i)^(tema\s*\d|rtas?:|respuestas?:)\s*$',l): continue
        if re.match(r'(?i)^pregunta\s*\d+\s*$',l): cur={'q':'','a':[]}; out.append(cur); continue
        if cur is not None and cur['q']=='' and len(l)>15: cur['q']=l; continue
        m=QN.match(l)
        if m and len(m.group(1))>2 and len(l)<260:
            cur={'q':m.group(1).strip(),'a':[]}; out.append(cur); continue
        if cur: cur['a'].append(l)
    return [(x['q'],'\n'.join(x['a'])) for x in out if len('\n'.join(x['a']))>=min_a]
def mk(key,nombre,corto,color,anio,nplan,prefix,data):
    items=[]
    for tema,q,a,src in data:
        items.append({'id':'%s-%03d'%(prefix,len(items)+1),'m':key,'k':'open','t':tema,'q':q,'a':a,'src':src,
                      'ojo':'Respuesta escrita por un alumno; puede tener errores u omisiones.'})
    json.dump({'key':key,'items':items,'teoria':[],'exams':[],'lessons':[]},open(f'site/data/{key}.json','w'),ensure_ascii=False)
    B=json.load(open('site/bank.json'))
    B['materias']=[m for m in B['materias'] if m['key']!=key]+[{'key':key,'nombre':nombre,'corto':corto,'color':color,'n':len(items),'anio':anio,'nplan':nplan,'nt':0}]
    for p in B['plan']:
        if p['n']==nplan: p['key']=key
    json.dump(B,open('site/bank.json','w'),ensure_ascii=False)
    print(key,len(items))
    return items
D=[]
for f,src,tema in [('/home/claude/gx/fe2.txt','2.º parcial de Farmacoeconomía (resuelto por alumno)','Mercado y actores'),
                   ('/home/claude/gx/fe3.txt','Parcial resuelto de Farmacoeconomía','Economía de la salud'),
                   ('/home/claude/fq/fecon_res.txt','Parcial resuelto de Farmacoeconomía (Economía 2011)','Economía de la salud')]:
    for q,a in qa(lines(f)): D.append((tema,q,a,src))
seen=[]
D2=[]
for tema,q,a,src in D:
    n=re.sub(r'\W+',' ',q.lower()).strip()
    if len(n)<8 or any(difflib.SequenceMatcher(None,n,s).ratio()>0.85 for s in seen): continue
    seen.append(n); D2.append((tema,q,a,src))
mk('fecon','Farmacoeconomía','Farmacoeconomía','#5d4037',5,39,'fe',D2)
R=[('Recursos Humanos',q,a,'«examen rrhh» resuelto por alumno') for q,a in qa(lines('/home/claude/fq/rrhh.txt'))]
R2=[]
for tema,q,a,src in R:
    parts=a.split('\n')
    while parts and re.match(r'(?i)^(indicar|indique|busque|describa|explique|mencione|realice|analice|lea|complete|elabore|justifique|desarroll)',parts[0]) and len(parts)>1:
        q=q.rstrip(' :')+' '+parts.pop(0)
    a='\n'.join(parts)
    if len(a)>40: R2.append((tema,q,a,src))
items=mk('rrhh','Electiva II · Recursos Humanos','Recursos Humanos','#455a64',0,0,'rh',R2)
B=json.load(open('site/bank.json'))
B['otras']=[o for o in B.get('otras',[]) if 'Recursos Humanos' not in o.get('nombre','')]
json.dump(B,open('site/bank.json','w'),ensure_ascii=False)
