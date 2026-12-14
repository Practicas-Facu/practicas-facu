"""Farmacología II: banco consolidado resuelto (finales 13/12/2023, 06/12/2023 y rejunte)."""
import re, json, sys, collections
SRC, OUT = sys.argv[1], sys.argv[2]
t = open(SRC).read()
t = re.sub(r'Banco de Preguntas Consolidado — Farmacología II Page \d+ of \d+', '', t)
t = t.replace('\\.', '.')
parts = re.split(r'\n(\d+)\. ', '\n' + t.split('\n', 3)[-1])

TOP = [
 ('Antimicrobianos: antibióticos', r'antibi|penicil|cefalo|carbapen|aminogluc|gentamic|amikac|tetracic|doxicic|macról|azitrom|claritrom|eritrom|quinolon|ciproflox|levoflox|vancomic|linezol|clindam|lincosam|cloranfen|sulfam|trimetoprim|metronid|nitrofur|fusídic|betalact|daptom|colistin|polimix|rifamp|isoniaz|etambut|pirazinam|tubercul|bacteri|ribosom|translocaci'),
 ('Antimicrobianos: antivirales, antimicóticos y antiparasitarios', r'antivir|retrovir|HIV|VIH|aciclovir|ganciclovir|oseltamivir|proteasa|transcriptasa|lamivud|abacavir|efavirenz|zidovud|tenofovir|enfuvirt|antimicót|antifúng|hongo|nistatin|anfoteric|azol\b|fluconaz|ketoconaz|itraconaz|terbinaf|griseof|equinocand|caspofung|antiparasit|antihelm|albendaz|mebendaz|ivermect|praziquant|antipalúd|malaria|cloroquin|protozo'),
 ('Hemostasia: anticoagulantes, antiagregantes y fibrinolíticos', r'anticoag|heparin|HBPM|warfar|acenocum|cumar|vitamina K|antiagreg|plaquet|aspirina|clopidogrel|prasugrel|ticagrelor|ticlopid|abciximab|tirofib|eptifib|P2Y12|IIb/IIIa|fibrinol|trombol|alteplas|estreptoquin|dabigatr|rivaroxab|apixab|factor Xa|trombina|hematín|hierro|anemia|eritropoy|B12|fólico'),
 ('Cardiovascular y renal', r'diurét|furosem|clortalid|tiazid|hidroclorot|espironol|amilorid|manitol|acetazol|henle|túbulo|antihipert|hipertens|IECA|enalapril|captopril|ARA ?II|losartán|sartán|betabloq|propranol|atenolol|carvedil|bisoprol|calcio antag|bloqueante.*calcio|amlodip|nifedip|verapam|diltiaz|nitrat|nitroglic|angina|antiarrít|arritm|amiodar|lidocaín|digox|digit|insuficiencia cardíaca|inotróp|hipolipem|estatina|colesterol|fibrato|ezetim|vasodilat|hidralaz|minoxid|clonid|metildopa'),
 ('SNC: psicofármacos', r'antidepres|ISRS|fluoxet|sertral|paroxet|citalop|tricíclic|amitript|imipram|IMAO|venlafax|mirtazap|bupropi|litio|bipolar|antipsicót|neurolépt|halopérid|clorprom|clozap|olanzap|risperid|quetiap|aripipraz|esquizofr|extrapiram|disquinesia|acatisia|benzodiaz|ansiolít|diazep|lorazep|alprazol|clonazep|midazol|flumazen|hipnót|zolpidem|insomnio|barbitúr|buspir|serotonin'),
 ('SNC: antiepilépticos, antiparkinsonianos, opioides y anestésicos', r'antiepil|epileps|convuls|fenitoín|carbamazep|valpro|lamotrig|levetirac|etosux|gabapent|pregabal|topiram|fenobarb|parkinson|levodopa|carbidopa|dopamin|bromocrip|pramipex|selegil|amantad|alzheimer|donepez|memant|opioid|morfin|codeín|fentan|metadon|tramadol|naloxon|naltrex|buprenorf|meperid|anestés|propofol|ketamin|halotan|sevoflur|isoflur|óxido nitroso|tiopental|bupivac|anestésico local|bloqueante neuromusc|succinilcol|rocuron'),
 ('Endocrino y metabolismo', r'insulin|diabet|metformin|sulfonilur|glibencl|gliptin|glitaz|SGLT|GLP|acarbos|hipogluc|tiroid|levotirox|propiltiour|metimazol|corticoid|glucocort|prednis|dexameta|hidrocort|cortisol|mineralocort|estrógen|gestág|progest|anticonceptiv|andróg|testoster|tamoxif|raloxif|osteopor|bifosfon|calcitonin|vitamina D|hormona del crecimiento|hipófis|oxitoc|vasopres|desmopres'),
 ('Respiratorio, digestivo e histamina', r'asma|broncodilat|salbutam|salmeterol|formoter|ipratrop|tiotrop|teofil|montelukast|leucotrien|antitus|mucolít|antihistam|H1\b|H2\b|ranitid|famotid|omeprazol|bomba de protones|IBP|antiácid|sucralf|misoprost|antiemét|ondansetr|metoclopram|domperid|laxant|loperam|antidiarr|úlcera|Helicobacter|EPOC'),
 ('Oncología e inmunosupresores', r'antineopl|quimioter|citostát|cáncer|tumor|metotrex|ciclofosf|cisplat|carboplat|5-?fluorour|doxorrub|antracicl|vincrist|vinblast|paclitax|taxan|imatinib|trastuz|rituxim|bevacizum|monoclonal|inmunosupres|ciclospor|tacrolim|azatiop|micofenol|sirolim'),
 ('Inflamación, dolor y gota', r'AINE|antiinflam|ibuprof|diclofen|naprox|indometac|ketorol|paracetam|COX|celecox|metamizol|gota|alopurinol|colchic|probenec|febuxost|artritis|reumat'),
]
def topic(text):
    for name, rx in TOP:
        if re.search(rx, text, re.I):
            return name
    return 'Generalidades y otros'

