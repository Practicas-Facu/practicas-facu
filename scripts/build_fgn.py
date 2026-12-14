import json,sys
sys.path.insert(0,'/home/claude/build'); from fgn_data import *
items=[]
SRC='Preguntas V/F y modelos de parcial de Farmacognosia (resumen de alumnos, escaneado)'
def add(it): it['id']='fgn-%03d'%(len(items)+1); it['m']='fgn'; it['src']=SRC; items.append(it)
for q,ok,a,t,ojo in VF:
    it={'k':'vf','t':t,'q':q,'c':ok,'a':'Verdadero' if ok else 'Falso','w':a}
    if ojo: it['ojo']=ojo
    add(it)
for q,o,c,w,t in MS: add({'k':'ms','t':t,'q':q,'o':o,'c':c,'a':'; '.join(o[i] for i in c),'w':w})
for q,a,t in OPEN: add({'k':'open','t':t,'q':q,'a':a})
for q,t in UNANS: add({'k':'open','t':t,'q':q,'a':'','src':''})
for it in items:
    if not it['src']: it['src']='Modelos de parcial de Farmacognosia · sin respuesta: la arma Claude'
json.dump({'key':'fgn','items':items,'teoria':[],'exams':[],'lessons':[]},open('site/data/fgn.json','w'),ensure_ascii=False)
B=json.load(open('site/bank.json'))
B['materias']=[m for m in B['materias'] if m['key']!='fgn']+[{'key':'fgn','nombre':'Farmacognosia','corto':'Farmacognosia','color':'#558b2f','n':len(items),'anio':4,'nplan':26,'nt':0}]
for p in B['plan']:
    if p['n']==26: p['key']='fgn'
json.dump(B,open('site/bank.json','w'),ensure_ascii=False)
import collections; print(len(items),collections.Counter(i['k'] for i in items))
