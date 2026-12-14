# -*- coding: utf-8 -*-
# Amplía Farmacobotánica con «Repaso 2 parcial.pptx» (22 preguntas de repaso de parcial)
# y «Sistemática Aplicada I.pptx» (cianobacterias, algas y hongos), carpeta «Farmacobotanica» del Drive.
import json
K = 'fbot'
d = json.load(open(f'site/data/{K}.json'))
TS = 'Sistemática I: Monera, Protista y Fungi'
TD = 'Drogas vegetales medicinales por acción'
SRR = '«Repaso 2 parcial.pptx» de la carpeta «Farmacobotanica» del Drive'
SRS = '«Sistemática Aplicada I.pptx» de la carpeta «Farmacobotanica» del Drive'
OJR = 'Es una pregunta del repaso del 2.º parcial que dio la cátedra. La diapositiva solo trae la respuesta de la primera consigna, así que el resto de las resoluciones las armó Claude con el material de la materia.'
OJ1 = 'Pregunta y respuesta del repaso del 2.º parcial de la cátedra: esta es la única consigna del repaso cuya clave figura en la diapositiva.'
OJS = 'No salió de un parcial: es una pregunta de práctica que armó Claude con la clase de Sistemática Aplicada I.'

d['teoria'].append({'t': TS, 'tit': 'Cianobacterias, algas y hongos', 'tb': [], 'p': [
 'La clasificación que usa la cátedra es la de cinco reinos de Whittaker (1969): Prokaryota o Monera, Protista, Fungi, Plantae y Animalia. Sistemática Aplicada I cubre los tres primeros y Sistemática Aplicada II, el reino Plantae.',
 'Las cianobacterias son fotótrofos oxigénicos con clorofila a y pigmentos accesorios, las ficobilinas: la ficocianina da el verde azulado y la ficoeritrina, el rojo. Su talo puede ser unicelular, filamentoso o colonial. Spirulina maxima se usa como complemento dietético, y Nostoc, Anabaena (que es heterocística) y Oscillatoria son los géneros de referencia.',
 'El reino Protista abarca siete divisiones de algas: euglenófitas, pirrófitas, criptomonadas, crisófitas o diatomeas, clorófitas o algas verdes, feófitas o algas pardas y rodófitas o algas rojas.',
 'Clorófitas, las algas verdes: van de unicelulares móviles a pluricelulares filamentosas y laminares, con reproducción asexual o sexual. Chlorella se usa en la depuración de aguas servidas, porque aporta el oxígeno de la fotosíntesis para que las bacterias descompongan la materia orgánica. Ulva lactuca, la lechuga de mar, es fuente de vitaminas y oligoelementos.',
 'Crisófitas o diatomeas: algas pardo-amarillentas, verde-amarillentas y doradas. Lo distintivo es la pared celular en dos mitades impregnadas de sílice opaco. De sus depósitos sale la tierra de diatomeas.',
 'Feófitas, las algas pardas: grupo marino, en su mayoría de gran tamaño, con alternancia de generaciones. Fucus vesiculosus se recolecta de abril a septiembre y se seca primero al sol y después en estufa; es rico en yodo, estimulante de la tiroides y estimula la degradación de triglicéridos. Al examen organoléptico es de color marrón negro a gris, olor a pescado y sabor mucilaginoso y salado, con láminas foliáceas y ramificación dicotómica. De las algas pardas salen también el ácido algínico y los alginatos, sales mixtas de potasio, sodio, calcio y magnesio, usados como laxantes por su manitol y mucílagos, en tratamientos de obesidad y como soporte de medicamentos.',
 'Rodófitas, las algas rojas: no tienen células flageladas, abundan en aguas tropicales y templadas, hay muy pocas de agua dulce y crecen adheridas a rocas u otras algas. De sus paredes celulares se obtienen los carragenanos.',
 'El reino Fungi se divide en cuatro clases: Zygomycetes, Ascomycetes, Basidiomycetes y Deuteromycetes, esta última una clase artificial que reúne a los hongos de los que se desconoce la reproducción sexual. Son productores de esporas, con reproducción sexual y asexual; su cuerpo son filamentos o hifas con pared celular, y el talo es la fase somática: en los mohos, el micelio.',
 'La pared celular de los hongos tiene lípidos, proteínas con enzimas hidrolíticas y glicoproteínas, sales minerales y pigmentos como la melanina. En la membrana plasmática el esterol principal es el ergosterol, que es justamente el blanco de buena parte de los antifúngicos.',
 'Las esporas separan los dos tipos de reproducción. Asexuales: artrosporas, esporangiosporas de los Zygomycetes, conidiosporas o conidias de Ascomycetes y Deuteromycetes, y clamidosporas. Sexuales: zigosporas de los Zygomycetes, ascosporas de los Ascomycetes y basidiosporas de los Basidiomycetes.',
 'Zygomycetes: Mucor tiene hifas no tabicadas que forman tabiques al desarrollarse, con micelio de apariencia algodonosa. Importan en fermentación y en la producción de ácidos: Mucor pyriformis da ácido cítrico, Mucor mucedo ácido acético y Rhizopus oryzae ácido láctico; también intervienen en la síntesis de cortisona.',
 'Ascomycetes: las formas más simples son las levaduras y las más complejas tienen micelio con hifas tabicadas. Saccharomyces cerevisiae se usa en la fermentación alcohólica de la cerveza, en panadería, para obtener enzimas y para producir vitaminas B2 y B12; en vino intervienen Saccharomyces apiculatus y ellipsoideus, y Saccharomyces boulardii es antidiarreico. Claviceps purpurea parasita gramíneas: sus ascosporas llegan por el viento a la base del ovario de la flor, germinan, lo invaden y lo reemplazan por el esclerocio, del que salen ergotamina, ergometrina y bromocriptina. Sus cuerpos fructíferos son apotecios, cleistotecios y peritecios.',
 'Deuteromycetes: Penicillium, de hifas tabicadas y conidias, da penicilina, griseofulvina —un antifúngico— y un hipocolesterolemiante. Aspergillus niger produce ácidos cítrico y glucónico y catalasa, Aspergillus oryzae amilasa y poligalacturonasa, y el género causa aspergilosis.',
 'Basidiomycetes: hifas tabicadas, micelio blanco, amarillo brillante o anaranjado. Agaricus bisporus es el comestible común y Amanita phalloides, el tóxico de referencia. Agaricus blazei tiene seis polisacáridos con actividad antitumoral, Boletus edulis se consume seco y el género Pleurotus, la gírgola, produce una sustancia con actividad sobre los niveles de LDL. Las citarias del género Cyttaria, el llao-llao, parasitan al género Nothofagus (coihue, lenga, ñire) en los bosques andinos patagónicos y tienen actividad antitumoral por el alto porcentaje de glucanos de sus paredes.',
 'Las tres simbiosis vegetales que pide la cátedra son los líquenes, las micorrizas —ecto y endomicorrizas— y las bacterias fijadoras de nitrógeno con las leguminosas. En el liquen el hongo recibe carbohidratos del alga y el alga queda protegida de las altas intensidades lumínicas; el micobionte contiene trehalosa y polialcoholes derivados de los azúcares del alga.']})

