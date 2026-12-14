import json,re,sys,difflib
sys.path.insert(0,'/home/claude/build')
from pdfminer.high_level import extract_pages
from pdfminer.layout import LTTextContainer, LTChar, LTTextLine
import pypdfium2 as P
HDR=re.compile(r'\d{1,2}/\d{1,2}/\d{2,4} \d{1,2}:\d{2}[^\n]*\n?|https://kennedy\.instructure\.com\S*\s*\d+/\d+\s*')
norm=lambda s: re.sub(r'\W+','',s.lower())
def miner(path):
    out=[]
    for page in extract_pages(path):
        for el in page:
            if not isinstance(el,LTTextContainer): continue
            for line in el:
                if not isinstance(line,LTTextLine): continue
                cs=[x for x in line if isinstance(x,LTChar)]
                if not cs: continue
                col=cs[0].graphicstate.ncolor
                g=col if isinstance(col,(int,float)) else (sum(col)/len(col) if col else 0)
                out.append({'bold':'Bold' in cs[0].fontname,'g':float(g),'sz':round(cs[0].size,1),'t':''.join(x.get_text() for x in cs).strip()})
    return out
def parse(path):
    d=P.PdfDocument(path); raw='\n'.join(d[i].get_textpage().get_text_range() for i in range(len(d))).replace('\r','')
    raw=HDR.sub('\n',raw)
    blocks=re.split(r'P\s*([\d.,]+)\s*/\s*([\d.,]+)\s*pts\s*regunta\s*(\d+)',raw)
    L=miner(path); qs=[]; cur=None
    PTS=re.compile(r'^([\d.,]+)\s*/\s*([\d.,]+)\s*pts$')
    for i,x in enumerate(L):
        if re.match(r'^Pregunta\s+\d+$',x['t']):
            cur={'stem':[],'sel':None}; qs.append(cur); continue
        if cur is None: continue
        if PTS.match(x['t']): 
            m=PTS.match(x['t']); cur['got']=float(m.group(1).replace(',','.')); cur['tot']=float(m.group(2).replace(',','.')); continue
        if x['sz']<10: continue
        if x['bold']: cur['stem'].append(x['t'])
        elif x['g']<0.05 and cur['sel'] is None: cur['sel']=x['t']
    out=[]
    for k in range(1,len(blocks)-2,4):
        body=blocks[k+3]; idx=(k-1)//4
        if idx>=len(qs): break
        q=qs[idx]
        stem=' '.join(q['stem']).strip()
        lines=[re.sub(r'\s+',' ',z).strip() for z in body.split('\n') if z.strip()]
        sn=norm(stem)
        opts=[z for z in lines if norm(z) and norm(z) not in sn and len(z)>2]
        if len(opts)<2 or len(stem)<12: continue
        ci=None
        if q.get('sel'):
            for j,op in enumerate(opts):
                if difflib.SequenceMatcher(None,norm(op),norm(q['sel'])).ratio()>0.9: ci=j; break
        out.append({'q':stem,'o':opts,'c':ci,'ok':abs(q.get('got',0)-q.get('tot',1))<1e-6})
    return out
FILES=[('p1.pdf','1.er parcial'),('p2.pdf','2.º parcial'),('p3.pdf','3.er parcial'),
 ('q4.pdf','1.er parcial'),('q5.pdf','2.º parcial'),('q6.pdf','3.er parcial'),('q7.pdf','1.er parcial'),
 ('q8.pdf','2.º parcial'),('q9.pdf','3.er parcial'),('q10.pdf','1.er parcial'),('q11.pdf','3.er parcial'),
 ('q12.pdf','1.er parcial'),('q13.pdf','2.º parcial')]
fn='site/data/qbio.json'; D=json.load(open(fn))
keep=[i for i in D['items'] if not i['id'].startswith('qbC-')]
nk=lambda s: re.sub(r'\W+',' ',s.lower()).strip()[:140]
seen=[nk(i['q']) for i in keep]
new=[]; sinr=0
for f,tema in FILES:
    for x in parse('/home/claude/qbc/'+f):
        n=nk(x['q'])
        if any(difflib.SequenceMatcher(None,n,s).quick_ratio()>0.85 and difflib.SequenceMatcher(None,n,s).ratio()>0.85 for s in seen): continue
        seen.append(n)
        src='Parciales de Química Biológica en Canvas (Sarmiento), '+tema
        if x['c'] is not None and x['ok']:
            it={'k':'mc','t':'Parciales Canvas · '+tema,'q':x['q'],'o':x['o'],'c':x['c'],'a':x['o'][x['c']],'src':src+' · respuesta validada por el puntaje del examen'}
        else:
            sinr+=1
            it={'k':'open','t':'Parciales Canvas · '+tema,'q':x['q']+'\n'+'\n'.join('%s) %s'%(chr(97+i),v) for i,v in enumerate(x['o'])),'a':'','src':src+' · sin respuesta en el archivo: la arma Claude'}
            if x['c'] is not None: it['ojo']='En el examen original se eligió «%s» y el puntaje fue 0: esa opción NO es la correcta.'%x['o'][x['c']][:120]
        it['id']='qbC-%03d'%(len(new)+1); it['m']='qbio'; new.append(it)
D['items']=keep+new; json.dump(D,open(fn,'w'),ensure_ascii=False)
B=json.load(open('site/bank.json'))
for m in B['materias']:
    if m['key']=='qbio': m['n']=len(D['items'])
json.dump(B,open('site/bank.json','w'),ensure_ascii=False)
print('nuevas',len(new),'con respuesta',len(new)-sinr,'sin',sinr,'total',len(D['items']))
for i in new[:4]: print('-',i['k'],'|',i['q'][:110].replace('\n',' / '),'| a=',i.get('a','')[:70])
