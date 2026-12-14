import docx,re
def parse(path):
    out=[]
    for p in docx.Document(path).paragraphs:
        t=p.text.strip()
        if not t: continue
        if t.startswith('¿') or t.endswith('?'): out.append({'q':t,'a':[]})
        elif out: out[-1]['a'].append(t)
    return [x for x in out if x['a']]
