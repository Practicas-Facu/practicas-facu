# Fisiopatología: 2.º parcial 2026 TN tema 1 («Segundo_parcial_Fisiopatologia_2026.docx»),
# caso clínico del final (cetoacidosis) y cuadro de trastornos mieloides y linfoides.
import json
P = 'site/data/fisiopato.json'
d = json.load(open(P))
S = 'Segundo parcial de Fisiopatología 2026, TN, tema 1'
OJ = 'El examen no trae la resolución; la respondió Claude.'
DIG, HDA, REN, ACV, PK, COMA, EM, HIG, END = ('Intestino, malabsorción, diarrea y hemorragia digestiva', 'Esófago, estómago y duodeno', 'Patología renal',
  'Accidente cerebrovascular (ACV)', 'Enfermedad de Parkinson y enfermedad de Alzheimer', 'Coma y trastornos de la conciencia',
  'Esclerosis múltiple y miastenia gravis', 'Hígado y vías biliares', 'Endocrinología (páncreas endocrino, tiroides, paratiroides, hipófisis y suprarrenal)')
N = []
def it(k, t, q, **kw):
    x = {'id': f'FP26-{len(N)+1:02d}', 'm': 'fisiopato', 'k': k, 't': t, 'q': q, 'src': kw.pop('src', S), 'ojo': kw.pop('ojo', OJ)}
    x.update(kw); x['t0'] = t; N.append(x)

it('ms', DIG, 'Marcá los enunciados correctos sobre la diarrea osmótica (hay más de uno) y justificá las incorrectas.',
   o=['Se produce por destrucción de la mucosa por inflamación, isquemia o agentes infecciosos invasivos', 'No persiste: mejora con el ayuno', 'Puede ser desencadenada por insuficiencia pancreática', 'Se asocia a la colitis ulcerosa', 'Puede estar desencadenada por trastornos de la motilidad intestinal'],
   c=[1, 2], a='Mejora con el ayuno; puede deberse a insuficiencia pancreática',
   w='La osmótica se debe a solutos no absorbidos que retienen agua en la luz (déficit de lactasa, laxantes, maldigestión por insuficiencia pancreática): al dejar de comer, cede. La destrucción de la mucosa y la colitis ulcerosa corresponden a la diarrea inflamatoria (exudativa); los trastornos de la motilidad dan la diarrea motora.')
it('open', HDA, 'Uní cada concepto con su característica: 1. Úlcera péptica; 2. HDA variceal; 3. Enfermedad diverticular; 4. Angiodisplasia; 5. Endoscopia superior. A. Principal causa de HDA no variceal (30-50 %), ligada a H. pylori y AINE. B. Sangrado alto por hipertensión portal (10-15 %). C. Lesiones vasculares degenerativas de ciego y colon ascendente en mayores de 65 años, sin dolor. D. Estudio de primera elección en la HDA, con precisión del 75-95 % en las primeras 12-24 h. E. Causa más frecuente de HDB masiva e indolora en adultos mayores, que cede sola en el 80 %.',
   a='1-A; 2-B; 3-E; 4-C; 5-D')
it('ms', HDA, 'Sobre Helicobacter pylori, marcá solo los enunciados correctos y justificá los incorrectos.',
   o=['Produce alteraciones hormonales (gastrina y somatostatina)', 'Es una bacteria anaerobia, gramnegativa y espiralada', 'El factor de virulencia CagA se asocia a mayor riesgo de inflamación grave y cáncer gástrico', 'Sobrevive en el estómago gracias a la catalasa, que convierte la urea en amoníaco', 'Posee flagelos', 'El método más ventajoso y barato para detectarla es el cultivo'],
   c=[0, 2, 4], a='Alteraciones de gastrina y somatostatina; CagA; flagelos',
   w='Es microaerófila (no anaerobia estricta). La enzima que transforma la urea en amoníaco es la ureasa, no la catalasa. El cultivo es caro y lento; lo práctico es el test del aire espirado con urea marcada o el antígeno en materia fecal.')
