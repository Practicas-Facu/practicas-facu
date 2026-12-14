"""Convierte el contenido extraído de la app Fisio al esquema de Prácticas Facu."""
import json, re, sys, collections

SRC = sys.argv[1]
OUT = sys.argv[2]
D = json.load(open(f'{SRC}/fisio_data.json'))
B, LESSONS, EXAMS = D['BANK'], D['LESSONS'], D['EXAMS']
FINAL = json.load(open(f'{SRC}/final-bank.json'))
CUADRO = json.load(open(f'{SRC}/cuadro.json'))
ANIM = json.load(open(f'{SRC}/anim.json'))
COMP = json.load(open(f'{SRC}/comparativos.json'))
CAT = json.load(open(f'{SRC}/catedra.json'))
import os
FOTOS = json.load(open(f'{SRC}/fotos.json'))
HAVE = set(os.listdir(os.path.join(os.path.dirname(OUT), '..', 'fotos')))

T_GEN = 'Generalidades, adaptación celular, inflamación y autoinmunidad'
T_LEU = 'Leucemias, linfomas, mieloma, policitemia y hemocromatosis'
T_TRO = 'Trombosis, embolia y aterosclerosis'
T_RES = 'Patología respiratoria y pleural'
T_INT = 'Intestino, malabsorción, diarrea y hemorragia digestiva'
T_HEP = 'Hígado y vías biliares'
T_END = 'Endocrinología (páncreas endocrino, tiroides, paratiroides, hipófisis y suprarrenal)'
CATMAP = {'gen': T_GEN, 'inf': T_GEN, 'neo': 'Neoplasias', 'ane': 'Anemias', 'pol': T_LEU, 'leu': T_LEU,
          'hem': 'Trastornos de la hemostasia y coagulación', 'tro': T_TRO, 'ate': T_TRO,
          'hta': 'Hipertensión arterial', 'isq': 'Cardiopatía isquémica (angina e IAM)', 'ic': 'Insuficiencia cardíaca',
          'arr': 'Arritmias', 'sho': 'Shock', 'res1': T_RES, 'res2': T_RES, 'ple': T_RES,
          'ren1': 'Patología renal', 'ren2': 'Patología renal', 'hd': T_INT, 'dia': T_INT, 'int': T_INT,
          'hep1': T_HEP, 'hep2': T_HEP, 'hep3': T_HEP, 'pan': 'Páncreas exocrino (pancreatitis)',
          'acv': 'Accidente cerebrovascular (ACV)', 'com': 'Coma y trastornos de la conciencia',
          'par': 'Enfermedad de Parkinson y enfermedad de Alzheimer', 'alz': 'Enfermedad de Parkinson y enfermedad de Alzheimer',
          'em': 'Esclerosis múltiple y miastenia gravis', 'pen': T_END, 'pti': T_END, 'tir': T_END, 'hip': T_END, 'sup': T_END}

def clean(s):
    if s is None:
        return None
    s = str(s).strip()
    return s or None

def ex_tags(part, source):
    tags = set()
    if part == 1:
        tags.add('P1')
    elif part == 2:
        tags.add('P2')
    if source and re.search(r'[Ff]inal', source):
        tags.add('F')
    return sorted(tags) or ['F']

def support_text(sp):
    out = []
    if isinstance(sp, dict):
        sp = [sp]
    for s in sp or []:
        if isinstance(s, str):
            out.append(s); continue
        parts = [s.get('title'), s.get('chain'), s.get('why')]
        out.append('\n'.join(p for p in parts if p))
    return '\n\n'.join(out) or None

def conv_options(q):
    opts = q.get('options') or []
    corr = [i for i, o in enumerate(opts) if o.get('correct')]
    fb = q.get('feedback') or {}
    ow = [fb.get(o['letter']) for o in opts] if fb else None
    return opts, corr, ow

