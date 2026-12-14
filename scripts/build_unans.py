import json, re, sys, difflib, docx, glob, os
sys.path.insert(0,'/home/claude/build'); import qnum
U='/home/claude/un/'
def lines(path):
    out=[]
    for p in docx.Document(path).paragraphs:
        for x in p.text.split('\n'):
            x=re.sub(r'\s+',' ',x).strip()
            if x: out.append(x)
    return out
def ttl(h):
    h=re.sub(r'(?i)cuestionario( de| sobre| orientativo| de orientaci[oó]n)?','',h)
    h=re.sub(r'(?i)\b(clase \d+|\d+)\b','',h); h=re.sub(r'[-:_]+',' ',h); h=re.sub(r'\s+',' ',h).strip(' .')
    h=h.lower(); return h[:1].upper()+h[1:] if h else ''
def parse(path, tema0):
    tema=tema0; out=[]
    for x in lines(path):
        if re.match(r'(?i)^cuestionario',x) and len(x)<90:
            t=ttl(x); tema=t or tema0; continue
        if len(x)<14 and not x.endswith('?'):
            continue
        x=re.sub(r'\s*\((?:ver|Ver|VER)[^)]*\)','',x)
        x=re.sub(r'^\s*\d+\s*[\.\)-]\s*','',x)
        if out and (x[0].islower() or re.match(r'^([a-h]\)|[-•·])',x)) and not x.endswith('?') and out[-1]['t']==tema:
            out[-1]['q']+=' '+x; continue
        out.append({'t':tema,'q':x})
    return out
import unicodedata
DROP=[]
VERBS=set('mencione menciones defina definir define explique explicar describa describir describe indique indicar enumere enumerar compare comparar que cual cuales como donde cuando cuanto cuantos por dar de esquematice esquematizar complete completar calcule calcular relacione relacionar diferencia diferencias caracteristicas caracteristica clasifique clasificar nombre nombrar justifique justificar discutir discuta analice analizar escriba escribir realice realizar grafique graficar senale señale identifique ventajas usos importancia funcion funciones concepto tipos ejemplos ejemplo cuantas cuantos ante quien quienes segun con droga manejo control para en a se es son cite citar mecanismo existe hay puede v verdadero detalle desarrolle'.split())
def looksq(q):
    if '?' in q: return True
    w=unicodedata.normalize('NFD',q.split()[0].lower()).encode('ascii','ignore').decode().strip('¿:.,')
    return w in VERBS
def build(key, specs, src_tpl, prefix):
    fn=f'site/data/{key}.json'
    D=json.load(open(fn)) if os.path.exists(fn) else {'key':key,'items':[],'teoria':[],'exams':[],'lessons':[]}
    keep=[i for i in D['items'] if not i['id'].startswith(prefix)]
    seen=[re.sub(r'\W+',' ',i['q'].lower()).strip()[:160] for i in keep]
    new=[]
    for f,tema0 in specs:
        qs = [{'t':tema0,'q':q} for q in qnum.parse(U+f)] if f.startswith('qb_') else parse(U+f,tema0)
        for it in qs:
            n=re.sub(r'\W+',' ',it['q'].lower()).strip()[:160]
            if len(n)<12 or any(difflib.SequenceMatcher(None,n,s).quick_ratio()>0.8 and difflib.SequenceMatcher(None,n,s).ratio()>0.8 for s in seen): continue
            if not looksq(it['q']): DROP.append(it['q'][:90]); continue
            seen.append(n)
            new.append({'id':'%s-%03d'%(prefix,len(new)+1),'m':key,'k':'open','t':it['t'] or tema0,'q':it['q'],'a':'','src':src_tpl})
    D['items']=keep+new
    json.dump(D,open(fn,'w'),ensure_ascii=False)
    return D, len(new)
B=json.load(open('site/bank.json'))
def reg(key,nombre,corto,color,anio,nplan,n):
    B['materias']=[m for m in B['materias'] if m['key']!=key]
    B['materias'].append({'key':key,'nombre':nombre,'corto':corto,'color':color,'n':n,'anio':anio,'nplan':nplan,'nt':0})
    for p in B['plan']:
        if p['n']==nplan: p['key']=key
SRC='Cuestionario de la cátedra (sin respuestas en el Drive: la respuesta la arma Claude)'
# Fisiología
fis=[(f,'Fisiología') for f in ['fi_sn.docx','fi_mi.docx','fi_general1.docx','fi_sangre.docx','fi_gr2.docx','fi_gr3.docx','fi_hierro2.docx','fi_gb.docx','fi_plaq.docx','fi_card1.docx','fi_cardio2.docx','fi_circ1.docx','fi_circ2.docx','fi_circ3.docx','fi_general2.docx','fi_resp3b.docx','fi_resp4.docx','fi_dig.docx','fi_gen123.docx','fi_endo1.docx','fi_endo2sr.docx','fi_endo3ca.docx','fi_gen56.docx','fi_endo6rep.docx']]
D,n=build('fisiologia',fis,SRC,'fisioU')
for m in B['materias']:
    if m['key']=='fisiologia': m['n']=len(D['items'])
print('fisio +',n,len(D['items']))
# Farmacotecnia I
f1=[('ft_c1.docx','Introducción a la farmacotecnia'),('ft_c2.docx','Agua para uso farmacéutico'),('ft_c3.docx','Excipientes'),('ft_c4.docx','Formas farmacéuticas líquidas'),('ft_c5.docx','Disolución y solubilidad'),('ft_c6.docx','Soluciones simples y compuestas'),('ft_c8.docx','Sistemas dispersos'),('ft_c9.docx','Reología'),('ft_c10.docx','Suspensiones'),('ft_c11.docx','Emulsiones')]
D,n=build('ftec1',f1,SRC,'ft1U'); reg('ftec1','Farmacotecnia I','Farmacotecnia I','#6d4c41',4,25,len(D['items'])); print('ft1',n)
f2=[('ft_par.docx','Inyectables'),('ft_f3.docx','Soluciones nasales y bucales'),('ft_f4.docx','Esterilización'),('ft_f5.docx','Soluciones oftálmicas y óticas')]
D,n=build('ftec2',f2,SRC,'ft2U'); reg('ftec2','Farmacotecnia II','Farmacotecnia II','#8d6e63',4,30,len(D['items'])); print('ft2',n)
# Química Biológica (numerados)
qb=[('qb_dig.docx','Digestión'),('qb_bioen.docx','Bioenergética'),('qb_metab.docx','Metabolismo terminal y de glúcidos'),('qb_c9.docx','Metabolismo de lípidos'),('qb_enz.docx','Enzimas y cinética enzimática')]
D,n=build('qbio',qb,SRC,'qbU')
for m in B['materias']:
    if m['key']=='qbio': m['n']=len(D['items'])
print('qbio +',n,len(D['items']))
json.dump(B,open('site/bank.json','w'),ensure_ascii=False)
print('DROP',len(DROP)); print('\n'.join(DROP[:60]))
