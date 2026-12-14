import re, docx, sys
sys.path.insert(0,'/home/claude/build'); import colorqa
QS=re.compile(r'^\s*(\d{1,3})\s*[\.\)\-]+\s*(.+)')
def runs_mark(p, mode):
    cn=colorqa.pcolor(p); tot=sum(cn.values()) or 1
    if mode=='red': m=sum(v for k,v in cn.items() if k and k[:6] in ('FF0000','C00000','E36C09','FF3333') )
    elif mode=='hl': m=sum(v for k,v in cn.items() if k and k.endswith('/HL'))
    else: m=0
    return m/tot
def parse_docx(path, mode, qstart=None):
    paras=[p for p in docx.Document(path).paragraphs if p.text.strip()]
    blocks=[]; cur=None
    for p in paras:
        t=re.sub(r'\s+',' ',p.text).strip()
        mk=runs_mark(p,mode)
        isq = bool(QS.match(t)) or (qstart and qstart(t))
        if isq and mk<0.5:
            q=QS.match(t).group(2) if QS.match(t) else t
            cur={'q':q,'o':[],'c':[]}; blocks.append(cur); continue
        if cur is None: continue
        if len(t)>400: continue
        cur['o'].append(re.sub(r'^[a-h]\s*[\)\.\-]\s*','',t)); 
        if mk>=0.5: cur['c'].append(len(cur['o'])-1)
    return blocks
def parse_star(text):
    L=[l.strip() for l in text.split('\n') if l.strip()]
    blocks=[];cur=None
    for l in L:
        m=QS.match(l)
        if m and not re.match(r'^[a-h]\)',l):
            cur={'q':m.group(2),'o':[],'c':[]}; blocks.append(cur); continue
        if cur is None: continue
        om=re.match(r'^([a-h])\s*[\)\.\-]\s*(.*)',l)
        if om:
            txt=om.group(2); star=txt.rstrip().endswith('*')
            cur['o'].append(txt.rstrip(' *')); 
            if star: cur['c'].append(len(cur['o'])-1)
        elif cur['o']: cur['o'][-1]+=' '+l.rstrip(' *'); 
        else: cur['q']+=' '+l
        if cur['o'] and l.endswith('*') and (len(cur['o'])-1) not in cur['c'] and not om: cur['c'].append(len(cur['o'])-1)
    return blocks