d['teoria'].append({'t': TD, 'tit': 'Las drogas vegetales que entran en el 2.º parcial, por acción', 'tb': [], 'p': [
 'Sedantes: valeriana, Valeriana officinalis (Valerianáceas), de la que se usa la raíz, con aceites esenciales.',
 'Digestivas y hepáticas: boldo, Boldea boldus (Monimiáceas), hoja, con alcaloides; menta como digestiva; cardo mariano, del que se usan los frutos, hepatoprotector y con flavonoides.',
 'Expectorantes: regaliz, Glycyrrhiza glabra (Fabáceas), raíz, con saponinas y con contraindicaciones que hay que observar; hiedra, de la que se usan las hojas, con saponinas; polígala; malva, por sus mucílagos.',
 'Antidepresivo: hipérico, Hypericum perforatum (Hiperáceas), del que se usan las flores y la planta entera, con flavonoides e hiperforina.',
 'Laxantes antraquinónicos: frángula y cáscara sagrada, de las que se usa la corteza, con heterósidos antraquinónicos; sen; aloe. Laxantes mecánicos: lino y llantén, que deben su acción a los mucílagos y no a los antraquinónicos.',
 'Venotónicos: rusco, sophora y arándano, con flavonoides de acción venotónica. Cardiotónicos: espino blanco y digital.',
 'Cicatrizantes, emolientes y demulcentes: caléndula, de la que se usan las flores; el mesófilo del aloe, por sus mucílagos.',
 'Circulatorio cerebral: ginkgo, que contiene flavonoides y mejora la circulación; se usan las hojas, no las raíces, y no es laxante.',
 'Drogas de las que se usan las semillas: lino, castaño de indias, cardo mariano. De las que se usan flores o inflorescencias: sophora, manzanilla, caléndula.']})

