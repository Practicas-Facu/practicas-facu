import json,sys,importlib
sys.path.insert(0,'/home/claude/ans')
A={}
for m in sys.argv[1:]: A.update(importlib.import_module(m).A)
fn='site/data/fisiologia.json'; D=json.load(open(fn)); n=0
for i in D['items']:
    if i['id'] in A and not i.get('a'):
        i['a']=A[i['id']]; s=i.get('src','')
        for cut in [' (sin respuestas',' · sin respuesta']: s=s.split(cut)[0]
        i['src']=(s or 'Cuestionario de la cátedra')+' · respuesta redactada por Claude'; n+=1
json.dump(D,open(fn,'w'),ensure_ascii=False)
print('respondidas',n,'quedan',sum(1 for i in D['items'] if not i.get('a')))
