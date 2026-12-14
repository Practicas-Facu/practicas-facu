import json,re,sys,glob,difflib
sys.path.insert(0,'/home/claude/build'); import canvas_fill as cf
import pypdfium2 as P
allq={}
for f in ['p1','p2']+[f'c{i}' for i in range(3,13)]:
    d=P.PdfDocument(f'/home/claude/bcm/{f}.pdf'); t=''.join(d[i].get_textpage().get_text_range() for i in range(len(d))).replace('\r','')
    which='2.º parcial' if '2do Parcial' in t[:300] else ('1.er parcial' if '1er Parcial' in t[:300] else 'parcial')
    for q,ans in cf.parse(t):
        k=re.sub(r'\W+','',q.lower())[:150]
        if k in allq: allq[k][1].extend(a for a in ans if a not in allq[k][1]); continue
        allq[k]=[q,list(dict.fromkeys(ans)),which]
fn='site/data/bcm.json'; D=json.load(open(fn))
keep=[i for i in D['items'] if not i['id'].startswith('bcmC-')]
new=[]
for k,(q,ans,which) in allq.items():
    u=[]; 
    for a in ans:
        if a.lower() not in [x.lower() for x in u]: u.append(a)
    a=u[0]+(' (también se aceptaba: '+', '.join(u[1:4])+')' if len(u)>1 else '')
    new.append({'id':'bcmC-%03d'%(len(new)+1),'m':'bcm','k':'open','t':'Completar oraciones ('+which+')','q':'Completá: '+q,'a':a,'src':'Parciales de Biología Molecular (Canvas 2020, oraciones a completar; respuestas aceptadas por el docente)'})
D['items']=keep+new; json.dump(D,open(fn,'w'),ensure_ascii=False)
B=json.load(open('site/bank.json'))
for m in B['materias']:
    if m['key']=='bcm': m['n']=len(D['items'])
json.dump(B,open('site/bank.json','w'),ensure_ascii=False)
print(len(new),len(D['items']))
