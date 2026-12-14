"""Convierte los compendios del proyecto en un banco unificado para la app de práctica.

Esquema de cada ítem (claves cortas para achicar el archivo):
  id   identificador único               m    materia
  t    tema                              ex   lista de instancias: 'P1','P2','F'
  k    tipo: mc | vf | open | prob       q    enunciado
  o    opciones (mc)                     c    índice correcto (mc) / True|False (vf)
  ow   por qué de cada opción (si hay)   a    respuesta
  w    por qué                           wn   por qué no las otras
  x    explicación "en criollo"          src  dónde se tomó
  rep  nº de fuentes (repetida)          d    datos (prob)
  pi   qué nos piden (prob)              s    pasos [{t,e,f,c,r}] (prob)
  chk  chequeo                           ojo  advertencia
"""
import json, glob, re, sys, os

SRC = sys.argv[1]
OUT = sys.argv[2]

def clean(s):
    if s is None:
        return None
    s = str(s).strip()
    return s or None

OPT_RE = re.compile(r'^\s*(?:\(?([a-hA-H])\s*[\.\)\-]|([ivxIVX]{1,4})\s*[\.\)\-]|(\d)\s*[\.\)\-])\s+(.+)$')

def marker_of(line):
    m = OPT_RE.match(line)
    if not m:
        return None, None
    mk = (m.group(1) or m.group(2) or m.group(3)).lower()
    return mk, m.group(4).strip()

def split_sections(rest):
    """rest = texto después de 'RESPUESTA · '."""
    keys = [('w', 'Por qué:'), ('wn', 'Por qué no las otras:'), ('ojo', 'OJO ·'),
            ('nota', 'Nota:'), ('chk', 'Chequeo:')]
    out = {}
    cur = 'a'
    buf = []
    for line in rest.split('\n'):
        hit = None
        for k, lab in keys:
            if line.startswith(lab):
                hit = (k, lab)
                break
        if hit:
            out[cur] = '\n'.join(buf).strip()
            cur = hit[0]
            buf = [line[len(hit[1]):].strip()]
        else:
            buf.append(line)
    out[cur] = '\n'.join(buf).strip()
    return out

def exam_tags_bio(item, comp=None):
    tags = set()
    if comp == 'C1P':
        tags.add('P1')
    if comp == 'C2P':
        tags.add('P2')
    src = (item.get('tomada_en') or '') + ' ' + item.get('tipo', '')
    if 'Final' in src or comp is None:
        tags.add('F')
    if 'arcial' in src:
        if '1' in src.split('arcial')[0][-6:] or '1.er' in src or '1er' in src:
            tags.add('P1')
    return sorted(tags)

def rep_of(tipo):
    m = re.search(r'repetida \((\d+) fuentes\)', tipo or '')
    return int(m.group(1)) if m else None

