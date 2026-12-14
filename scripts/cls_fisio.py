import re,json,sys
sys.path.insert(0,'.'); from teo_fisio import T
names={d['tit'].split(' · ')[0]:d['t'] for d in T}; names['3.3b']=names['3.3']; names['7.1b']=names['7.1']
R=[('9.6',r'cetoacidosis'),('4.1',r'barorrecep|regulación de la presión|seno carotídeo|cayado|mediano plazo|largo plazo|corto plazo|presión está baja'),('7.3',r'ácido clorhídrico|\\bhcl\\b|células g\\b|parietal'),('6.7',r'natriur|renina|angiotens|sraa'),('7.8',r'absorción de aminoácidos|absorción de proteínas'),('4.6',r'conducción.*card|card.*conducción|activación del corazón|haz de his'),('5.8',r'altura|altitud'),
('2.7',r'reflejo|miotát|miotat|arco reflejo'),
('2.5',r'sensibilidad|espinotalám|lemnisco|goll|burdach|columna dorsal|receptor sensorial|nocicep|dolor|tacto|táctil|propiocep|mecanorrecep|sensitiv|potencial receptor|se cruza|espinocerebel|espino cerebel'),
('5.7',r'quimiorrecept|centro respiratorio|bulbo.*respir|control de la respiración|hering|apnea|neumotáx|hiperventil'),
('8.5',r'insulin|glucag|diabet|islote|páncreas endocr'),
('8.3',r'tiroid|\bt3|\bt4|tsh|yodo|tirox|calciton'),
('8.6',r'pth|paratiroid|calcitriol|vitamina d|calcemia|fósforo|fosfato|calcio total'),
('8.4',r'suprarren|cortisol|aldoster|acth|glucocortic|mineralocort|catecolamin|feocrom|addison|cushing'),
('8.7',r'testost|testícul|espermat|leydig|sertoli|masculin'),
('8.8',r'estróg|progest|ovario|ovul|menstru|embaraz|lactanc|prolact|femen|útero|placent|hcg|cuerpo lúteo|\bfsh|\blh\b'),
('8.2',r'hipófisis|hipofis|oxitoc|\bhad\b|vasopres|antidiurét|hormona de crecimiento|somatotrof|\badh\b|osmolaridad del plasma'),
('8.1',r'hormona|endocrin|segundo mensajero'),
('3.5',r'hierro|ferritin|transferr|b12|cobalam|fólico|ferroso|férric|\bfe\b'),
('3.4',r'hemocateresis|bilirrubina|biliverdina|ictericia|catabolismo de la hemoglobina'),
('3.3',r'curva de disociación|p50|bohr|2,3|saturación|afinidad.*hemoglobina'),
('6.9',r'ácido-base|acido-base|acidosis|alcalosis|\bph\b|buffer|amortigu|henderson|anión gap'),
('5.6',r'co2|co₂|oxígeno|oxigeno|\bo2\b|o₂|carbaminohem|anhidrasa carbónica|haldane'),
('5.5',r'presión parcial|hematosis|difusión.*gas|gases|dalton|henry|fick|po2|pco2'),
('5.2',r'surfactante|tensión superficial|tensioactivo|laplace'),
('5.3',r'volumen corriente|capacidad vital|volumen residual|espirometr|capacidad (pulmonar|residual|inspirat)|vef|volúmenes pulmon'),
('5.4',r'espacio muerto|v/q|ventilación/perfusión|ventilación alveolar|shunt|perfusión'),
('6.5',r'glucosa.*(renal|orina|umbral|tm|túbul)|glucosuria|transporte máximo|umbral renal'),
('6.3',r'clearance|aclaramiento|depuración|inulina|creatinina|pah'),
('6.2',r'filtración glomerular|tfg|vfg|glomérul|flujo (sanguíneo|plasmático) renal|autorregulación|fracción de filtración|presión neta de filtr|mácula densa|yuxtaglomerul'),
('6.6',r'contracorriente|osmolaridad.*orina|concentr.*orina|dilu.*orina|vasa recta'),
('6.8',r'micción|vejiga|detrusor'),
('6.7',r'renina|angiotens|natriur|\bpna\b|sraa'),
('6.4',r'túbulo|henle|colector|nefrona|reabsor|secreción tubular'),
('7.3',r'gástric|estómago|parietal|bomba de protones|pepsin|hcl|factor intrínseco|gastrina|vaciamiento'),
('7.4',r'pancreát|tripsin|quimotrip|secretina|colecistoquin|\bcck'),
('7.6',r'hígado|hepát|bilis|biliar|lipoprote|quilomicr|\bldl|\bhdl|vldl|beta-oxid|β-oxid|vesícula'),
('7.7',r'hidratos de carbono|almidón|lactasa|disacar|sglt|glut5|monosacár'),
('7.8',r'digestión de proteínas|aminoácidos.*absor|peptidas|enteroquinasa|proteínas.*absor'),
('7.9',r'lípidos|grasa|micela|triglic|lipasa'),
('7.2',r'saliv'),
('7.5',r'motilina|\bgip\b|hormonas gastrointestinales'),
('7.10',r'colon|intestino grueso|absorción de agua|heces|defecación'),
('7.1',r'peristal|motilidad|entérico|auerbach|meissner|deglución|esófago'),
('3.10',r'tiempo de (sangría|protrombina|coagulación)|kptt|aptt|\binr\b|quick'),
('3.9',r'coagul|coágul|fibrin|trombina|factor (x|viii|ix|vii|tisular)|heparina|warfarina|cumarín|vitamina k|plasmin|antitrombina'),
('3.8',r'plaquet|hemostasia|von willebrand|tromboxano|tapón'),
('3.7',r'grupo sanguíneo|grupos sanguíneos|grupo (a|b|ab|0|o)\b|\brh\b|rh[+-]|aglutin|\babo\b|donante|receptor universal|eritroblastosis|puede (recibir|donar)'),
('3.6',r'leucocit|neutróf|linfoc|eosinóf|eosinof|basóf|monocit|macrófag|inflamac|inmun|glóbulos blancos|fagocit'),
('3.2',r'eritroc|glóbulo rojo|glóbulos rojos|hematocrito|eritropoy|hematopoy|eritropoyetina|anemia|reticuloc|vcm|hematíe'),
('3.3b',r'hemoglobina'),
('4.6',r'ecg|electrocardio|onda p|qrs|onda t|nodo (sinusal|sinoauricular|a-v|av|auriculoventricular)|purkinje|marcapaso|haz de his'),
('4.5',r'potencial de acción (cardíac|del músculo cardíac|ventric)|meseta|automatism|batmotrop|cronotrop|inotrop|dromotrop'),
('4.7',r'(simpátic|vag|parasimpát).*coraz|frecuencia cardíaca'),
('4.3',r'ciclo card|válvula|ruido|sístole|sistole|diástole|eyección|isovolum|loop|presión ventricular'),
('4.4',r'frank|volumen minuto|gasto cardíaco|volumen sistólico|precarga|poscarga|postcarga|retorno venoso'),
('4.9',r'capilar|starling|edema|oncótic|linfátic|microcircul|proteínas plasmáticas'),
('4.1',r'barorrecep|regulación de la presión|seno carotídeo|cayado'),
('4.8',r'flujo|resistencia|poiseuille|turbulent|reynolds|velocidad de la sangre|hemodinamia|viscosidad'),
('2.4',r'placa (motora|neuromuscular)|unión neuromuscular|sarcómer|actina|miosina|troponina|tropomiosina|músculo|muscul|tétanos'),
('2.1',r'simpátic|parasimpátic|autónom|muscarín|nicotín|adrenérgic|atropina|ganglionar'),
('2.2',r'sinapsis|sináptic|neurotransmisor|acetilcolin|gaba|glutamato|dopamina|serotonina|noradrenalina'),
('2.6',r'corticoespinal|piramidal|cerebelo|ganglios basales|motor|motoneur|extrapiramid'),
('2.8',r'corteza|lenguaje|broca|wernicke|límbico|tálamo|hipotálamo|memoria|sueño|\beeg'),
('2.3',r'potencial de acción|potencial de reposo|neurona|axón|mielina|nernst|canales de (na|k)|despolariz|repolariz|hiperpolariz|saltatoria|glía|neuroglía|p\.a\.'),
('1.1',r'transporte|difusión|bomba na|na\+/k\+|ósmosis|membrana|cotransport|endocitosis|canal'),
('1.2',r'medio interno|líquido (intracel|extracel|intersticial)|compartiment|osmolar|homeosta|agua corporal|líquido corporal'),
('4.2',r'presión arterial|tensión arterial|presión media|presión de pulso|pulso arterial|pared de las arterias|contra las arterias|arteria|vasos|vena|circulac'),
('3.1',r'sangre|plasma|volemia|albúmina|suero'),
('5.1',r'respirat|ventilac|inspirac|espirac|diafragma|pleural|transpulmonar|complianc|distensibilidad pulmonar|pulmón|pulmon|alvéol|bronq|vías aéreas'),
('6.1',r'riñ|renal|orina|diuresis|nefr'),
('7.1b',r'digestiv|intestin|tubo digest|duoden'),
]
def cls(q):
    s=q.lower()
    for n,p in R:
        if re.search(p,s): return names[n]
    return None
if __name__=='__main__':
    fn='site/data/fisiologia.json';D=json.load(open(fn))
    from collections import Counter;C=Counter();miss=[]
    for i in D['items']:
        i.setdefault('t0',i['t'])
        i['t']=i['t0']
        t=cls(i['q']) or cls(i['q']+' '+(i.get('a') or '')+' '+' '.join(i.get('o') or []))
        if t: i['t']=t
        else: i['t']=i['t0']; miss.append(i['t0'])
        C[i['t']]+=1
    print(len(C),C.most_common(80)); print('miss',Counter(miss))
    json.dump(D,open(fn,'w'),ensure_ascii=False)
