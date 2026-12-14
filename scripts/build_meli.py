import re, json, difflib
t=open('/home/claude/pdf/meli300.txt').read().replace('\r','')
L=[l.strip() for l in t.split('\n') if l.strip() and not re.match(r'^\d{1,3}$',l.strip())]
blocks=[]
for l in L:
    m=re.match(r'^(\d{1,3})\)\s*(.*)',l)
    if m: blocks.append([m.group(2)]); continue
    if blocks: blocks[-1].append(l)
fn='site/data/fisiologia.json'; D=json.load(open(fn))
keep=[i for i in D['items'] if not i['id'].startswith('fisioM')]
seen=[re.sub(r'\W+',' ',i['q'].lower()).strip()[:140] for i in keep]
new=[]
OPT=re.compile(r'^(●\s*)?([a-h]\)|•|●)')
for b in blocks:
    head=b[0]; body=b[1:]
    if '→' in head:
        q,a=head.split('→',1); a=(a+' '+' '.join(body)).strip()
    else:
        opts=[x for x in body if OPT.match(x)]
        if body and len(opts)>=max(2,0.6*len(body)) and not any(len(x)>160 for x in opts):
            q=head+'\n'+'\n'.join(re.sub(r'^●\s*','',x) for x in body); a=''
        else:
            # answer inline at end of head (Falso/Verdadero)
            m=re.search(r'\b(VERDADERO|Verdadero|FALSO|Falso)\b\.?\s*(.*)$',head)
            if m and m.start()>20:
                q=head[:m.start()].strip(); a=m.group(1).capitalize()+('. '+m.group(2) if m.group(2) else '')+(' '+' '.join(body) if body else '')
                q='Verdadero o falso: '+q
            else:
                q=head; a='\n'.join(body)
    q=re.sub(r'\s+',' ',q.replace('\n',' \n ')).replace(' \n ','\n').strip(); a=a.strip()
    if 'no hay rta' in q.lower(): q=re.sub(r'\(\s*no hay rta[^)]*\)','',q,flags=re.I).strip(); 
    n=re.sub(r'\W+',' ',q.lower()).strip()[:140]
    if len(n)<10: continue
    if any(difflib.SequenceMatcher(None,n,s).quick_ratio()>0.85 and difflib.SequenceMatcher(None,n,s).ratio()>0.85 for s in seen): continue
    seen.append(n)
    new.append({'id':'fisioM-%03d'%(len(new)+1),'m':'fisiologia','k':'open','t':'Integración (300 preguntas de parcial)','q':q,'a':a,'src':'«300 preguntas parcial» de Fisiología (rejunte de alumnos)'+('' if a else ' · sin respuesta: la arma Claude')})
D['items']=keep+new; json.dump(D,open(fn,'w'),ensure_ascii=False)
B=json.load(open('site/bank.json'))
for m in B['materias']:
    if m['key']=='fisiologia': m['n']=len(D['items'])
json.dump(B,open('site/bank.json','w'),ensure_ascii=False)
print(len(blocks),len(new),sum(1 for i in new if not i['a']),len(D['items']))
import random; random.seed(2)
for i in random.sample(new,6): print('Q:',i['q'][:160].replace('\n',' | '),'\n  A:',i['a'][:120])
