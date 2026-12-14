# Histología (plan 12, 2.º año) — materia nueva.
# Fuente: «FINAL HISTOLOGIA RESUMEN.docx» (carpeta 12.Histologia del Drive, subido el 10/12/2026):
# 103 preguntas de final con respuesta. Se cargan como preguntas abiertas; la teoría la escribí yo
# a partir de ese mismo material.
import json, re, sys
K = 'histo'
SRC = 'Resumen de preguntas de final de Histología (aporte de alumnos, carpeta 12.Histologia del Drive)'
qs = json.load(open('/home/claude/hi/histo_q.json'))

SECT = {
 'GENERALIDADES': 'Generalidades y técnica histológica',
 'TEJIDO EPITELIAL': 'Tejido epitelial y glándulas',
 'TEJIDO CONECTIVO': 'Tejido conectivo y matriz extracelular',
 'TEJIDO CONECTIVO ADIPOSO': 'Tejido conectivo y matriz extracelular',
 'TEJIDO CONECTIVO MUCOSO': 'Tejido conectivo y matriz extracelular',
 'TEJIDO CONECTIVO RETICULAR': 'Tejido conectivo y matriz extracelular',
 'TEJIDO SANGUINEO': 'Tejido sanguíneo y hematopoyético',
 'TEJIDO HEMATOPOYETICO': 'Tejido sanguíneo y hematopoyético',
 'TEJIDO CARTILAGINOSO': 'Tejido cartilaginoso',
 'TEJIDO OSEO': 'Tejido óseo',
 'Tejido Muscular': 'Tejido muscular',
 'SISTEMA CARDIOVASCULAR': 'Sistema cardiovascular',
 'Tejido Nervioso': 'Tejido nervioso',
 'Sistema Linfático': 'Sistema linfático',
}
# preguntas cuya respuesta venía pegada en la misma línea, o vacía
FIX = {
 16: ('¿Cuál es el origen embrionario del tejido conectivo?', 'El mesodermo.'),
 19: ('¿Qué célula es la encargada de sintetizar todos los componentes del tejido conectivo?', 'El fibroblasto.'),
 22: ('¿Cuáles son las fibras más abundantes y de mayor resistencia a la tracción del tejido conectivo?',
      'Las fibras colágenas (colágeno tipo I).'),
 23: ('¿Qué células sintetizan las fibras reticulares?', 'Las células reticulares (fibroblastos especializados). Las fibras reticulares son de colágeno tipo III.'),
 76: ('¿Qué diferencias principales se observan entre arterias y venas al microscopio?',
      'La arteria tiene pared más gruesa, túnica media muy desarrollada (músculo liso y fibras elásticas) y luz redonda y chica, que se mantiene abierta en el corte. '
      'La vena tiene pared delgada, túnica media pobre y adventicia que es su capa más gruesa, luz amplia e irregular (suele verse colapsada) y puede tener válvulas. '
      'La membrana elástica interna es prominente en las arterias musculares y poco marcada o ausente en las venas.'),
 87: ('Describa la composición de la sustancia blanca y de la sustancia gris en el cerebro y en la médula espinal.',
      'Sustancia blanca: axones (la mayoría mielínicos), neuroglia central y vasos sanguíneos; no hay sinapsis. '
      'Sustancia gris: cuerpos neuronales (somas), axones, dendritas, neuroglia central y vasos sanguíneos; ahí sí hay sinapsis. '
      'La diferencia de color la da la mielina de los axones.'),
}
items = []
for x in qs:
    n = x['n']
    q, a = x['q'].strip(), x['a'].strip()
    if n in FIX: q, a = FIX[n]
    a = re.sub(r'\n?-{5,}\n?', '\n', a).strip()
    a = re.sub(r'[ \t]{2,}', ' ', a)
    if not a:
        print('SIN RESPUESTA', n, q); sys.exit(1)
    items.append({'id': f'hi-{n:03d}', 'm': K, 'k': 'open', 't': SECT[x['sec']], 'q': q, 'a': a,
                  'src': SRC, 'ex': ['F'], 't0': SECT[x['sec']]})

