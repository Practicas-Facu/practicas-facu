import json, sys, re
sys.path.insert(0, '.')
from docxbank import parse
qs, tot = parse('/home/claude/inmuno/f1.docx')
T = [("Hipersensibilidad y autoinmunidad", r"hipersensib|alerg|autoinm|toleranc|anafil"),
     ("Inmunoglobulinas y linfocitos B", r"\bLB\b|linfocitos? B|inmunoglobul|\bIg[AGMED]?\b|anticuerp|isotipo|plasmocit"),
     ("Linfocitos T y presentación antigénica", r"\bLT|linfocitos? T|MHC|CMH|presentaci|timo|CD4|CD8|TCR"),
     ("Inmunidad innata e inflamación", r"innata|inflama|complement|fagoc|neutr[oó]fil|macr[oó]fag|citoquin|quimioquin|NK|opsonin|TLR"),
     ("Vacunas, trasplante e inmunodiagnóstico", r"vacun|trasplant|rechazo|ELISA|aglutin|precipit|inmunodiagn"),]
def tema(q):
    s = q['q'] + ' ' + ' '.join(q['o'])
    for t, rx in T:
        if re.search(rx, s, re.I): return t
    return "Inmunología general"
out = []
for n, q in enumerate(qs, 1):
    it = {"id": f"inm-{n:03d}", "m": "inmuno", "t": tema(q), "q": q['q'], "o": q['o'], "src": "Final Inmunología 2020 (rejunte con respuestas en rojo)"}
    if len(q['c']) == 1: it.update(k="mc", c=q['c'][0], a=q['o'][q['c'][0]])
    else: it.update(k="ms", c=q['c'], a="; ".join(q['o'][i] for i in q['c']))
    out.append(it)
json.dump({"key": "inmuno", "items": out, "teoria": [], "exams": [], "lessons": {}}, open('site/data/inmuno.json', 'w'), ensure_ascii=False, separators=(',', ':'))
b = json.load(open('site/bank.json'))
pl = [p for p in b['plan'] if 'nmunolog' in p['nombre']][0]
b['materias'] = [m for m in b['materias'] if m['key'] != 'inmuno']
b['materias'].append({'key': 'inmuno', 'nombre': pl['nombre'], 'corto': 'Inmuno', 'color': '#00897b', 'n': len(out), 'anio': pl['anio'], 'nplan': pl['n'], 'nt': 0})
pl['key'] = 'inmuno'
json.dump(b, open('site/bank.json', 'w'), ensure_ascii=False, separators=(',', ':'))
import collections; print(len(out), tot, pl, collections.Counter(x['t'] for x in out))
