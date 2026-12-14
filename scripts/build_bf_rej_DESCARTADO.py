import json,re,sys,difflib
sys.path.insert(0,'/home/claude/build'); import docxbank
qs,tot=docxbank.parse('/home/claude/x/rejchoice.docx',mark='hl')
fn='site/data/biofarmacia.json'; D=json.load(open(fn))
keep=[i for i in D['items'] if not i['id'].startswith('bfR-')]
norm=lambda s: re.sub(r'\W+',' ',s.lower()).strip()[:150]
seen=[norm(i['q']) for i in keep]
new=[];dups=0;bad=0
for x in qs:
    q=re.sub(r'^(REJUNTE CHOICE[A-ZÁÉÍÓÚ ]+|FINAL [\d\-/]+|Dosis M[uú]ltiple\.)\s*','',x['q'].strip())
    q=re.sub(r'^\d+\s*[\.\)]\s*','',q).strip()
    if re.search(r'\s[a-h]\.\s',q) or any(re.search(r'\s[a-h]\.\s+[A-ZÁÉÍÓÚa-z]',y[3:]) for y in x['o']): bad+=1; continue
    vm=[k for k,y in enumerate(x['o']) if re.search(r'(\dV|\sV|\*)\s*$',y.strip())]
    if vm: x['c']=vm if len(vm)>1 else vm[0]
    o=[re.sub(r'\s*(V|\*)\s*$','',re.sub(r'^[a-h]\s*[\.\)]\s*','',y)).strip() for y in x['o']]
    c=x['c'] if isinstance(x['c'],list) else [x['c']]
    if len(o)<2 or not c or any(k>=len(o) for k in c): bad+=1; continue
    n=norm(q)
    if any(difflib.SequenceMatcher(None,n,s).quick_ratio()>0.85 and difflib.SequenceMatcher(None,n,s).ratio()>0.85 for s in seen): dups+=1; continue
    seen.append(n)
    multi=len(c)>1
    new.append({'id':'bfR-%03d'%(len(new)+1),'m':'biofarmacia','k':'ms' if multi else 'mc','t':'Rejunte de choice','q':q,'o':o,'c':c if multi else c[0],'a':'; '.join(o[k] for k in c),'src':'REJUNTE CHOICE Biofarmacia (respuestas resaltadas por alumnos)','ojo':'Respuesta marcada por alumnos (resaltado); verificala si te parece rara.'})
D['items']=keep+new; json.dump(D,open(fn,'w'),ensure_ascii=False)
B=json.load(open('site/bank.json'))
for m in B['materias']:
    if m['key']=='biofarmacia': m['n']=len(D['items'])
json.dump(B,open('site/bank.json','w'),ensure_ascii=False)
print('parsed',len(qs),'new',len(new),'dups',dups,'bad',bad,'total',len(D['items']))
for i in new[:40:8]: print('-',i['q'][:120],'|',i['o'][:3],'| c=',i['c'])
