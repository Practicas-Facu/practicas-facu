import json,re,difflib
new=json.load(open('/home/claude/qm/new_q.json'))
fn='site/data/qmed.json'; D=json.load(open(fn))
keep=[i for i in D['items'] if not i['id'].startswith('qmC-')]
out=[]
for t,q in new:
    out.append({'id':'qmC-%03d'%(len(out)+1),'m':'qmed','k':'open','t':t,'q':q,'a':'','src':'Cuestionarios por tema de la cátedra de Química Medicinal · sin respuesta: la arma Claude'})
D['items']=keep+out; json.dump(D,open(fn,'w'),ensure_ascii=False)
B=json.load(open('site/bank.json'))
for m in B['materias']:
    if m['key']=='qmed': m['n']=len(D['items'])
json.dump(B,open('site/bank.json','w'),ensure_ascii=False)
print(len(out),len(D['items']))
