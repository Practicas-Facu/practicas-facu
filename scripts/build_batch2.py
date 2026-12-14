import json,re,sys,difflib
sys.path.insert(0,'/home/claude/build'); import blockchoice as b
from build_qb_res import parse_lines, docx_lines
norm=lambda s: re.sub(r'\W+',' ',s.lower()).strip()[:140]
B=json.load(open('site/bank.json'))
def addto(key,prefix,items_new):
    fn=f'site/data/{key}.json'; D=json.load(open(fn))
    keep=[i for i in D['items'] if not i['id'].startswith(prefix)]
    seen=[norm(i['q'])+'|'+norm(' '.join(i.get('o',[]))[:60]) for i in keep]
    out=[]
    for it in items_new:
        n=norm(it['q'])+'|'+norm(' '.join(it.get('o',[]))[:60])
        if any(difflib.SequenceMatcher(None,n,s).quick_ratio()>0.85 and difflib.SequenceMatcher(None,n,s).ratio()>0.85 for s in seen): continue
        seen.append(n); it['id']='%s-%03d'%(prefix,len(out)+1); it['m']=key; out.append(it)
    D['items']=keep+out; json.dump(D,open(fn,'w'),ensure_ascii=False)
    for m in B['materias']:
        if m['key']==key: m['n']=len(D['items'])
    print(key,prefix,'+',len(out),'total',len(D['items']))
def choice_items(blocks,t,src):
    out=[]
    for x in blocks:
        if not x['c'] or len(x['o'])<2: continue
        o=[re.sub(r'\s*\*$','',s) for s in x['o']]
        multi=len(x['c'])>1
        out.append({'k':'ms' if multi else 'mc','t':t,'q':x['q'],'o':o,'c':x['c'] if multi else x['c'][0],'a':'; '.join(o[i] for i in x['c']),'src':src})
    return out
# APS
bl=b.parse_star(open('/home/claude/n2/aps_parc.txt').read())+b.parse_star(open('/home/claude/n2/aps_choice.txt').read())
addto('aps','apsB',choice_items(bl,'Parciales y choice (Aracama)','Parciales y choice de APS (Aracama), respuestas marcadas con *'))
# Fisiología choice final (resaltado)
bl=b.parse_docx('/home/claude/n2/fi_choicefinal.docx','hl',qstart=lambda t: t.endswith(':') or t.upper().startswith('MARQUE') or t.endswith('?'))
its=choice_items(bl,'Rejunte choice de final','REJUNTE CHOICE FINAL de Fisiología (respuestas resaltadas por alumnos)')
for i in its: i['ojo']='Respuesta resaltada por alumnos; entre paréntesis suelen estar sus correcciones.'
addto('fisiologia','fisioF',its)
# Química Medicinal cuestionario desarrollado
qa=parse_lines(docx_lines('/home/claude/n2/qmed_des.docx'))
its=[{'k':'open','t':'Cuestionario 1 (desarrollado)','q':re.sub(r'\s+',' ',x['q']),'a':'\n'.join(x['a']),'src':'Química Medicinal: Cuestionario desarrollado por alumnos'} for x in qa if len(x['q'])>8]
addto('qmed','qmD',its)
json.dump(B,open('site/bank.json','w'),ensure_ascii=False)