it('ms', DIG, 'Marcá solo los enunciados INCORRECTOS y justificá.',
   o=['El esprue tropical se asocia a sobrecrecimiento de bacterias productoras de enterotoxinas', 'Los anticuerpos antiendomisio y antigliadina se usan para detectar la enfermedad de Whipple', 'La colitis ulcerosa se limita a colon y recto y es transmural', 'Las enfermedades inflamatorias intestinales son trastornos idiopáticos', 'La enfermedad de Crohn tiene lesiones salteadas y no continuas', 'La colitis ulcerosa tiene granulomas no caseificantes, potencial maligno y el tabaco la protege'],
   c=[1, 2, 5], a='Incorrectas: antiendomisio para Whipple; colitis ulcerosa transmural; granulomas en la colitis ulcerosa',
   w='Antiendomisio y antigliadina son de la celiaquía; Whipple se diagnostica por biopsia con macrófagos PAS positivos. La colitis ulcerosa afecta mucosa y submucosa en forma continua desde el recto; lo transmural y los granulomas son de Crohn. Que el tabaco proteja y que tenga potencial maligno sí es cierto para la colitis ulcerosa.')
it('ms', DIG, 'Sobre la celiaquía, marcá solo los enunciados correctos. Mencioná los cambios histológicos de la etapa avanzada.',
   o=['La presencia de HLA-DQ2 o HLA-DQ8 tiene valor predictivo', 'El único tratamiento eficaz es la dieta libre de gluten', 'La glicina, un péptido del gluten, desencadena la respuesta autoinmune', 'Los antiendomisio son autoanticuerpos contra el tejido conectivo que rodea las fibras musculares lisas', 'Se detecta con mayor frecuencia en mujeres'],
   c=[0, 1, 3, 4], a='HLA-DQ2/DQ8, dieta sin gluten, antiendomisio y más frecuente en mujeres. Histología avanzada: atrofia vellositaria total, hiperplasia de criptas y linfocitos intraepiteliales aumentados (Marsh 3)',
   w='El péptido responsable es la gliadina (fracción del gluten rica en glutamina y prolina), no la glicina, que es un aminoácido. Casi todos los celíacos tienen DQ2 o DQ8: si no los tiene, la enfermedad es muy improbable (alto valor predictivo negativo).',
   ojo=OJ + ' Lo del endomisio y lo del valor predictivo dependen de cómo lo enseñe la cátedra.')
it('ms', REN, 'La insuficiencia renal aguda PRERRENAL puede producirse por (hay más de una). ¿El sodio urinario está aumentado o disminuido?',
   o=['Deshidratación grave', 'Vasodilatación periférica por shock séptico', 'Infarto agudo de miocardio', 'Glomerulonefritis postestreptocócica', 'Hiperplasia prostática', 'Necrosis tubular aguda'],
   c=[0, 1, 2], a='Deshidratación, shock séptico e IAM. El sodio urinario está DISMINUIDO',
   w='En la prerrenal el riñón está sano pero recibe poca sangre: activa renina-angiotensina-aldosterona y ADH y retiene sodio y agua (FENa < 1 %). La glomerulonefritis y la NTA son causas renales; la hiperplasia prostática es posrenal.')
it('ms', REN, 'Sobre el síndrome nefrótico, marcá las correctas. ¿Cuál es la tríada del síndrome nefrítico?',
   o=['Proteinuria mayor a 3,5 g/24 h/1,73 m²', 'Edema duro en cara y párpados', 'Su característica principal es la hematuria', 'Dolor de tipo cólico renal', 'Hipoalbuminemia'],
   c=[0, 4], a='Proteinuria > 3,5 g/día e hipoalbuminemia. Tríada nefrítica: hematuria, edema e hipertensión arterial (con oliguria)',
   w='El edema del nefrótico es blando, con godet, por baja presión oncótica. La hematuria es del nefrítico y el cólico es de la litiasis.')
it('mc', REN, 'Sobre la insuficiencia renal crónica, marcá el único enunciado INCORRECTO. ¿Cuál es la causa principal de IRC terminal?',
   o=['Implica pérdida progresiva e irreversible de nefronas', 'Es potencialmente reversible en unas 3 semanas', 'Presenta daño renal sostenido por más de 3 meses', 'Puede dar anemia normocítica normocrómica por falta de EPO', 'Su estadio terminal es el síndrome urémico'],
   c=1, a='La incorrecta es «reversible en 3 semanas». La causa principal de IRC terminal es la nefropatía diabética (luego la hipertensiva)',
   w='Lo que se recupera en semanas es la insuficiencia aguda. La crónica es irreversible por definición.')
