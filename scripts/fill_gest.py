import json,re,sys
sys.path.insert(0,'/home/claude/ans'); from gest_ans import A, OPEN
fn='site/data/gestion.json'; D=json.load(open(fn)); n=0
for i in D['items']:
    if i['id'] in OPEN: i['a']=OPEN[i['id']]; i['src']+=' · respuesta redactada por Claude'; n+=1; continue
    if i['id'] not in A or i.get('a'): continue
    q=i['q'].split(' UNIDAD 8')[0]
    parts=re.split(r'\s*/\s*([a-h])\)\s*', ' '+q.replace('\n',' / '))
    stem=parts[0].strip(); opts=[]
    for k in range(1,len(parts)-1,2): opts.append(parts[k+1].strip())
    opts=[re.sub(r'\s*(\((si|Si|SI)\)|\bOR\b|\bNOT\b|\bnot\b|\bor\b)\s*$','',o).strip() for o in opts]
    opts=[re.sub(r'\.?\s*(OR|NOT|or|not)$','',o).strip() for o in opts]
    opts=[o.split(' NO ESTA LA OPCION')[0].strip() for o in opts]
    letras=A[i['id']][0]; idx=[ord(l)-97 for l in letras]
    if len(opts)<2 or any(x>=len(opts) for x in idx): print('FALLA',i['id'],len(opts)); continue
    i.update({'k':'mc','q':stem,'o':opts,'c':idx[0],'a':opts[idx[0]],'w':A[i['id']][1]})
    i['src']=i.get('src','')+' · respuesta marcada por Claude'
    if len(A[i['id']])>2: i['ojo']=A[i['id']][2]
    n+=1
json.dump(D,open(fn,'w'),ensure_ascii=False)
print('respondidas',n,'quedan',sum(1 for i in D['items'] if not i.get('a')))