items = d['items']
def itR(k, t, q, key1=False, **kw):
    x = {'id': f'fb-{len(items)+1:03d}', 'm': K, 'k': k, 't': t, 'q': q, 'src': SRR, 'ojo': OJ1 if key1 else OJR}
    x.update(kw); x['t0'] = x['t']; items.append(x)
def itS(k, t, q, **kw):
    x = {'id': f'fb-{len(items)+1:03d}', 'm': K, 'k': k, 't': t, 'q': q, 'src': SRS, 'ojo': OJS}
    x.update(kw); x['t0'] = x['t']; items.append(x)

itR('prob', TD, 'Se desea preparar una tisana con efectos sedante y digestiva, eligiendo de esta lista: LINO, HIEDRA, MALVA, RUSCO, HIPÉRICO, CALÉNDULA, MANZANILLA, TAXUS, REGALIZ, SEN, BOLDO. '
    'Requerimientos: i. una especie sedante de la que se usen las raíces; ii. una especie digestiva, hoja; iii. una especie expectorante con contraindicaciones a observar, raíz; iv. una especie antidepresiva, varios tejidos. '
    '¿Qué especies seleccionó? Indicá nombre científico, familia, parte usada y principio activo.', key1=True,
    pi='Fijate que el requerimiento te da la parte de la planta: eso solo ya descarta varias especies de la lista.',
    d=['i. sedante, raíces', 'ii. digestiva, hoja', 'iii. expectorante con contraindicaciones, raíz', 'iv. antidepresiva, varios tejidos'],
    s=[{'t': 'Sedante, raíz', 'r': 'Valeriana officinalis (Valerianáceas), raíz, aceites esenciales'},
       {'t': 'Digestiva, hoja', 'r': 'Boldo: Boldea boldus (Monimiáceas), hoja, alcaloides'},
       {'t': 'Expectorante, raíz, con contraindicaciones', 'r': 'Glycyrrhiza glabra (Fabáceas), raíz, saponinas'},
       {'t': 'Antidepresiva, varios tejidos', 'r': 'Hypericum perforatum (Hiperáceas), flores y toda la planta, flavonoides (hiperforina)'}],
    a='1) Valeriana officinalis (Valerianáceas), raíz, aceites esenciales. 2) Boldo: Boldea boldus (Monimiáceas), hoja, alcaloides. '
      '3) Glycyrrhiza glabra (Fabáceas), raíz, saponinas. 4) Hypericum perforatum (Hiperáceas), flores y toda la planta, flavonoides (hiperforina).',
    x='Esta es la respuesta que da la propia diapositiva de la cátedra. Ojo con el taxus de la lista: es tóxico y no entra en una tisana.')
itR('ms', TD, 'Marcá la o las respuestas correctas que correspondan a ginkgo:',
    o=['Contiene flavonoides', 'Mejora la circulación', 'Se usan las raíces', 'Es laxante'],
    c=[0, 1], a='Flavonoides y mejora de la circulación',
    w='Del ginkgo se usan las hojas, no las raíces, y no tiene acción laxante.')
itR('vf', TD, 'Las cortezas de frángula y cáscara sagrada se utilizan como sedantes.', c=False, a='Falso',
    w='Se usan como laxantes: contienen heterósidos antraquinónicos.')