items = []
for i in range(1, len(parts) - 1, 2):
    num, body = parts[i], parts[i + 1]
    jm = re.split(r'\nJustificación:\s*', body, maxsplit=1)
    qa, just = jm[0], (jm[1].strip() if len(jm) > 1 else None)
    # opciones: buscar marcadores a) .. f)
    pos = [m for m in re.finditer(r'(✔\s*)?(?<![A-Za-z0-9])([a-f])\)\s', qa)]
    # tomar la primera secuencia a,b,c... consecutiva
    seq, exp = [], 'a'
    for m in pos:
        if m.group(2) == exp:
            seq.append(m)
            exp = chr(ord(exp) + 1)
    if len(seq) < 2:
        txt = re.sub(r'[ \t]+', ' ', qa).strip()
        if 'Respuesta:' in txt:
            stem, ans = txt.split('Respuesta:', 1)
        else:
            stem, ans = txt.split('\n', 1) if '\n' in txt else (txt, '')
        stem = re.sub(r'\s+', ' ', stem).strip(); ans = ans.strip()
        if ans:
            items.append({k: v for k, v in {'id': f'F2-{num}', 'm': 'farmaco2', 't': topic(stem + ' ' + ans), 'ex': ['F'], 'k': 'open', 'q': stem,
                          'a': ans, 'w': just, 'src': 'Banco consolidado de finales (13/12/2023, 06/12/2023 y rejunte)'}.items() if v})
        continue
    stem = re.sub(r'\s+', ' ', qa[:seq[0].start()]).strip()
    opts, corr = [], []
    for j, m in enumerate(seq):
        end = seq[j + 1].start() if j + 1 < len(seq) else len(qa)
        txt = qa[m.end():end]
        ok = bool(m.group(1)) or '(CORRECTA)' in txt
        txt = re.sub(r'\(CORRECTA\)|✔', '', txt)
        txt = re.sub(r'\s+', ' ', txt).strip()
        opts.append(txt)
        if ok:
            corr.append(j)
    if not corr:
        print('nocorr', num); continue
    if just:
        just = re.sub(r'\s+', ' ', just).strip()
    it = {'id': f'F2-{num}', 'm': 'farmaco2', 't': topic(stem + ' ' + ' '.join(opts) + ' ' + (just or '')), 'ex': ['F'],
          'q': stem, 'o': opts, 'w': just, 'src': 'Banco consolidado de finales (13/12/2023, 06/12/2023 y rejunte)'}
    if len(corr) == 1:
        it.update(k='mc', c=corr[0], a=f'{"abcdef"[corr[0]]}) {opts[corr[0]]}')
    else:
        it.update(k='ms', c=corr, a='Correctas: ' + ', '.join('abcdef'[c] for c in corr))
    items.append({k: v for k, v in it.items() if v not in (None, '', [])})

out = {'key': 'farmaco2', 'items': items, 'teoria': [], 'exams': [], 'lessons': {}}
json.dump(out, open(OUT, 'w'), ensure_ascii=False, separators=(',', ':'))
print(len(items), collections.Counter(q['k'] for q in items))
print(collections.Counter(q['t'] for q in items).most_common())
