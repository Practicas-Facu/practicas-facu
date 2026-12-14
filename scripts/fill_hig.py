import json,sys
sys.path.insert(0,'/home/claude/ans')
import hig_a, hig_b
A={}; A.update(hig_a.A); A.update(hig_b.A)
fn='site/data/higiene.json'; D=json.load(open(fn))
n=0
for i in D['items']:
    if i['id'] in A:
        i['a']=A[i['id']]; i['src']=(i.get('src','') or 'Fichas de enfermedades transmisibles de Higiene')+' · ficha completada por Claude'; n+=1
json.dump(D,open(fn,'w'),ensure_ascii=False)
print('respondidas',n,'quedan',sum(1 for i in D['items'] if not i.get('a')))