itR('ms', TD, 'Marcá la o las características que correspondan a caléndula:',
    o=['Se usan las flores', 'Uso sedante', 'Uso cicatrizante, emoliente y demulcente', 'Se usan las raíces'],
    c=[0, 2], a='Flores, y uso cicatrizante/emoliente/demulcente')
itR('ms', TD, 'Marcá la o las respuestas correctas para frángula:',
    o=['Se usa la corteza', 'Contiene heterósidos antraquinónicos', 'Uso laxante', 'Contiene mucílagos', 'Se usan las hojas'],
    c=[0, 1, 2], a='Corteza, antraquinónicos y uso laxante',
    w='Los mucílagos son de los laxantes mecánicos, como el lino y el llantén, no de los antraquinónicos.')
itR('mc', TD, 'Marcá las drogas vegetales que pueden estar en una tisana venotónica:',
    o=['Espino blanco / rusco / sophora', 'Rusco / sophora / arándano', 'Rusco / polígala / sophora',
       'Guaraná / sophora / aloe'], c=1, a='Rusco / sophora / arándano',
    w='Los tres tienen flavonoides de acción venotónica. El espino blanco es cardiotónico, la polígala expectorante y el aloe laxante.')
itR('ms', TD, 'Marcá la o las drogas vegetales que tienen acción cardiotónica:',
    o=['Espino blanco', 'Digital', 'Polígala', 'Valeriana'], c=[0, 1], a='Espino blanco y digital')
itR('ms', TD, 'Marcá las características que corresponden a cardo mariano:',
    o=['Se usan frutos', 'Uso hepatoprotector', 'Contiene flavonoides', 'Se usan las semillas', 'Uso digestivo'],
    c=[0, 1, 2], a='Frutos, hepatoprotector y flavonoides',
    w='La droga del cardo mariano son los frutos; su indicación de referencia es la hepatoprotección.')
itR('ms', TD, 'Marcá las especies de las cuales se usan las semillas:',
    o=['Llantén', 'Lino', 'Castaño de indias', 'Arándanos', 'Cáscara sagrada'],
    c=[0, 1, 2], a='Llantén, lino y castaño de indias',
    w='Del arándano se usa el fruto y de la cáscara sagrada, la corteza.')
itR('ms', TD, 'Marcá las especies que tienen acción expectorante:',
    o=['Hiedra', 'Polígala', 'Malva', 'Manzanilla'], c=[0, 1, 2], a='Hiedra, polígala y malva',
    w='La manzanilla es digestiva y antiinflamatoria, no expectorante.')
itR('ms', TD, 'Marcá las especies que contienen flavonoides con acción venotónica:',
    o=['Sophora', 'Rusco', 'Caléndula', 'Hiedra'], c=[0, 1], a='Sophora y rusco')
itR('ms', TD, 'Drogas vegetales que tienen acción laxante mecánica:',
    o=['Lino', 'Llantén', 'Aloe', 'Cáscara sagrada'], c=[0, 1], a='Lino y llantén',
    w='El aloe y la cáscara sagrada son laxantes antraquinónicos, no mecánicos.')
itR('vf', TD, 'Los laxantes mecánicos deben su acción a los mucílagos.', c=True, a='Verdadero',
    w='Los mucílagos captan agua, aumentan el volumen del bolo y estimulan el peristaltismo por distensión. Los antraquinónicos, en cambio, actúan irritando la mucosa y estimulando la secreción.')
itR('ms', TD, 'Marcá las características que corresponden a hiedra:',
    o=['Contiene saponinas', 'Se usan las hojas', 'Tiene acción expectorante', 'Contiene antraquinonas'],
    c=[0, 1, 2], a='Saponinas, hojas y acción expectorante')
itR('mc', TD, 'De las siguientes opciones elegí la que corresponde a una tisana de acción sedante, digestiva y antidepresiva:',
    o=['Sedante valeriana, digestiva menta, antidepresivo hipérico',
       'Sedante guaraná, digestiva lino, antidepresivo hipérico',
       'Sedante valeriana, digestiva menta, antidepresivo polígala'], c=0, a='Valeriana, menta e hipérico',
    w='El guaraná es estimulante, no sedante; el lino es laxante mecánico, no digestivo; y la polígala es expectorante, no antidepresiva.')