it('mc', ACV, 'Un ACV isquémico por oclusión de la arteria cerebral anterior (cara medial de los lóbulos frontal y parietal) produce característicamente:',
   o=['Déficit motor y sensitivo a predominio crural (miembro inferior)', 'Afasia de Broca', 'Alucinaciones visuales', 'Déficit motor y sensitivo a predominio faciobraquial', 'Alteración aguda del nivel de conciencia'],
   c=0, a='Déficit a predominio crural',
   w='La cara medial de la corteza motora y sensitiva representa la pierna (homúnculo). La afasia y el déficit faciobraquial son de la cerebral media. Centro necrótico: tejido muerto, irreversible. Penumbra: neuronas que no funcionan pero siguen vivas y se pueden rescatar si se restablece el flujo a tiempo.')
it('mc', ACV, 'La hemorragia epidural se debe a una lesión de:',
   o=['La arteria meníngea media', 'La arteria cerebral anterior', 'La rotura de un aneurisma', 'Las venas corticales puente', 'La arteria vertebrobasilar'],
   c=0, a='La arteria meníngea media',
   w='Típicamente un traumatismo con fractura del hueso temporal. En la TC se ve una colección hiperdensa biconvexa (en forma de lente) que no cruza las suturas; puede haber intervalo lúcido. Las venas puente dan el hematoma subdural y el aneurisma, la hemorragia subaracnoidea.')
it('ms', PK, 'Sobre la enfermedad de Parkinson, seleccioná los enunciados correctos. ¿Cuál es su etiología más probable y su mecanismo?',
   o=['Presenta temblor de intención', 'Presenta hipercinesia', 'Presenta cuerpos de Lewy', 'Presenta temblor de reposo', 'Presenta cuerpos de Heinz', 'Presenta rigidez muscular'],
   c=[2, 3, 5], a='Cuerpos de Lewy, temblor de reposo y rigidez. Es idiopática en la mayoría (factores genéticos y ambientales): degeneración de las neuronas dopaminérgicas de la sustancia negra compacta, falta dopamina en el estriado y predomina la vía indirecta (inhibición del movimiento)',
   w='El temblor de intención es cerebeloso. Hay hipocinesia o bradicinesia, no hipercinesia. Los cuerpos de Heinz son de los glóbulos rojos (hemoglobina desnaturalizada).')
it('ms', PK, 'Marcá los enunciados que corresponden a la enfermedad de Alzheimer. Describí su histopatología.',
   o=['En fases iniciales hay ataxia, afasia y agnosia', 'Se caracteriza por enlentecimiento de los potenciales de acción neuronales', 'En fases avanzadas se ven ventrículos dilatados', 'En fases tempranas hay fallas de la memoria reciente', 'La atrofia se limita a los lóbulos frontal y temporal', 'Es la demencia más prevalente del mundo'],
   c=[2, 3, 5], a='Ventrículos dilatados, memoria reciente al inicio y demencia más prevalente. Histopatología: placas seniles (amiloide β extracelular), ovillos neurofibrilares (proteína tau hiperfosforilada), pérdida neuronal y angiopatía amiloide',
   w='La afasia, la apraxia y la agnosia aparecen en fases intermedias o avanzadas. La atrofia es difusa, con predominio temporal (hipocampo) y parietal; los ventrículos se agrandan por pérdida de tejido (hidrocefalia ex vacuo).')
it('mc', COMA, 'Un paciente en coma presenta rigidez de descerebración ante el dolor. ¿Dónde está la lesión? ¿Qué etiología sugiere un LCR claro u opalescente, con linfocitos, glucosa normal y pocas proteínas?',
   o=['Lesión bulbar inferior', 'Encefalopatía metabólica difusa', 'Lesión del diencéfalo', 'Lesión cortical difusa', 'Lesión del mesencéfalo inferior o la protuberancia superior'],
   c=4, a='Mesencéfalo inferior o protuberancia superior. El LCR descrito es de meningitis viral',
   w='Descerebración (extensión de los cuatro miembros): lesión por debajo del núcleo rojo, en el tronco alto. Decorticación (flexión de brazos): lesión por encima, hemisférica o diencefálica. En la meningitis bacteriana el LCR es turbio, con neutrófilos, glucosa baja y proteínas altas.')
