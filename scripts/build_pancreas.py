import re,json
t=open('/home/claude/pdf/pancreas.txt').read().replace('\r','')
t=re.sub(r'\s*\n\s*',' ',t)
parts=re.split(r'\s(?=\d{1,2}\)\s)',t)
qs=[re.sub(r'^\d{1,2}\)\s*','',p).strip() for p in parts[1:]]
qs=[re.sub(r'\s*\(\s*(?:ver|en el siguiente)[^)]*\)','',q,flags=re.I).strip() for q in qs if len(q)>10]
fn='site/data/fisiologia.json'; D=json.load(open(fn))
D['items']=[i for i in D['items'] if not i['id'].startswith('fisioP')]+[{'id':'fisioP-%02d'%(k+1),'m':'fisiologia','k':'open','t':'Endocrino: páncreas endocrino','q':q,'a':'','src':'Cuestionario de la cátedra (sin respuestas en el Drive: la respuesta la arma Claude)'} for k,q in enumerate(qs)]
json.dump(D,open(fn,'w'),ensure_ascii=False)
B=json.load(open('site/bank.json'))
for m in B['materias']:
    if m['key']=='fisiologia': m['n']=len(D['items'])
json.dump(B,open('site/bank.json','w'),ensure_ascii=False)
print(len(qs),qs[:3],len(D['items']))