MODKW = [('ri', 'Patología renal'), ('renal', 'Patología renal'), ('nefr', 'Patología renal'), ('intestin', T_INT), ('diarr', T_INT), ('hemorragia dig', T_INT),
         ('endocr', T_END), ('tiroid', T_END), ('diabet', T_END), ('suprarren', T_END), ('hep', T_HEP), ('ictericia', T_HEP), ('biliar', T_HEP), ('cirrosis', T_HEP),
         ('parkinson', 'Enfermedad de Parkinson y enfermedad de Alzheimer'), ('alzheimer', 'Enfermedad de Parkinson y enfermedad de Alzheimer'),
         ('acv', 'Accidente cerebrovascular (ACV)'), ('meningi', 'Síndrome meníngeo y meningitis (análisis de LCR)'), ('lcr', 'Síndrome meníngeo y meningitis (análisis de LCR)'),
         ('páncreas exocrino', 'Páncreas exocrino (pancreatitis)'), ('pancreatitis', 'Páncreas exocrino (pancreatitis)'), ('digestiv', T_INT), ('esófago', 'Esófago, estómago y duodeno'),
         ('estómago', 'Esófago, estómago y duodeno'), ('nervioso', 'Coma y trastornos de la conciencia'), ('coma', 'Coma y trastornos de la conciencia'), ('esclerosis', 'Esclerosis múltiple y miastenia gravis'),
         ('miastenia', 'Esclerosis múltiple y miastenia gravis'), ('anemia', 'Anemias'), ('shock', 'Shock'), ('arritm', 'Arritmias'), ('respira', T_RES), ('pulm', T_RES)]
def modmap(mod, q):
    low = (mod or '').lower()
    for kw, t in MODKW:
        if (kw == 'ri' and low.startswith('riñ')) or (kw != 'ri' and kw in low):
            return t
    lowq = (q or '').lower()
    for kw, t in MODKW:
        if kw != 'ri' and kw in lowq:
            return t
    return 'Integración (exámenes modelo)'

items = []
by_num = {}
for q in B:
    it = {'id': 'FP-' + q['id'], 'm': 'fisiopato', 't': q['topic'], 'ex': ex_tags(q.get('part'), q.get('source')),
          'src': clean(q.get('source')), 'rep': 2 if q.get('repeated') else None, 'q': clean(q['prompt']),
          'w': clean(q.get('explanation')), 'x': support_text(q.get('support')), 'ojo': clean(q.get('warning')),
          'ls': (q.get('lesson') or [None])[0]}
    opts, corr, ow = conv_options(q)
    if q['kind'] == 'choice' and opts and corr and q.get('scoreable') is not False:
        it['o'] = [o['text'] for o in opts]
        if ow and any(ow):
            it['ow'] = ow
        letters = ', '.join(opts[i]['letter'] for i in corr)
        it['a'] = ('Correctas: ' if len(corr) > 1 else 'Correcta: ') + letters + ' · ' + ' / '.join(opts[i]['text'] for i in corr)
        if len(corr) == 1:
            it['k'], it['c'] = 'mc', corr[0]
        else:
            it['k'], it['c'] = 'ms', corr
    else:
        it['k'] = 'open'
        if opts:
            it['q'] += '\n' + '\n'.join(f"{o['letter']}) {o['text']}" for o in opts)
        it['a'], it['w'] = it.pop('w'), None
    items.append(it)
    by_num.setdefault(str(q['number']), []).append(it)

norm = lambda s: re.sub(r'\W+', '', (s or '').lower())[:140]
by_prompt = {}
for it in items:
    by_prompt.setdefault(norm(it['q']), it)

