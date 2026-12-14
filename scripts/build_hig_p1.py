"""Suma a Higiene el «Choice 1° Parcial Resuelto (2).docx»: respuesta = opción resaltada en amarillo;
el texto en rojo del archivo son correcciones del autor y van como nota."""
import json, re
qs = json.load(open('/home/claude/hig/p1.json'))
FIX = {12: (1, "El archivo no tenía la respuesta resaltada; la resolvió Claude: en caldo verde brillante lactosa bilis los positivos muestran turbidez y gas (ese caldo no tiene indicador de pH)."),
       13: (3, "El archivo no tenía la respuesta resaltada; la resolvió Claude: el recuento de S. aureus es por siembra directa en Baird-Parker (sin enriquecimiento), la yema evidencia lecitinasa (no coagulasa) y el telurito, la glicina y el cloruro de litio sí inhiben la flora acompañante.")}
def tema(q):
    s = q.lower()
    if 'fenol' in s or 'desinfec' in s or 'antisep' in s: return 'Desinfección y valoración de desinfectantes'
    if 'polución' in s or 'efluente' in s: return 'Polución de recursos hídricos y efluentes'
    if 'alimentos' in s or 'staphylococ' in s: return 'Controles higiénicos de alimentos, medicamentos y cosméticos'
    if 'higiene' in s or 'saneamiento' in s: return 'Conceptos de higiene y saneamiento'
    return 'Agua potable: calidad, análisis y potabilización'
d = json.load(open('site/data/higiene.json'))
d['items'] = [x for x in d['items'] if not x['id'].startswith('HY-P1R-')]
add = []
for n, q in enumerate(qs, 1):
    if n in FIX: c, ojo = FIX[n]
    else: c, ojo = q['hl'][0], None
    o = [re.sub(r'\s*\(¿\?\)\s*$', '', x).strip() for x in q['o']]
    notes = [f"{chr(97+i)}) {r.strip('() ')}" for i, r in enumerate(q['red']) if r]
    w = ("Correcciones anotadas en el archivo: " + "; ".join(notes) + ".") if notes else None
    qq = q['q']
    if n == 14:
        qq += "\n\nDesinfectante problema frente a fenol 5 % (+ = crecimiento, − = sin crecimiento):\nDilución 1/60: 5 min −, 10 min −, 15 min −\nDilución 1/70: 5 min +, 10 min −, 15 min −\nDilución 1/80: 5 min +, 10 min −, 15 min +\nDilución 1/90: 5 min +, 10 min +, 15 min −\nDilución 1/100: 5 min +, 10 min +, 15 min +"
    it = {"id": f"HY-P1R-{n:02d}", "m": "higiene", "t": tema(q['q']), "ex": ["P1"], "k": "mc", "q": qq, "o": o, "c": c, "a": o[c],
          "src": "Choice 1.° parcial resuelto (Drive, 37.Higiene)"}
    if w: it["w"] = w
    if ojo: it["ojo"] = ojo
    add.append(it)
d['items'] += add
json.dump(d, open('site/data/higiene.json', 'w'), ensure_ascii=False, separators=(',', ':'))
b = json.load(open('site/bank.json'))
for m in b['materias']:
    if m['key'] == 'higiene': m['n'] = len(d['items'])
json.dump(b, open('site/bank.json', 'w'), ensure_ascii=False, separators=(',', ':'))
print(len(add), len(d['items']))