it('ms', EM, 'Las lesiones desmielinizantes de la esclerosis múltiple pueden encontrarse en (hay más de una):',
   o=['Sustancia blanca periventricular', 'Tractos del tronco encefálico', 'Nervios ópticos', 'Corteza motora primaria', 'Nervios sensitivos periféricos', 'Cordones laterales de la médula espinal'],
   c=[0, 1, 2, 5], a='Periventricular, tronco, nervios ópticos y médula espinal',
   w='Es una enfermedad del SNC (mielina de oligodendrocitos): los nervios periféricos, con mielina de Schwann, no se afectan. Fisiopatología: linfocitos T autorreactivos atraviesan la barrera hematoencefálica, atacan la mielina y se forman placas; la conducción saltatoria se enlentece o bloquea, de ahí los brotes y remisiones.',
   ojo=OJ + ' La corteza puede tener lesiones en la EM, pero no es la localización clásica que pide el examen.')
it('mc', HIG, 'Ante una cirrosis biliar secundaria, marcá la opción correcta. ¿Cuál es su causa más frecuente?',
   o=['Disminución del colesterol en sangre', 'Palidez y astenia', 'Elevación de la bilirrubina no conjugada', 'Coluria (orina oscura) e hipocolia (heces claras)', 'Disminución de sales biliares en sangre', 'Coluria (orina clara) e hipocolia (heces oscuras)'],
   c=3, a='Coluria e hipocolia. Causa más frecuente: la litiasis de la vía biliar (coledocolitiasis)',
   w='Es una colestasis obstructiva: sube la bilirrubina conjugada (pasa a la orina), no llega bilis al intestino (heces claras) y suben el colesterol y las sales biliares en sangre (prurito).')
it('ms', HIG, '¿Qué hepatitis virales pueden evolucionar a la cronicidad? Explicá los cambios histológicos de la cirrosis.',
   o=['Hepatitis A', 'Hepatitis B', 'Hepatitis C', 'Hepatitis D', 'Hepatitis E'],
   c=[1, 2, 3], a='B, C y D. Cirrosis: fibrosis difusa en puentes que rodea nódulos de regeneración y altera la arquitectura del lobulillo y sus vasos',
   w='La A y la E son de transmisión fecal-oral y casi siempre agudas (la E puede cronificar solo en inmunosuprimidos).')
it('open', HIG, 'Ubicá cada causa como ictericia prehepática, hepática o posthepática: A) esplenomegalia; B) paracetamol; C) enfermedad de Gilbert; D) abscesos hepáticos; E) transfusiones; F) litiasis biliar; G) eritroblastosis fetal; H) neoplasia de la ampolla de Vater.',
   a='Prehepática: A, E y G (aumenta la hemólisis). Hepática: B, C y D. Posthepática: F y H (obstrucción de la vía biliar)',
   ojo=OJ + ' La esplenomegalia (por hiperesplenismo) y las transfusiones (por reacción hemolítica) se ubican como prehepáticas; si la cátedra pensó en hepatitis postransfusional, E sería hepática.')
it('ms', HIG, 'La hipertensión portal PREHEPÁTICA puede deberse a (hay más de una). Mencioná 4 complicaciones.',
   o=['Síndrome de Budd-Chiari', 'Fibrosis hepática congénita', 'Litiasis biliar', 'Trombosis de la vena porta', 'Trombosis de la vena esplénica'],
   c=[3, 4], a='Trombosis de la porta y de la esplénica. Complicaciones: várices esofágicas (HDA), ascitis, esplenomegalia con hiperesplenismo, circulación colateral y encefalopatía hepática',
   w='Budd-Chiari es posthepática y la fibrosis hepática congénita es intrahepática presinusoidal.')
it('open', END, 'Respondé 1, 2 o AMBOS según corresponda a la diabetes tipo 1 o tipo 2: A) desencadenada por insulinorresistencia; B) hiperglucemia crónica; C) aparición brusca; D) tendencia a la cetoacidosis; E) ausencia absoluta de insulina; F) más frecuente con obesidad visceral.',
   a='A: 2. B: ambos. C: 1. D: 1. E: 1. F: 2')
