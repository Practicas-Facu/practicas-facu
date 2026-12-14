import json,sys
sys.path.insert(0,'/home/claude/ans')
import ft1_a, ft1_b, ft1_c, ft1_d
A={}; [A.update(m.A) for m in (ft1_a,ft1_b,ft1_c,ft1_d)]
fn='site/data/ftec1.json'; D=json.load(open(fn))
n=0
for i in D['items']:
    if i['id'] in A:
        i['a']=A[i['id']]; i['src']='Cuestionarios por clase de Farmacotecnia I · respuesta modelo redactada por Claude'; n+=1
json.dump(D,open(fn,'w'),ensure_ascii=False)
print('respondidas',n,'quedan',sum(1 for i in D['items'] if not i.get('a')))