itR('vf', TD, 'El mesófilo del aloe contiene mucílagos de acción cicatrizante.', c=True, a='Verdadero',
    w='Conviene distinguir las dos drogas que da la misma planta: el gel o mesófilo, con mucílagos cicatrizantes, y el acíbar o látex de las células pericíclicas, con antraquinónicos laxantes.')
itR('ms', TD, 'Marcá las especies de las cuales se usan las flores o inflorescencias:',
    o=['Sophora', 'Manzanilla', 'Caléndula', 'Guaraná', 'Valeriana'], c=[0, 1, 2], a='Sophora, manzanilla y caléndula',
    w='Del guaraná se usan las semillas y de la valeriana, la raíz.')
itR('vf', TS, 'La simbiosis entre un hongo y un alga se denomina liquen.', c=True, a='Verdadero',
    w='El alga es el ficobionte y el hongo, el micobionte. El hongo recibe carbohidratos del alga y el alga queda protegida de las altas intensidades lumínicas.')
itR('mc', TS, 'Los carragenanos se obtienen de las paredes celulares de:',
    o=['Rodófitas (algas rojas)', 'Clorófitas (algas verdes)', 'Crisófitas (diatomeas)', 'Feófitas (algas pardas)'],
    c=0, a='Rodófitas',
    w='De las feófitas o algas pardas, en cambio, se obtienen las alginas y los alginatos.')
itR('mc', TS, 'Las algas que presentan impregnaciones de sílice en su pared celular son las:',
    o=['Crisófitas (diatomeas)', 'Rodófitas (algas rojas)', 'Clorófitas (algas verdes)', 'Feófitas (algas pardas)'],
    c=0, a='Crisófitas o diatomeas',
    w='Su pared está formada por dos mitades impregnadas de sílice opaco, y de sus depósitos sale la tierra de diatomeas.')
itR('ms', TS, 'En el reino Fungi, las esporas de reproducción asexual son:',
    o=['Esporangiosporas', 'Conidias', 'Zigosporas', 'Ascosporas', 'Basidiosporas'],
    c=[0, 1], a='Esporangiosporas y conidias',
    w='Las asexuales son artrosporas, esporangiosporas (Zygomycetes), conidiosporas o conidias (Ascomycetes y Deuteromycetes) y clamidosporas. Las sexuales son zigosporas, ascosporas y basidiosporas: una por clase.')
itS('mc', TS, '¿A qué reino pertenecen las cianobacterias y qué pigmentos accesorios tienen?',
    o=['Al reino Prokaryota o Monera; ficobilinas: ficocianina y ficoeritrina',
       'Al reino Protista; clorofila b', 'Al reino Fungi; melanina', 'Al reino Plantae; carotenos'],
    c=0, a='Monera, con ficobilinas',
    w='Son fotótrofos oxigénicos con clorofila a. La ficocianina da el color verde azulado y la ficoeritrina, el rojo.')
itS('mc', TS, '¿Qué cianobacteria se utiliza como complemento dietético?',
    o=['Spirulina maxima', 'Nostoc', 'Anabaena', 'Oscillatoria'], c=0, a='Spirulina maxima')
itS('mc', TS, 'Chlorella tiene importancia ambiental porque:',
    o=['Se usa en la depuración de aguas servidas: aporta el oxígeno de la fotosíntesis para que las bacterias descompongan la materia orgánica',
       'Fija nitrógeno atmosférico', 'Produce carragenanos', 'Acumula sílice'],
    c=0, a='Depuración de aguas servidas')
itS('ms', TS, 'Sobre Fucus vesiculosus, señalá lo correcto:',
    o=['Es un alga parda', 'Se recolecta de abril a septiembre y se seca primero al sol y luego en estufa',
       'Es rico en yodo y estimulante de la tiroides', 'Estimula la degradación de triglicéridos',
       'Su olor es inodoro y su sabor dulce'], c=[0, 1, 2, 3], a='Todas menos la última',
    w='Sus caracteres organolépticos son color marrón negro a gris, olor a pescado y sabor mucilaginoso y salado; macroscópicamente, láminas foliáceas con ramificación dicotómica.')