exams = []
for e in EXAMS:
    ids = []
    for q in e['questions']:
        opts, corr, ow = conv_options(q)
        prompt = clean(q['prompt'])
        if q.get('instruction'):
            prompt = clean(q['instruction']) + '\n' + prompt if prompt else clean(q['instruction'])
        cand = by_prompt.get(norm(prompt))
        same_opts = cand and cand.get('o') == [o['text'] for o in opts]
        if cand and (same_opts or not opts):
            ids.append(cand['id'])
            continue
        it = {'id': f"FP-{e['id']}-{q['no']}", 'm': 'fisiopato', 't': q.get('module') or 'Examen modelo',
              'ex': ['F'] if 'inal' in e['title'] else ['P2'], 'src': e['title'], 'q': prompt,
              'w': clean(q.get('explanation')), 'hide': True}
        if opts and corr and len(corr) >= 1 and not q.get('development'):
            it['o'] = [o['text'] for o in opts]
            if ow and any(ow):
                it['ow'] = ow
            letters = ', '.join(opts[i]['letter'] for i in corr)
            it['a'] = ('Correctas: ' if len(corr) > 1 else 'Correcta: ') + letters
            it['k'], it['c'] = ('mc', corr[0]) if len(corr) == 1 else ('ms', corr)
        else:
            it['k'] = 'open'
            if opts:
                it['q'] += '\n' + '\n'.join(f"{o['letter']}) {o['text']}" for o in opts)
            if q.get('rows'):
                it['q'] += '\n' + '\n'.join(' | '.join(map(str, r)) if isinstance(r, list) else str(r) for r in q['rows'])
            it['a'] = clean(q.get('sample')) or it.pop('w')
            it['w'] = clean(q.get('explanation')) if q.get('sample') else None
        # el tema de examen: si hay base, tomamos el tema del banco
        base = by_num.get(str(q.get('base')))
        if base:
            it['t'] = base[0]['t']
        else:
            it['t'] = modmap(it['t'], it['q'])
        items.append(it)
        ids.append(it['id'])
    exams.append({'id': 'FP-' + e['id'], 'title': e['title'], 'src': clean(e.get('source')), 'items': ids})

for f in FINAL:
    items.append({'id': 'FP-FIN-' + str(f['id']), 'm': 'fisiopato', 't': CATMAP.get(f['t'], CAT.get(f['t'], {}).get('title', f['t'])),
                  'ex': ['F'], 'k': 'open', 'q': clean(f['q']), 'kp': f.get('k') or None, 'a': clean(f.get('a')),
                  'src': 'Preguntas a desarrollar para el final · ' + CAT.get(f['t'], {}).get('title', f['t'])})

# teoría: fichas por sistema + cuadros comparativos + mini clases
anim = {a['id']: a for a in ANIM}
systems = collections.OrderedDict()
seen = set()
for c in CUADRO:
    a = anim.get(c['id'], {})
    seen.add(c['id'])
    imgs = [{'f': x['f'], 'c': x.get('c')} for x in FOTOS.get(c['id'], []) if x['f'].split('/')[-1] in HAVE]
    systems.setdefault(c['s'], []).append({'n': c['n'], 'img': imgs or None, 'hot': c.get('hot') or None, 'E': clean(a.get('E') or c.get('E')),
                                          'M': clean(c.get('M')), 'F': a.get('F') or None, 'C': clean(a.get('C') or c.get('C')),
                                          'L': clean(a.get('D') or c.get('L')), 'p': clean(a.get('p'))})
for a in ANIM:
    if a['id'] in seen:
        continue
    systems.setdefault(a['s'], []).append({'n': a['n'], 'hot': a.get('hot') or None, 'E': clean(a.get('E')), 'F': a.get('F') or None,
                                          'C': clean(a.get('C')), 'L': clean(a.get('D')), 'p': clean(a.get('p'))})
teoria = []
for s, fichas in systems.items():
    teoria.append({'t': 'Fichas · ' + s, 'tit': f'{s}: {len(fichas)} patologías', 'fichas': [{k: v for k, v in f.items() if v} for f in fichas]})
comp_by = collections.OrderedDict()
for c in COMP:
    comp_by.setdefault(c['s'], []).append({'t': c['t'], 'h': c['h'], 'rows': c['rows']})
for s, tbs in comp_by.items():
    teoria.append({'t': 'Comparativos · ' + s, 'tit': f'Cuadros comparativos: {s}', 'tb': tbs})

lessons = {k: {kk: vv for kk, vv in v.items() if vv} for k, v in LESSONS.items()}
items = [{k: v for k, v in q.items() if v not in (None, [], '')} for q in items]

out = {'key': 'fisiopato', 'items': items, 'teoria': teoria, 'exams': exams, 'lessons': lessons}
json.dump(out, open(OUT, 'w'), ensure_ascii=False, separators=(',', ':'))
print(len(items), collections.Counter(q['k'] for q in items), collections.Counter(q.get('hide', False) for q in items))
print('exams', [(e['title'], len(e['items'])) for e in exams])
print('teoria', len(teoria), 'topics', len({q['t'] for q in items}))
print(sorted(collections.Counter(q['t'] for q in items).items(), key=lambda x: -x[1])[:40])
import os; print(os.path.getsize(OUT))