it('ms', END, 'Marcá los enunciados INCORRECTOS. Mencioná 4 manifestaciones del síndrome de Cushing.',
   o=['En el hiperaldosteronismo primario (Conn) la aldosterona se secreta en exceso de forma autónoma', 'En el aldosteronismo secundario la renina está elevada', 'Los síndromes adrenogenitales se producen solo por déficit de 21-hidroxilasa', 'El gigantismo y la acromegalia se deben a exceso de cortisol', 'El Cushing endógeno se debe en la mayoría de los casos a un tumor suprarrenal'],
   c=[2, 3, 4], a='Incorrectas: «solo 21-hidroxilasa», «exceso de cortisol» en acromegalia y «tumor suprarrenal» como causa más frecuente. Cushing: obesidad central, cara de luna llena, giba, estrías violáceas, HTA, hiperglucemia, osteoporosis y debilidad muscular proximal',
   w='Los síndromes adrenogenitales también pueden deberse a 11β-hidroxilasa o 3β-deshidrogenasa, o a tumores. Gigantismo y acromegalia son por exceso de GH. El Cushing endógeno más frecuente es el hipofisario (enfermedad de Cushing, ~70 %).')

it('open', END, 'Caso clínico: niño de 6 años con náuseas, vómitos, dolor abdominal, letargo, piel caliente y seca, taquicardia y aliento dulzón. Hace semanas tiene mucha sed, poco apetito y orina mucho. Glucemia 420 mg/dL y cetonuria intensamente positiva. Diagnóstico, fisiopatología y tratamiento de urgencia.',
   a='Diabetes tipo 1 de comienzo con cetoacidosis diabética. Falta absoluta de insulina por destrucción autoinmune de las células β: el hígado produce glucosa (gluconeogénesis y glucogenólisis) y los tejidos no la captan (GLUT-4). Por encima de ~180 mg/dL hay glucosuria y diuresis osmótica: poliuria, polidipsia y deshidratación (piel seca, taquicardia). Sin insulina y con glucagón alto aumentan la lipólisis y la cetogénesis: acetoacetato y β-hidroxibutirato consumen bicarbonato (acidosis con anión gap alto, respiración de Kussmaul) y la acetona da el aliento afrutado. Para confirmar: pH y bicarbonato. Tratamiento: hidratación con solución fisiológica, insulina regular IV continua y reposición controlada de potasio (la insulina lo mete en las células)',
   src='Caso clínico presentado en el final de Fisiopatología (trabajo de alumnos)', ojo='Resumido por Claude a partir del trabajo de alumnos que está en el Drive.')
it('open', 'Leucemias, linfomas, mieloma, policitemia y hemocromatosis', 'Compará leucemias, linfomas y discrasias de células plasmáticas: célula de origen, dónde asientan, subtipos y marcadores característicos.',
   a='Leucemias: nacen de progenitores hematopoyéticos de la médula (mieloides o linfoides), invaden médula y sangre; agudas (LLA, LMA) y crónicas (LLC, LMC). Marcadores: bastones de Auer en la LMA (M2, M3) y cromosoma Filadelfia en la LMC. Linfomas: de linfocitos B, T o NK maduros, asientan en ganglios y tejido linfoide (bazo, MALT); Hodgkin (células de Reed-Sternberg) y no Hodgkin. Discrasias plasmocitarias: proliferación monoclonal de plasmocitos que fabrican inmunoglobulina o fragmentos: mieloma múltiple, plasmocitoma, macroglobulinemia, amiloidosis primaria y gammapatía monoclonal de significado incierto; dan componente M y proteína de Bence Jones',
   src='Cuadro «FINAL Trastornos mieloides y linfoides» (Drive)', ojo='Resumido por Claude a partir del cuadro que está en el Drive.')

ids = {x['id'] for x in d['items']}
d['items'].extend([x for x in N if x['id'] not in ids])
json.dump(d, open(P, 'w'), ensure_ascii=False)
b = json.load(open('site/bank.json'))
for m in b['materias']:
    if m['key'] == 'fisiopato': m['n'] = len(d['items'])
json.dump(b, open('site/bank.json', 'w'), ensure_ascii=False)
p = json.load(open('site/pref.json')); p['FP26'] = 'fisiopato'; json.dump(p, open('site/pref.json', 'w'), ensure_ascii=False)
print(len(d['items']))
