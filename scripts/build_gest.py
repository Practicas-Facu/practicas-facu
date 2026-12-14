import json,re
t=open('/home/claude/gx/gest.txt').read().replace('\r','')
t=re.sub(r'(?m)^\s*RESUMEN PARA EL FINAL DE GESTION[^\n]*\n?','',t)
t=re.sub(r'(?m)^\s*\d{1,3}\s*$\n?','',t)
t=re.sub(r'(?m)^\s*Preguntas de Parcial[^\n]*\n?','',t)
blocks=re.split(r'(?m)^\s*(?=\d{1,3}\)\s)',t)
MARK=re.compile(r'\s*\(\s*(?:si|sí|correcta?|ok)\s*\)\s*$|\s*\(?\s*(?:SI|CORRECTA)\s*\)?\s*$')
items=[]
stop=0
for b in blocks:
    m=re.match(r'^(\d{1,3})\)\s*(.+)',b,re.S)
    if not m: continue
    body=m.group(2)
    L=[re.sub(r'\s+',' ',x).strip() for x in body.split('\n') if x.strip()]
    q=[];o=[];c=[]
    for l in L:
        om=re.match(r'^([a-h])\s*[\)\.\-]\s*(.*)',l)
        if om and len(o)<9:
            txt=om.group(2)
            if MARK.search(txt): c.append(len(o)); txt=MARK.sub('',txt)
            o.append(txt.strip())
        elif o: o[-1]+=' '+l
        else: q.append(l)
    qt=' '.join(q).strip()
    if len(qt)<15 or len(o)<2: continue
    if 'preguntas de parcial' in qt.lower(): continue
    it={'m':'gestion','t':'Preguntas de parcial y final','q':qt,'src':'«Preguntas de parcial de Gestión y Servicios Farmacéuticos» (resumen de Aracama)'}
    if c:
        it.update({'k':'ms' if len(c)>1 else 'mc','o':o,'c':c if len(c)>1 else c[0],'a':'; '.join(o[i] for i in c)})
        it['ojo']='Opción marcada por un alumno en el resumen; verificala si te parece rara.'
    else:
        it.update({'k':'open','q':qt+'\n'+'\n'.join('%s) %s'%(chr(97+i),x) for i,x in enumerate(o)),'a':''})
        it['src']+=' · sin respuesta marcada: la arma Claude'
    it['id']='ge-%03d'%(len(items)+1); items.append(it)
json.dump({'key':'gestion','items':items,'teoria':[],'exams':[],'lessons':[]},open('site/data/gestion.json','w'),ensure_ascii=False)
B=json.load(open('site/bank.json'))
B['materias']=[m for m in B['materias'] if m['key']!='gestion']+[{'key':'gestion','nombre':'Gestión de los Servicios Farmacéuticos','corto':'Gestión','color':'#ad1457','n':len(items),'anio':5,'nplan':38,'nt':0}]
for p in B['plan']:
    if p['n']==38: p['key']='gestion'
json.dump(B,open('site/bank.json','w'),ensure_ascii=False)
import collections; print(len(items),collections.Counter(i['k'] for i in items))
