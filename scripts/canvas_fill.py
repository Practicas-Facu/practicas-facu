import re
HDR=re.compile(r'\d{1,2}/\d{1,2}/\d{4} [^\n]*SARMIENTO\s*\n?https://kennedy\.instructure\.com\S*\s*\d+/\d+\s*')
def parse(text):
    t=HDR.sub('\n',text)
    parts=re.split(r'P [\d.]+ / [\d.]+ pts regunta \d+',t)[1:]
    out=[]
    for p in parts:
        m=re.search(r'espuestas? correctas?\s*(.*)',p,re.S)
        if not m: continue
        body=p[:m.start()]
        ans=[a.strip() for a in m.group(1).strip().split('\n') if a.strip()]
        ans=[a for a in ans if not a.startswith(('Puntaje','Pregunta','P '))][:4]
        body=re.sub(r'(¡Correcto!|Respondido|Respuesta correcta|Su respuesta:?)','',body)
        lines=[l.strip() for l in body.strip().split('\n') if l.strip()]
        # la última línea antes del marcador es la respuesta del alumno: sacarla
        if len(lines)>=2 and '_' not in lines[-1] and len(lines[-1])<60: lines=lines[:-1]
        q=re.sub(r'\s+',' ',' '.join(lines)).strip()
        if '_' not in q or not ans: continue
        q=re.sub(r'_{3,}','_____',q)
        out.append((q,ans))
    return out
