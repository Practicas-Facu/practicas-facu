"""Cuestionarios pregunta-respuesta en .docx: pregunta = párrafo numerado (o que termina en ?), respuesta = lo que sigue."""
import re
from docx import Document
def parse(path):
    d = Document(path); items = []; tema = None; cur = None
    paras = [p for p in d.paragraphs if p.text.strip()]
    for i, p in enumerate(paras):
        t = re.sub(r'\s+', ' ', p.text).strip()
        nxt = paras[i+1] if i+1 < len(paras) else None
        ppr = p._p.pPr; isn = ppr is not None and ppr.numPr is not None
        nxt_isn = nxt is not None and nxt._p.pPr is not None and nxt._p.pPr.numPr is not None
        isq = (('?' in t and len(t) < 300) or t.startswith('¿') or (isn and not nxt_isn and len(t) < 300 and not t.endswith('.'))) and not t.isupper()
        nxt_q = nxt is not None and ('?' in nxt.text or nxt.text.strip().startswith('¿'))
        if isq:
            cur = {'t': tema, 'q': re.sub(r'^\s*\d+\s*[\)\.\-]\s*', '', t), 'a': []}; items.append(cur); continue
        if not isn and len(t) < 60 and not t.endswith('.') and nxt_q:
            tema = t; cur = None; continue
        if cur is not None: cur['a'].append(t)
    return [x for x in items if x['a']]
