import json, sys, re
sys.path.insert(0, '.')
from qa_docx import parse
it = parse('/home/claude/qmed/cuest.docx')
FIXT = {'Grupo que derivado del guanidino (carga positiva dispersa)': 'Antihipertensivos y grupo guanidino'}
out = []
for n, x in enumerate(it, 1):
    t = (x['t'] or 'Química medicinal general').rstrip(':').strip()
    t = FIXT.get(t, t)
    a = '\n'.join(x['a'])
    d = {"id": f"qm-{n:03d}", "m": "qmed", "t": t, "k": "open", "q": x['q'], "a": a, "src": "Cuestionario 1.er parcial Química Medicinal (Drive, respuestas de alumnos)"}
    if len(x['a']) > 1: d["kp"] = [s[:140] for s in x['a'] if len(s) > 15][:6]
    out.append(d)
json.dump({"key": "qmed", "items": out, "teoria": [], "exams": [], "lessons": {}}, open('site/data/qmed.json', 'w'), ensure_ascii=False, separators=(',', ':'))
b = json.load(open('site/bank.json'))
pl = [p for p in b['plan'] if 'edicinal' in p['nombre']][0]
b['materias'] = [m for m in b['materias'] if m['key'] != 'qmed']
b['materias'].append({'key': 'qmed', 'nombre': pl['nombre'], 'corto': 'Q. Medicinal', 'color': '#5e35b1', 'n': len(out), 'anio': pl['anio'], 'nplan': pl['n'], 'nt': 0})
pl['key'] = 'qmed'
json.dump(b, open('site/bank.json', 'w'), ensure_ascii=False, separators=(',', ':'))
print(len(out), pl)
