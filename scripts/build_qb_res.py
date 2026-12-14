import json,re,sys,difflib,docx
D0='/home/claude/qbr/'
QRE=re.compile(r'^\s*(\d{1,2})\s*(?:\.-|\.|\)|-)\s*(.+)')
def isq(t): return bool(QRE.match(t)) or t.startswith('¿') or (t.endswith('?') and len(t)<260)
def parse_lines(lines):
    out=[]
    for t in lines:
        t=t.strip()
        if not t: continue
        if isq(t) and not (out and not out[-1]['a'] and QRE.match(t) is None and False):
            q=QRE.match(t).group(2) if QRE.match(t) else t
            if out and not out[-1]['a'] and len(out[-1]['q'])<200 and not out[-1]['q'].endswith('?'):
                out[-1]['q']+=' '+q
            else: out.append({'q':q,'a':[]})
        elif out: out[-1]['a'].append(t)
    return [x for x in out if x['a']]
def docx_lines(p):
    L=[]
    for para in docx.Document(p).paragraphs:
        L+= para.text.split('\n')
    return L
def pdf_lines(p):
    t=open(p).read()
    L=t.split('\n'); out=[]
    for l in L:
        l=l.strip()
        if not l: continue
        if out and not isq(l) and not re.search(r'[\.\:\?]$',out[-1]) and not QRE.match(l): out[-1]+=' '+l
        else: out.append(l)
    return out
SRC={'c1':('Compuestos de interés biológico','Cuestionario 1'),'c6':('Bioenergética','Cuestionario 6'),'c7':('Digestión','Cuestionario 7'),'c8':('Metabolismo terminal y de glúcidos','Cuestionario 8'),'c9':('Metabolismo de lípidos','Cuestionario 9'),'c10':('Metabolismo de compuestos nitrogenados','Cuestionario 10'),'c11':('Ácidos nucleicos y biosíntesis de proteínas','Cuestionario 11')}
fn='site/data/qbio.json'; D=json.load(open(fn))
items=[i for i in D['items'] if not i['id'].startswith('qbR-')]
norm=lambda s: re.sub(r'\W+',' ',s.lower()).strip()[:140]
filled=0; new=[]
for k,(tema,nom) in SRC.items():
    L=docx_lines(D0+k+'.docx') if k not in('c1','c9') else pdf_lines(D0+k+'.txt')
    for x in parse_lines(L):
        q=re.sub(r'\s+',' ',x['q']).strip(); a='\n'.join(x['a']).strip()
        if len(q)<8 or len(a)<5 or q.lower().startswith(('química','quimica','universidad','cuestionario')): continue
        if q[0].islower() and len(q)<40: continue
        if a[0].islower() and not q.endswith('?'):
            first,_,rest=a.partition('\n'); q=q+' '+first; a=rest.strip()
            if len(a)<5: continue
        n=norm(q); best=None; br=0
        for it in items:
            if it['id'].startswith('qbU') and not it['a']:
                r=difflib.SequenceMatcher(None,n,norm(it['q'])).ratio()
                if r>br: br,best=r,it
        if best and br>0.8:
            best['a']=a; best['src']=f'{nom} de Química Biológica resuelto por alumnos'; filled+=1; continue
        if any(difflib.SequenceMatcher(None,n,norm(i['q'])).ratio()>0.85 for i in items+new): continue
        new.append({'id':'qbR-%03d'%(len(new)+1),'m':'qbio','k':'open','t':tema,'q':q,'a':a,'src':f'{nom} de Química Biológica resuelto por alumnos'})
for i in new:
    if 'C' in i['q'] and 'S' in i['q'] and 'polaridad del enlace' in i['q']:
        i['ojo']='Corrección: el enlace C–S es MENOS polar que el C–O, porque el S es menos electronegativo que el O (2,6 vs 3,4). La respuesta de los alumnos está al revés.'
D['items']=items+new; json.dump(D,open(fn,'w'),ensure_ascii=False)
B=json.load(open('site/bank.json'))
for m in B['materias']:
    if m['key']=='qbio': m['n']=len(D['items'])
json.dump(B,open('site/bank.json','w'),ensure_ascii=False)
print('filled',filled,'new',len(new),'total',len(D['items']),'sin respuesta',sum(1 for i in D['items'] if not i.get('a')))
import random; random.seed(4)
for i in random.sample(new,6): print('Q:',i['q'][:120],'| A:',i['a'][:100].replace('\n',' / '))
