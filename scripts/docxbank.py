"""Parser genérico de choices en .docx donde la respuesta está marcada con color, resaltado o negrita.
Uso: from docxbank import parse; qs = parse(path, mark='color'|'hl'|'bold')"""
import re
from docx import Document

OPT = re.compile(r'^\s*([a-hA-H])\s*[\)\.\-]\s*(.+)$')

def _mark(r, mark):
    if not r.text.strip():
        return None
    if mark == 'hl':
        return bool(r.font.highlight_color)
    if mark == 'bold':
        return bool(r.bold)
    try:
        c = r.font.color
        return bool(c and c.type and c.rgb and str(c.rgb) not in ('000000', '1F1F1F', '222222', '262626', '0D0D0D'))
    except Exception:
        return False

def parse(path, mark='color', min_ratio=0.5):
    d = Document(path)
    qs, cur = [], None
    for p in d.paragraphs:
        t = re.sub(r'\s+', ' ', p.text).strip()
        if not t:
            continue
        ppr = p._p.pPr
        np_ = ppr.numPr if ppr is not None else None
        il = np_.ilvl.val if (np_ is not None and np_.ilvl is not None) else None
        n = sum(len(r.text.strip()) for r in p.runs) or 1
        m = sum(len(r.text.strip()) for r in p.runs if _mark(r, mark))
        marked = m / n >= min_ratio
        mo = OPT.match(t)
        is_opt = (il is not None and il >= 1) or (mo is not None and cur is not None)
        if is_opt and cur is not None:
            txt = mo.group(2).strip() if mo else t
            cur['o'].append(txt); cur['m'].append(marked)
        else:
            if cur is not None and not cur['o']:
                cur['q'] += ' ' + t
                continue
            cur = {'q': re.sub(r'^\s*\d+\s*[\)\.\-]\s*', '', t), 'o': [], 'm': []}
            qs.append(cur)
    out = []
    for q in qs:
        if len(q['o']) < 2 or not any(q['m']):
            continue
        q['c'] = [i for i, x in enumerate(q['m']) if x]
        out.append(q)
    return out, len(qs)