itS('mc', TS, 'El ácido algínico y los alginatos se obtienen de:',
    o=['Las algas pardas (feófitas)', 'Las algas rojas', 'Las diatomeas', 'Las cianobacterias'],
    c=0, a='Algas pardas',
    w='Son sales mixtas de potasio, sodio, calcio y magnesio. Se usan como laxantes, por el manitol y los mucílagos, en tratamientos de obesidad y como soporte de medicamentos.')
itS('mc', TS, '¿Cuál es el esterol principal de la membrana plasmática de los hongos?',
    o=['Ergosterol', 'Colesterol', 'Estigmasterol', 'Lanosterol'], c=0, a='Ergosterol',
    w='Es lo que explica la selectividad de buena parte de los antifúngicos, que apuntan a su síntesis o directamente a la molécula.')
itS('ms', TS, 'Relacioná clase de hongo con su espora sexual:',
    o=['Zygomycetes: zigosporas', 'Ascomycetes: ascosporas', 'Basidiomycetes: basidiosporas',
       'Deuteromycetes: deuterosporas'], c=[0, 1, 2], a='Las tres primeras',
    w='Los Deuteromycetes son una clase artificial: reúne justamente a los hongos de los que se desconoce la reproducción sexual.')
itS('mc', TS, 'Claviceps purpurea parasita gramíneas y forma un esclerocio. ¿Qué principios activos se obtienen de él?',
    o=['Ergotamina, ergometrina y bromocriptina', 'Penicilina y griseofulvina',
       'Ácido cítrico y glucónico', 'Carragenanos'], c=0, a='Alcaloides del cornezuelo',
    w='Las ascosporas llegan por el viento a la base del ovario de la flor, germinan, las hifas invaden el tejido ovárico y lo reemplazan por el esclerocio.')
itS('ms', TS, '¿Qué produce el género Penicillium, según la clase?',
    o=['Penicilina', 'Griseofulvina, un antifúngico', 'Un hipocolesterolemiante',
       'Ácido cítrico'], c=[0, 1, 2], a='Las tres primeras',
    w='El ácido cítrico y el glucónico son de Aspergillus niger, que además da catalasa; Aspergillus oryzae da amilasa y poligalacturonasa.')
itS('mc', TS, 'Las citarias del género Cyttaria, el llao-llao, parasitan a:',
    o=['El género Nothofagus: coihue, lenga y ñire, en los bosques andinos patagónicos',
       'Las gramíneas', 'Los eucaliptos', 'Las leguminosas'], c=0, a='Nothofagus',
    w='Son comestibles y tienen actividad antitumoral por el alto porcentaje de glucanos de sus paredes celulares.')
itS('ms', TS, '¿Cuáles son las tres simbiosis vegetales que marca la clase?',
    o=['Líquenes', 'Micorrizas, ecto y endomicorrizas', 'Bacterias fijadoras de nitrógeno con leguminosas',
       'Parasitismo de Claviceps sobre gramíneas'], c=[0, 1, 2], a='Las tres primeras',
    w='El parasitismo no es simbiosis: en la simbiosis hay interdependencia fisiológica equilibrada, sin estimulación permanente de los mecanismos de defensa.')
itS('mc', TS, 'En el liquen, ¿qué aporta cada simbionte?',
    o=['El hongo recibe carbohidratos del alga y el alga queda protegida de las altas intensidades lumínicas',
       'El alga recibe carbohidratos del hongo', 'Los dos fijan nitrógeno',
       'El hongo aporta clorofila'], c=0, a='Carbohidratos del alga, protección para el alga',
    w='El micobionte contiene además trehalosa y polialcoholes derivados de los azúcares que le pasa el alga.')

json.dump(d, open(f'site/data/{K}.json', 'w'), ensure_ascii=False)
b = json.load(open('site/bank.json'))
for m in b['materias']:
    if m['key'] == K: m['n'] = len(items); m['nt'] = len(d['teoria'])
json.dump(b, open('site/bank.json', 'w'), ensure_ascii=False)
print(len(items), 'items ·', len(d['teoria']), 'temas · 22 del repaso de parcial')
