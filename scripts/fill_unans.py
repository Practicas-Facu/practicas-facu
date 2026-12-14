import json,re,difflib,sys
def fill(key, qa, src, prefix_unans):
    fn=f'site/data/{key}.json'; D=json.load(open(fn))
    norm=lambda s: re.sub(r'\W+',' ',s.lower()).strip()[:140]
    un=[i for i in D['items'] if i['id'].startswith(prefix_unans) and not i.get('a')]
    nf=0
    for q,a in qa:
        n=norm(q); best=None; br=0
        for it in un:
            r=difflib.SequenceMatcher(None,n,norm(it['q'])).ratio()
            if r>br: br,best=r,it
        if best and br>0.82:
            best['a']=a; best['src']=src; un.remove(best); nf+=1
    json.dump(D,open(fn,'w'),ensure_ascii=False)
    print(key,'rellenadas',nf,'quedan sin respuesta',sum(1 for i in D['items'] if not i.get('a')))
if __name__=='__main__':
    sys.path.insert(0,'/home/claude/build'); import qmark
    qa=[(x['q'],'\n'.join(x['a'])) for x in qmark.parse('/home/claude/fz/cuest2p.docx')]
    fill('fisiologia',qa,'«CUESTIONARIO FISIOLOGÍA 2do parcial» respondido por alumnos','fisioU')