def parse_bio(item, expl, comp=None):
    texto = item['texto']
    if 'RESPUESTA · ' in texto:
        qpart, rest = texto.split('RESPUESTA · ', 1)
    else:
        qpart, rest = texto, ''
    sec = split_sections(rest)
    tipo = item.get('tipo', '')
    base = {
        'id': ('BF-' + (item.get('uid') or item['id']) + ('-' + comp if comp else '')),
        'm': 'biofarmacia',
        't': item['tema'],
        'ex': exam_tags_bio(item, comp),
        'src': clean(item.get('tomada_en')) or ({'C1P': 'Compendio 1.er parcial', 'C2P': 'Compendio 2.º parcial'}.get(comp)),
        'rep': rep_of(tipo),
        'a': clean(sec.get('a')),
        'w': clean(sec.get('w')),
        'wn': clean(sec.get('wn')),
        'chk': clean(sec.get('chk')),
        'x': clean(expl),
    }
    qpart = qpart.strip()
    # Problemas con pasos (formato del compendio de parciales)
    if 'Paso 1' in qpart and ('ENUNCIADO' in qpart or 'Se pide' in qpart):
        head, steps_txt = qpart.split('Paso 1', 1)
        steps_txt = 'Paso 1' + steps_txt
        head = head.replace('ENUNCIADO ORIGINAL  · transcripto del archivo de origen', '').strip()
        pide = None
        if 'Se pide:' in head:
            head, pide = head.split('Se pide:', 1)
        head = re.sub(r'DATOS CLAVE DEL ENUNCIADO.*', '', head, flags=re.S).strip()
        steps = []
        for chunk in re.split(r'\n(?=Paso \d+ — )', steps_txt):
            lines = chunk.strip().split('\n')
            title = re.sub(r'^Paso \d+ — ', '', lines[0]).strip()
            body = '\n'.join(lines[1:]).strip()
            steps.append({'t': title, 'e': body})
        base.update({'k': 'prob', 'q': head, 'pi': clean(pide), 's': steps})
        base['t'] = item['tema']
        return base
    lines = [l for l in qpart.split('\n')]
    opts = []
    stem = []
    for l in lines:
        mk, txt = marker_of(l)
        if mk is not None:
            opts.append((mk, txt))
        elif opts and l.strip():
            # continuación de una opción
            opts[-1] = (opts[-1][0], opts[-1][1] + ' ' + l.strip())
        else:
            stem.append(l)
    stem_txt = '\n'.join(stem).strip()
    ans = base['a'] or ''
    if tipo.startswith('Verdadero') or tipo.startswith('VF') or re.match(r'^(Verdadero|Falso)\b', ans):
        if re.match(r'^Verdadero\b', ans) or re.match(r'^Falso\b', ans):
            base.update({'k': 'vf', 'q': re.sub(r"^V/F:\s*", '', stem_txt), 'c': ans.startswith('Verdadero')})
            return base
    if len(opts) >= 2:
        mk, _ = marker_of(ans.split('\n')[0] + ' x') if ans else (None, None)
        idx = None
        if mk is not None:
            for i, (m, _) in enumerate(opts):
                if m == mk:
                    idx = i
                    break
        if idx is None and ans:
            a0 = re.sub(r'\W+', ' ', ans.lower())[:30].strip()
            for i, (m, t) in enumerate(opts):
                t0 = re.sub(r'\W+', ' ', t.lower())[:30].strip()
                if t0 and (a0.startswith(t0[:20]) or t0.startswith(a0[:20])):
                    idx = i
                    break
        if idx is not None:
            base.update({'k': 'mc', 'q': stem_txt, 'o': [t for _, t in opts], 'c': idx})
            return base
        base.update({'k': 'open', 'q': stem_txt + '\n' + '\n'.join(f'{m}) {t}' for m, t in opts)})
        return base
    base.update({'k': 'open', 'q': qpart})
    return base

def band_name(b):
    return re.sub(r'^\d+\s+', '', b).strip()

FIRST = {'Estadística y calibración', 'Equilibrio ácido-base y volumetría', 'Ácido-base', 'Complejos', 'Redox'}

def exam_tags_qa(it):
    tags = set()
    num = int(re.match(r'^(\d+)', it['banda']).group(1)) if re.match(r'^(\d+)', it['banda']) else 0
    srcs = ' '.join(it.get('tomado_en') or [])
    if re.search(r'[Ff]inal', srcs):
        tags.add('F')
    if re.search(r'[Pp]arcial|P1|P2', srcs):
        tags.add('P1' if num and num <= 4 else 'P2')
    if not tags:
        tags.add('P1' if num and num <= 4 else 'P2')
    return sorted(tags)

def parse_qa(it):
    steps = []
    for p in it.get('pasos') or []:
        steps.append({k2: clean(p.get(k1)) for k1, k2 in
                      [('titulo', 't'), ('explicacion', 'e'), ('formula', 'f'), ('de_donde_sale', 'ds'),
                       ('cuenta', 'c'), ('resultado', 'r')] if clean(p.get(k1))})
    q = {
        'id': 'QA-' + it['id'],
        'm': 'analitica2',
        't': band_name(it['banda']),
        'ex': exam_tags_qa(it),
        'src': ' · '.join(it.get('tomado_en') or []) or None,
        'q': clean(it['enunciado']),
        'pi': clean(it.get('que_nos_piden')),
        'd': it.get('datos') or None,
        's': steps,
        'a': clean(it.get('respuesta_final')),
        'chk': clean(it.get('chequeo')),
        'x': clean(it.get('en_criollo')),
        'ojo': clean(it.get('ojo')),
        'k': 'prob',
        'tit': clean(it.get('titulo')),
    }
    if q['src'] and len(q['src']) > 1:
        q['rep'] = len(it.get('tomado_en') or []) if len(it.get('tomado_en') or []) > 1 else None
    opts = it.get('opciones') or []
    if opts and sum(1 for o in opts if o.get('correcta') is True) == 1:
        q['k'] = 'mc'
        q['o'] = [o['opcion'] for o in opts]
        q['c'] = next(i for i, o in enumerate(opts) if o.get('correcta') is True)
        q['ow'] = [o.get('por_que') for o in opts]
    return q