T = {t['t'] if isinstance(t, dict) else t: None for t in []}
teoria = [
 {'t': 'Generalidades y técnica histológica', 'tit': 'Cómo se prepara y se colorea un preparado', 'tb': [], 'p': [
  'Un tejido es un conjunto de células que interactúan para cumplir una función común. Los cuatro tejidos básicos son el epitelial, el conectivo, el muscular y el nervioso.',
  'Técnica histológica convencional, en orden: toma de muestra, fijación, lavado y deshidratación, aclaración con xilol, inclusión en parafina, tallado y corte (micrótomo), montaje preliminar, desparafinización y rehidratación, coloración, deshidratación y montaje final.',
  'Por qué cada paso: la fijación frena la autólisis y conserva la estructura; la deshidratación saca el agua con alcoholes crecientes; el xilol se usa porque es un solvente orgánico miscible tanto con el alcohol como con la parafina, que es el medio de inclusión; y hay que rehidratar antes de colorear porque los colorantes habituales son acuosos.',
  'Hematoxilina-eosina: la hematoxilina es un colorante básico (catiónico) con afinidad por estructuras ácidas o aniónicas (núcleo, ribosomas, RER), que se tiñen de azul violáceo y se llaman basófilas. La eosina es ácida (aniónica) y tiñe de rosa las estructuras básicas o catiónicas (citoplasma, fibras colágenas), que se llaman acidófilas o eosinófilas.',
  'Metacromasia: algunos colorantes básicos cambian de color al polimerizarse sobre componentes muy aniónicos del tejido, como los glucosaminoglucanos sulfatados (el azul de toluidina vira al rojo violáceo sobre los gránulos del mastocito o sobre la matriz del cartílago).']},
 {'t': 'Tejido epitelial y glándulas', 'tit': 'Superficies, uniones, membrana basal y secreción', 'tb': [], 'p': [
  'El epitelio es avascular (se nutre por difusión desde el conectivo subyacente), tiene células muy unidas entre sí con poca matriz, reviste superficies y cavidades y forma glándulas. Se apoya siempre sobre una membrana basal.',
  'Región apical: microvellosidades (aumentan la superficie de absorción), estereocilios (microvellosidades largas, en epidídimo y en el oído interno como mecanorreceptores) y cilios (móviles, desplazan el moco y el contenido de la superficie).',
  'Región lateral: unión estrecha u oclusiva (sella el espacio intercelular y define la polaridad), unión adherente y desmosoma (adhesión mecánica, anclados al citoesqueleto) y unión comunicante o nexo (deja pasar iones y moléculas chicas entre células vecinas). En la región basal, los hemidesmosomas anclan la célula a la lámina basal.',
  'Membrana basal: está entre el epitelio y el conectivo y funciona como plataforma de anclaje, soporte y filtro. Tiene lámina basal, secretada por el epitelio (lámina lúcida y lámina densa), y lámina reticular, aportada por el tejido conectivo, con fibras de anclaje de colágeno tipo VII.',
  'Clasificación: por el número de capas, simple (todas las células tocan la lámina basal y llegan a la superficie), estratificado (varias capas, solo la basal toca la lámina) y seudoestratificado (todas tocan la lámina basal pero no todas llegan a la superficie, así que parece estratificado y los núcleos quedan a distintas alturas). Por la forma: plano, cúbico y cilíndrico. El epitelio de transición o urotelio, de vejiga y uréteres, cambia de aspecto según el grado de distensión y actúa como barrera.',
  'Glándulas: las endocrinas vuelcan la secreción a la sangre y no tienen conducto (se disponen en cordones, folículos o islotes); las exocrinas vuelcan al exterior o a una luz a través de conductos. Mecanismos de secreción: merocrina (exocitosis, sin pérdida de citoplasma, como el páncreas), apocrina (se pierde parte del citoplasma apical, como la glándula mamaria con los lípidos), holocrina (la célula entera muere y se vuelca, como la sebácea) y paracrina (actúa sobre células vecinas sin pasar por la sangre).']},
 {'t': 'Tejido conectivo y matriz extracelular', 'tit': 'Células, fibras y sustancia fundamental', 'tb': [], 'p': [
  'Deriva del mesodermo. Se clasifica en embrionario (mesenquimático y mucoso), propiamente dicho (laxo y denso) y especializado (adiposo, cartilaginoso, óseo, sanguíneo y hematopoyético).',
  'El laxo tiene muchas células y sustancia amorfa abundante con pocas fibras; está debajo de los epitelios y permite la difusión y el tránsito de células de defensa. El denso tiene pocas células y muchas fibras: el modelado, con fibras paralelas, resiste la tracción en una dirección (tendones y ligamentos), y el no modelado, con fibras al azar, resiste en varias direcciones (dermis reticular, fascias, cápsulas).',
  'La célula que sintetiza los componentes de la matriz es el fibroblasto. Además hay células fijas (adipocitos, macrófagos, mastocitos, células mesenquimáticas) y migrantes desde la sangre (linfocitos, plasmocitos, neutrófilos, eosinófilos).',
  'La matriz extracelular modifica la morfología y la función de las células y regula su supervivencia y migración. Tiene una matriz amorfa o sustancia fundamental (glucosaminoglucanos, proteoglicanos y glucoproteínas de adhesión como fibronectina y laminina) y una matriz fibrilar: fibras colágenas (las más abundantes, gran resistencia a la tracción), reticulares (colágeno tipo III, forman mallas de sostén) y elásticas (elastina y fibrilina, dan retracción).',
  'Variantes especializadas: el tejido adiposo unilocular o blanco tiene una sola gota de lípido que desplaza al núcleo a la periferia y es reserva energética y aislante; el multilocular o pardo tiene muchas gotas, núcleo central y muchas mitocondrias, y genera calor. El tejido mucoso tiene matriz rica en mucinas con consistencia de gel y es el de la gelatina de Wharton del cordón umbilical. El tejido reticular forma la malla tridimensional de los órganos hematopoyéticos y linfoides.']},
 {'t': 'Tejido sanguíneo y hematopoyético', 'tit': 'Sangre, médula ósea y líneas celulares', 'tb': [], 'p': [
  'Al centrifugar sangre se separan el plasma (unos 55 %, con 91-92 % de agua y 7-8 % de proteínas: albúmina, que mantiene la presión osmótica; globulinas; fibrinógeno) y los elementos figurados (eritrocitos alrededor del 45 %, leucocitos y plaquetas menos del 1 %). El suero es el plasma sin los factores de coagulación, sobre todo sin fibrinógeno.',
  'Funciones: transporte de oxígeno, nutrientes y desechos, vía de comunicación hormonal, homeostasis (térmica, de pH e hidroelectrolítica) y defensa.',
  'Todas las células derivan del hemocitoblasto, la célula madre hematopoyética multipotente. La línea mieloide da eritrocitos, plaquetas, granulocitos (neutrófilos, eosinófilos, basófilos) y monocitos; la línea linfoide da linfocitos B, T y células NK. Las plaquetas se desprenden del citoplasma del megacariocito (trombopoyesis, regulada por la trombopoyetina de hígado y riñón).',
  'La hematopoyesis del adulto ocurre en la médula ósea. La médula roja es la activa: en el recién nacido está en todos los huesos y en el adulto queda en huesos planos (esternón, costillas, ilíaco, vértebras); la médula amarilla, de huesos largos y cortos del adulto, es grasa e inactiva. La médula tiene un compartimiento vascular (sinusoides y senos venosos) y uno hematopoyético (cordones con nidos especializados: el nido rojo, alrededor de un macrófago, forma eritrocitos a partir del proeritroblasto, y el nido blanco granulocitos a partir del promielocito).',
  'Órganos linfoides primarios: médula ósea, donde se originan todos los linfocitos y maduran los B, y timo, donde maduran los T con selección positiva y negativa.']},
 {'t': 'Tejido cartilaginoso', 'tit': 'Los tres cartílagos, nutrición y crecimiento', 'tb': [], 'p': [
  'Cartílago hialino: matriz rica en colágeno tipo II, condroblastos y condrocitos en lagunas, pericondrio presente salvo en la superficie articular. Está en tráquea, bronquios, extremos costales y superficies articulares, y es el molde de la osificación endocondral. Cartílago elástico: igual pero con abundantes fibras elásticas, con pericondrio; en pabellón auricular, epiglotis y trompa de Eustaquio. Fibrocartílago: haces densos de colágeno tipo I, sin pericondrio, con condrocitos en hileras y fibroblastos; en discos intervertebrales, sínfisis púbica y meniscos.',
  'En la matriz se distingue un área territorial, inmediata a la laguna, rica en proteoglicanos y muy basófila, y un área interterritorial, con más fibras de colágeno tipo II.',
  'El cartílago es avascular: los condrocitos se nutren por difusión desde los capilares del pericondrio a través de la matriz, lo que explica que cicatrice mal y despacio.',
  'El pericondrio es tejido conectivo denso con una capa externa fibrosa (nutrición y protección) y una interna celular o condrogénica. De ahí salen los dos tipos de crecimiento: intersticial, por división mitótica de los condrocitos dentro de la matriz (típico del cartílago joven), y aposicional, por diferenciación de las células condrogénicas del pericondrio, que agregan matriz desde afuera.']},
 {'t': 'Tejido óseo', 'tit': 'Células, matriz, osteona y remodelación', 'tb': [], 'p': [
  'Funciones: sostén, protección de órganos vitales, palanca para el músculo, reservorio de calcio y fósforo (regulación de la calcemia) y alojamiento de la médula ósea.',
  'Cuatro células: osteoprogenitoras (derivan del mesénquima y dan osteoblastos), osteoblastos (sintetizan el osteoide, la parte orgánica, e intervienen en su calcificación), osteocitos (osteoblastos maduros atrapados en lagunas, se comunican por los canalículos y mantienen la matriz) y osteoclastos (multinucleados, de origen monocítico, resorben hueso en la laguna de Howship).',
  'La matriz tiene un componente orgánico (sustancia fundamental y fibras de colágeno tipo I, que dan flexibilidad) y uno inorgánico (fosfato de calcio en cristales de hidroxiapatita, que dan dureza).',
  'Hueso compacto: capa externa, organizada en osteonas o sistemas de Havers, que son laminillas concéntricas alrededor de un conducto central con vasos y nervios. Los conductos de Havers son longitudinales y los de Volkmann transversales, y comunican las osteonas entre sí, con el periostio y con la cavidad medular. Hueso esponjoso: en epífisis y huesos planos, red de trabéculas sin osteonas, con médula ósea en los espacios.',
  'Periostio: conectivo denso que cubre la superficie externa salvo las articulares, con capa fibrosa externa y capa osteogénica interna; se ancla al hueso por las fibras de Sharpey. Endostio: capa delgada de células osteoprogenitoras que tapiza las cavidades internas. Los dos participan del crecimiento y la reparación.',
  'Remodelación: la paratohormona estimula indirectamente al osteoclasto (el osteoclasto no tiene receptor de PTH: responde al osteoblasto vía RANKL), aumenta la resorción y sube la calcemia; la calcitonina inhibe al osteoclasto y baja la calcemia. La vitamina D aumenta la absorción intestinal de calcio.']},
 {'t': 'Tejido muscular', 'tit': 'Liso, esquelético y cardíaco', 'tb': [], 'p': [
  'Propiedades: contractilidad, excitabilidad o irritabilidad, extensibilidad y elasticidad. La contracción se produce por el deslizamiento de los filamentos finos de actina sobre los gruesos de miosina, con gasto de ATP y disparada por el calcio.',
  'Músculo liso: células fusiformes con un único núcleo central, sin estriaciones transversales, contracción involuntaria y lenta; está en vísceras y vasos. Músculo estriado esquelético: fibras multinucleadas con núcleos periféricos, estriado, contracción voluntaria. Músculo estriado cardíaco: células con un solo núcleo central, estriado, contracción involuntaria y automática, unidas por discos intercalares.',
  'Diferencias esquelético-cardíaco: además de lo anterior, en el esquelético el túbulo T se asocia a dos cisternas de retículo sarcoplásmico formando una tríada, a la altura de la unión de las bandas A e I; en el cardíaco se asocia a una sola cisterna formando una díada, a la altura de la línea Z.',
  'El sarcómero es la unidad funcional de la miofibrilla: va de una línea Z a la siguiente, con la banda A (filamentos gruesos), la banda I (solo finos) y la banda H. Al contraerse se acortan la banda I y la H, y la A no cambia.',
  'Los discos intercalares son uniones especializadas entre células cardíacas, con componente transversal (fascia adherente y desmosomas, que transmiten la fuerza) y longitudinal (uniones comunicantes, que propagan el impulso y permiten que el miocardio funcione como un sincicio).',
  'En el músculo liso la contracción se regula por el sistema calcio-calmodulina, que activa la quinasa de la cadena liviana de miosina (no hay troponina). Envolturas del músculo esquelético: endomisio (conectivo laxo alrededor de cada fibra), perimisio (más denso, rodea los fascículos) y epimisio (denso, rodea todo el músculo).']},
 {'t': 'Sistema cardiovascular', 'tit': 'Capas de la pared vascular, arterias, capilares y venas', 'tb': [], 'p': [
  'El sistema cardiovascular es un circuito cerrado y doble (pulmonar y sistémico) formado por el corazón y los vasos. El linfático, en cambio, es abierto y unidireccional, y transporta linfa hacia el sistema venoso. Un sistema porta es el que intercala un vaso entre dos redes capilares: porta hepático (venoso), porta renal y porta hipofisario.',
  'Las tres túnicas de la pared vascular. Íntima: endotelio y su lámina basal, subendotelio de conectivo laxo y membrana elástica interna, una lámina fenestrada bien visible en las arterias musculares. Media: capas concéntricas de músculo liso y de fibras elásticas y colágenas, con membrana elástica externa; es la que permite cambiar el diámetro y controlar la presión. Adventicia: conectivo laxo con fibras, tejido adiposo, vasa vasorum y nervi vasorum; da sostén, protección y nutrición.',
  'Arterias elásticas o de gran calibre (aorta, carótida, subclavia): media muy desarrollada con muchas láminas elásticas fenestradas; amortiguan la onda sistólica y mantienen el flujo en diástole. Arterias musculares o medianas: membrana elástica interna prominente y media con predominio de músculo liso; distribuyen la sangre. Arteriolas: pared muscular gruesa en relación con la luz y esfínteres precapilares; son las que regulan la resistencia periférica y la entrada de sangre al lecho capilar.',
  'Capilares, donde ocurre el intercambio con el líquido intersticial. Continuos: endotelio y membrana basal continuos, sin poros; en músculo, pulmón y SNC, donde con las uniones estrechas forman la barrera hematoencefálica. Fenestrados: con poros de 60 a 80 nm cubiertos por un diafragma; en glándulas endocrinas, intestino y riñón, donde hace falta mucha filtración o absorción. Sinusoides: muy dilatados, de pared y membrana basal discontinuas, que dejan pasar células y macromoléculas; en hígado, bazo, médula ósea y ganglios.',
  'Venas: pared más delgada, luz amplia, media pobre y adventicia que suele ser la capa más gruesa; funcionan como reservorio porque contienen la mayor parte del volumen sanguíneo a baja presión. Las válvulas venosas, pliegues de la íntima, impiden el reflujo y son más abundantes en los miembros inferiores porque la sangre circula en contra de la gravedad. El vasa vasorum irriga la pared de los vasos grandes y el nervi vasorum la inerva.']},
 {'t': 'Tejido nervioso', 'tit': 'Neurona, glía, meninges y organización', 'tb': [], 'p': [
  'Lo forman las neuronas, que reciben, integran y conducen el impulso, y la glía, que da sostén, nutrición, aislamiento y defensa.',
  'La neurona tiene soma o pericarion (núcleo grande y esférico con nucléolo evidente, abundante sustancia de Nissl y mitocondrias), dendritas (prolongaciones que aumentan la superficie de recepción de sinapsis) y un axón, que nace del cono axónico y conduce el impulso hacia otras células. La sustancia de Nissl son grumos basófilos de retículo endoplasmático rugoso y ribosomas libres del soma y las dendritas, nunca del axón ni del cono axónico.',
  'Clasificación de las neuronas: por el número de prolongaciones (unipolares, bipolares, seudomonopolares, multipolares), por la forma (piramidal, estrellada, fusiforme, piriforme) y por la función (sensitivas o aferentes, motoras o eferentes, e interneuronas).',
  'Glía del SNC: astrocitos (sostén, regulación del medio iónico, barrera hematoencefálica), oligodendrocitos (mielina del SNC, uno mieliniza varios axones), microglía (fagocítica, de origen monocítico) y ependimarias (tapizan ventrículos y conducto central, mueven el líquido cefalorraquídeo). Glía del SNP: células de Schwann (mielina del SNP, una por internodo de un solo axón) y células satélite (rodean los somas de los ganglios).',
  'Sustancia gris: somas, dendritas, axones amielínicos, glía y vasos; es donde hay sinapsis. Sustancia blanca: axones mielínicos, glía y vasos, sin sinapsis. En la médula espinal la gris está en el centro con forma de H y la blanca por fuera; en el encéfalo la gris está en la corteza y en núcleos profundos, con la blanca en el interior. El asta posterior o dorsal es sensitiva y el asta anterior o ventral, motora.',
  'Meninges, de afuera hacia adentro: duramadre (densa y resistente), aracnoides (avascular, con el espacio subaracnoideo lleno de líquido cefalorraquídeo) y piamadre (delgada, adherida al tejido nervioso). Espacios: epidural (virtual en el cráneo y real en la médula), subdural (virtual) y subaracnoideo (real, con LCR).',
  'Envolturas de un nervio periférico: endoneuro alrededor de cada fibra (axón más su célula de Schwann), perineuro alrededor de cada fascículo y epineuro alrededor del nervio entero.']},
 {'t': 'Sistema linfático', 'tit': 'Linfa, ganglio, timo y bazo', 'tb': [], 'p': [
  'Funciones: drenar el líquido intersticial y devolverlo a la sangre, transportar las grasas absorbidas en el intestino y montar la respuesta inmunitaria. Los enterocitos arman quilomicrones que no entran al capilar sanguíneo y viajan por los quilíferos y el conducto torácico hasta el sistema venoso.',
  'La linfa es un líquido con agua, proteínas, grasas, linfocitos y gases. Circula en un solo sentido y sin bomba: avanza por diferencia de presión, por la contracción de los vasos, por las válvulas que impiden el retroceso y por la compresión de los músculos vecinos. El conducto torácico recoge la linfa del abdomen, el hemitórax izquierdo, el brazo izquierdo y la cabeza izquierda y desemboca en el ángulo venoso izquierdo; el conducto linfático derecho recoge el resto y desemboca en el ángulo venoso derecho.',
  'Órganos linfoides primarios (médula ósea y timo): se generan y maduran los linfocitos, sin depender del antígeno. Secundarios (ganglios, bazo, amígdalas, MALT): los linfocitos ya maduros se activan y proliferan frente al antígeno.',
  'Timo: cápsula de conectivo con tabiques que dividen cada lóbulo en lobulillos, con corteza (muchos linfocitos T inmaduros y células epiteliales reticulares) y médula (menos linfocitos y los corpúsculos de Hassall, de células epiteliales concéntricas). Involuciona después de la pubertad.',
  'Ganglio linfático: cápsula con trabéculas, corteza superficial con nódulos o folículos, paracorteza (zona T) y médula con cordones y senos medulares. La linfa entra por los vasos aferentes al seno subcapsular, sigue por los senos trabeculares y medulares y sale por el vaso eferente del hilio. Un nódulo primario tiene linfocitos pequeños inmaduros; uno secundario tiene centro germinativo, donde proliferan y se diferencian los linfocitos B.',
  'Bazo: filtra sangre, no linfa. La pulpa blanca, alrededor de la arteria central, tiene la vaina linfoide periarteriolar (linfocitos T) y los nódulos esplénicos (linfocitos B), y cumple la función inmunológica. La pulpa roja, con sinusoides y cordones esplénicos, elimina eritrocitos viejos y material de desecho. El MALT es tejido linfático asociado a mucosas, sin cápsula, difuso o en nódulos, en el tubo digestivo (placas de Peyer, amígdalas), el respiratorio y el urogenital.']},
]
data = {'key': K, 'items': items, 'teoria': teoria, 'exams': [], 'lessons': {}}
json.dump(data, open(f'site/data/{K}.json', 'w'), ensure_ascii=False)
b = json.load(open('site/bank.json'))
b['materias'] = [m for m in b['materias'] if m['key'] != K]
b['materias'].append({'key': K, 'nombre': 'Histología', 'corto': 'Histología', 'color': '#c2185b',
                      'n': len(items), 'anio': 2, 'nplan': 12, 'nt': len(teoria)})
for x in b['plan']:
    if x['n'] == 12: x['key'] = K
json.dump(b, open('site/bank.json', 'w'), ensure_ascii=False)
p = json.load(open('site/pref.json')); p['hi-'] = K; json.dump(p, open('site/pref.json', 'w'), ensure_ascii=False)
print(len(items), 'items ·', len(teoria), 'temas')
