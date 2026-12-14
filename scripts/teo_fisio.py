import re,json
L=open('/home/claude/fisio/res.txt').read().split('\n')
start=318
secs=[];cur=None;intro=[]
def clean(s): return s.replace('\\.','.').replace('\\-','-').replace('\\*','*').strip()
for l in L[start:]:
    s=clean(l)
    m=re.match(r'^(\d+)\.(\d+) (.+?)\s*★*$',s)
    if m and int(m.group(1))<=9 and len(s)<110 and not s.startswith(('1.ª','2.ª','3.ª')):
        cur={'n':m.group(1)+'.'+m.group(2),'t':m.group(3).strip(),'lines':intro[:]};intro=[];secs.append(cur);continue
    if re.match(r'^\d\. [A-ZÁÉÍÓÚ][^:]{3,70}$',s) and int(s[0])<=9 and (cur is None or not cur['lines'] or True) and s[0]!='0' and not s.endswith(':') and len(s)<80 and re.match(r'^\d\. (Medio|Sistema|Sangre|Riñón|Casos)',s):
        cur=None;intro=['▸ '+s[3:]];continue
    if cur is None: 
        if s: intro.append(s)
        continue
    cur['lines'].append(s)
SUB=('Cómo te lo pueden pedir','Cómo desarrollarlo','Valores y datos para decir','Si te repreguntan','Ojo con estas trampas')
T=[]
for c in secs:
    p=[];tb=[];tab=None
    for s in c['lines']:
        if s.startswith('|'):
            cells=[x.strip() for x in s.strip('|').split('|')]
            if all(re.fullmatch(r':?-+:?',x) or x=='' for x in cells): continue
            if tab is None: tab={'t':'Cuadro','h':cells,'rows':[]};tb.append(tab)
            else: tab['rows'].append(cells)
            continue
        tab=None
        if not s: continue
        if s in SUB or s.startswith(SUB[0]):
            if s.startswith(SUB[0]): p.append('▸ '+s); continue
            p.append('▸ '+s); continue
        p.append(s)
    for t_ in tb:
        n=len(t_['h'])
        if t_['h'][-1]=='' and all(len(r)==n for r in t_['rows']): pass
    d={'t':c['t'],'tit':c['n']+' · '+c['t'],'p':p}
    if tb:
        for i,t_ in enumerate(tb): t_['t']='Cuadro %d'%(i+1)
        d['tb']=tb
    T.append(d)
if __name__=='__main__':
    print(len(T)); 
    for d in T: print(d['tit'],len(d['p']),len(d.get('tb',[])),sum(len(x) for x in d['p']))