items = []
theory = {'biofarmacia': [], 'analitica2': []}

# ---- Biofarmacia: compendio final (G) ----
for f in sorted(glob.glob(os.path.join(SRC, 'didactico_G*_items.json'))):
    g = os.path.basename(f).split('_')[1]
    d = json.load(open(f))
    out = json.load(open(f.replace('_items', '_out')))
    for it in d['items']:
        items.append(parse_bio(it, out['items'].get(it['id'])))
    for th in out['temas']:
        theory['biofarmacia'].append({'t': th['tema'], 'tit': th['titulo'], 'p': th.get('parrafos'),
                                     'an': th.get('analogia'), 'ej': th.get('ejemplo'), 'gl': th.get('glosario')})
# ---- Biofarmacia: compendios de parciales (H) ----
for f in sorted(glob.glob(os.path.join(SRC, 'didacticoP_H*_items.json'))):
    d = json.load(open(f))
    out = json.load(open(f.replace('_items', '_out')))
    for it in d['items']:
        items.append(parse_bio(it, out['items'].get(it['uid']), comp=it['comp']))
    for th in out['temas']:
        theory['biofarmacia'].append({'t': th['tema'], 'tit': th['titulo'], 'p': th.get('parrafos'),
                                     'an': th.get('analogia'), 'ej': th.get('ejemplo'), 'gl': th.get('glosario')})

# ---- Química Analítica II ----
for f in sorted(glob.glob(os.path.join(SRC, 'resuelto_*.json'))):
    if 'PARCIAL' in f:
        continue
    d = json.load(open(f))
    for it in d['items']:
        items.append(parse_qa(it))
        anexo = it.get('anexo_vf') or []
        if isinstance(anexo, dict):
            anexo = [anexo]
        for vf in anexo:
            for j, row in enumerate(vf.get('filas') or []):
                items.append({'id': f"QA-{it['id']}-VF{j+1}", 'm': 'analitica2', 't': band_name(it['banda']),
                              'ex': ['F'], 'k': 'vf', 'q': row['afirmacion'], 'c': row['correcta'] == 'V',
                              'a': 'Verdadero' if row['correcta'] == 'V' else 'Falso',
                              'w': clean(row.get('justificacion')), 'src': vf.get('titulo')})
    for th in d['temas']:
        theory['analitica2'].append({'t': band_name(th['banda']), 'tit': th['titulo'], 'p': th.get('parrafos'),
                                     'an': th.get('analogia'), 'fk': th.get('formulas_clave'),
                                     'et': th.get('errores_tipicos'), 'gl': th.get('glosario')})

# dedupe por enunciado idéntico dentro de la materia
seen = {}
final = []
for q in items:
    key = (q['m'], re.sub(r'\W+', '', (q.get('q') or '').lower())[:160])
    if key[1] and key in seen:
        prev = seen[key]
        prev['ex'] = sorted(set(prev['ex']) | set(q['ex']))
        continue
    seen[key] = q
    final.append(q)

# limpiar None
final = [{k: v for k, v in q.items() if v not in (None, [], '')} for q in final]
for m in theory:
    theory[m] = [{k: v for k, v in t.items() if v not in (None, [], '')} for t in theory[m]]

for key in ('biofarmacia', 'analitica2'):
    out = {'key': key, 'items': [q for q in final if q['m'] == key], 'teoria': theory[key], 'exams': [], 'lessons': {}}
    json.dump(out, open(os.path.join(OUT, key + '.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
from collections import Counter
print('items', len(final), Counter((q['m'], q['k']) for q in final))
