# Química Biológica: theory and questions taken from «RESUMEN Felipe Química biológica»
# (OCR of the 240 pages). Theory is written in my own words; exam answers by Claude.
import json
P = 'site/data/qbio.json'
d = json.load(open(P))
TE = {x['t']: x for x in d['teoria']}

def addp(t, *ps):
    x = TE[t]
    for p in ps:
        if p not in x['p']:
            x['p'].append(p)

addp('Hormonas e integración metabólica',
 'Señalización celular. Un primer mensajero (hormona, neurotransmisor) se une a un receptor y la célula amplifica esa señal hasta dar una respuesta. Los ligandos hidrosolubles no atraviesan la membrana: usan receptores de membrana, generan segundos mensajeros y actúan rápido. Los liposolubles (esteroides, hormonas tiroideas, derivados de la vitamina A) viajan unidos a proteínas transportadoras, entran a la célula y se unen a receptores intracelulares; su efecto es más lento porque pasa por la transcripción de genes.',
 'Proteínas G: son heterotrímeros (α, β, γ) que unen nucleótidos de guanina; con GTP están activas y con GDP inactivas. Cuando el ligando se une al receptor de 7 segmentos transmembrana, la subunidad α cambia GDP por GTP y se separa. En la vía Gs, α activa la adenilato ciclasa, sube el AMPc y este activa la proteína quinasa A (sus 2 subunidades reguladoras liberan a las 2 catalíticas). La señal se apaga porque α hidroliza su GTP y la fosfodiesterasa degrada el AMPc. Usan esta vía, entre otras, adrenalina (β), glucagón, LH, FSH, TSH, ACTH, PTH y ADH (V2). La Gi hace lo contrario: inhibe la adenilato ciclasa.',
 'Vía Gq: α-q activa la fosfolipasa C, que corta el PIP₂ de membrana en IP₃ y diacilglicerol (DAG). El IP₃ abre canales de Ca²⁺ del retículo y el calcio (unido a calmodulina) actúa como mensajero; el DAG queda en la membrana y, junto con el Ca²⁺, activa la proteína quinasa C. Ejemplos: adrenalina (α1), acetilcolina muscarínica, angiotensina II, TRH.',
 'Óxido nítrico: en el endotelio, el aumento de Ca²⁺-calmodulina activa la NO sintasa (arginina → NO + citrulina). El NO difunde al músculo liso, activa la guanilato ciclasa soluble, sube el GMPc y la proteína quinasa G favorece la recaptación de calcio: el músculo se relaja y baja la presión. Los nitratos vasodilatadores actúan liberando NO.',
 'Receptores tirosina quinasa: el receptor de insulina tiene 2 subunidades α externas (unen la hormona) y 2 β transmembrana unidas por puentes disulfuro; al unirse la insulina, las β se autofosforilan en tirosinas e inician la cascada. Receptores intracelulares: están unidos a chaperonas (hsp70, hsp90); al llegar la hormona se liberan, dimerizan, van al núcleo y se unen a secuencias reguladoras del ADN, induciendo o reprimiendo genes. Son bifuncionales: un dominio une la hormona y otro el ADN.')

addp('Vitaminas, minerales y xenobióticos',
 'Citocromo P450 (sistema monooxigenasa microsomal): hemoproteínas del retículo endoplásmico (sobre todo hepático) y de mitocondrias de tejidos que fabrican esteroides. Usan NADPH como dador de electrones (a través de una flavoproteína reductasa) y O₂: un átomo de oxígeno se incorpora al sustrato (hidroxilación) y el otro forma agua. Es la fase 1 de la biotransformación: vuelve más polares drogas, alcohol, hormonas esteroides o ácidos biliares para conjugarlos (fase 2, por ejemplo con ácido glucurónico o glutatión) y excretarlos. Muchos CYP se inducen o inhiben por drogas y alcohol, y su actividad también genera radicales.',
 'Radicales libres: especies con un electrón desapareado, muy reactivas, que inician reacciones en cadena. Los más citados son el anión superóxido (O₂•⁻), el radical hidroxilo (•OH) y los peroxilos (ROO•). Se forman por reducción incompleta del O₂ en la cadena respiratoria, en el citocromo P450, la xantina oxidasa, las ciclo y lipooxigenasas, en la oxidación de catecolaminas y en macrófagos activados; la reacción de Fenton (Fe²⁺ + H₂O₂ → Fe³⁺ + OH⁻ + •OH) es una fuente importante. Aumentan con tabaco, contaminación, radiación solar y estrés. Dañan lípidos de membrana (lipoperoxidación en cadena), proteínas y enzimas, y bases del ADN (envejecimiento, mutaciones, cáncer).',
 'Defensas antioxidantes. Enzimáticas: superóxido dismutasa (2 O₂•⁻ + 2 H⁺ → H₂O₂ + O₂; una forma citosólica con Cu-Zn y otra mitocondrial con Mn), catalasa de los peroxisomas (2 H₂O₂ → 2 H₂O + O₂) y glutatión peroxidasa, que depende de selenio y usa glutatión reducido; la glutatión reductasa lo regenera con NADPH (de ahí la importancia de la vía de las pentosas). No enzimáticas, aportadas por la dieta: vitaminas E y C, carotenos y flavonoides, que frenan la lipoperoxidación.')

addp('Metabolismo de lípidos',
 'Ciclo del glioxilato (glioxisomas de semillas, hongos, protozoos y bacterias): permite fabricar glúcidos a partir de ácidos grasos, algo que los animales no pueden hacer. Comparte con el ciclo de Krebs la citrato sintasa, la aconitasa y los pasos de succinato a oxalacetato, pero evita las dos descarboxilaciones: la isocitrato liasa parte el isocitrato en succinato y glioxilato, y la malato sintasa une el glioxilato con otro acetil-CoA para dar malato. Balance: 2 acetil-CoA rinden un succinato (C4) que sale hacia gluconeogénesis vía oxalacetato.',
 'Déficit de carnitina palmitoiltransferasa 1 (CPT1): los ácidos grasos de cadena larga no entran a la matriz mitocondrial. Forma hepática: en el ayuno no hay β-oxidación ni cuerpos cetónicos, los ácidos grasos se reesterifican como triglicéridos (hígado graso) y aparece hipoglucemia sin cetosis. Forma muscular: el músculo depende de la glucosa y aparece fatiga ante el ejercicio prolongado.')

addp('Metabolismo de compuestos nitrogenados',
 'Errores congénitos del catabolismo de fenilalanina y tirosina. Fenilcetonuria (PKU): falta la fenilalanina hidroxilasa hepática, que hace tirosina a partir de fenilalanina; la fenilalanina se acumula y se desvía a fenilpiruvato, tóxico para el sistema nervioso. Es autosómica recesiva, se detecta en el screening neonatal y se trata con dieta pobre en fenilalanina (la tirosina pasa a ser esencial). Alcaptonuria: falta la homogentisato oxidasa y se acumula ácido homogentísico (orina que se oscurece). Albinismo: falla la síntesis de melanina a partir de tirosina.',
 'Balance nitrogenado: positivo cuando ingresa más nitrógeno del que se elimina (crecimiento, embarazo, recuperación), negativo cuando se pierde más (desnutrición, traumatismos, vejez) y cero en el adulto sano. Un aporte suficiente de glúcidos y lípidos ahorra proteínas porque evita usarlas como combustible; los glúcidos ahorran más que los lípidos. Arginina e histidina se consideran esenciales durante el crecimiento.')

addp('Fotosíntesis',
 'Fotorrespiración: en plantas C3, con luz, calor y estomas cerrados sube el O₂ dentro de la hoja y la rubisco usa O₂ en lugar de CO₂. La ribulosa-1,5-bisfosfato se parte en 3-fosfoglicerato y fosfoglicolato. El glicolato pasa al peroxisoma, donde se oxida a glioxilato (con formación de H₂O₂) y se transamina a glicina; en la mitocondria 2 glicinas dan serina, CO₂ y NH₃. La serina vuelve al peroxisoma como glicerato y este entra al cloroplasto, donde con gasto de ATP se reincorpora al ciclo de Calvin como 3-fosfoglicerato. Intervienen cloroplasto, peroxisoma y mitocondria; se recuperan 3 de cada 4 carbonos y se pierde uno como CO₂, con gasto de energía.')

TP = {'t': 'Trabajos prácticos de laboratorio',
 'tit': 'Trabajos prácticos de laboratorio: ensayos enzimáticos en alimentos',
 'p': [
  'Los TP de la materia usan enzimas como indicadores en alimentos. Si una enzima sensible al calor sigue activa, el tratamiento térmico no fue suficiente (o la muestra se mezcló con producto crudo).',
  'Peroxidasa de la leche (ensayo de Dupouy): la leche cruda tiene peroxidasa, que con agua oxigenada oxida un cromógeno (guayacol o similar) y da color. La pasteurización alta la inactiva. Una leche pasteurizada da negativo; si da positivo, hay leche cruda agregada (adulterada) o el calentamiento falló.',
  'Fosfatasa alcalina: hidrolasa (fosfomonoesterasa) que libera fosfato de un éster fosfórico. Se inactiva a temperaturas de pasteurización, así que sirve para controlar que la leche se pasteurizó bien: si queda actividad, el proceso fue insuficiente. Se usa un sustrato artificial (fenilfosfato o p-nitrofenilfosfato) y se revela el fenol liberado con un reactivo de color, o se ve directamente el amarillo del p-nitrofenol.',
  'Deshidrogenasas bacterianas en leche (reductasa, azul de metileno): las bacterias oxidan sustratos y ceden H al azul de metileno, que actúa como aceptor artificial y pasa de azul a incoloro (forma leuco). Cuanto antes se decolora, más bacterias tiene la leche: el tiempo de decoloración mide su calidad higiénica.',
  'Catecol oxidasa (polifenol oxidasa) de vegetales: oxidorreductasa que oxida el catecol con O₂ a o-quinona, que polimeriza a pigmentos pardos (pardeamiento enzimático de frutas cortadas). Los metales pesados como el Pb²⁺ la inhiben, porque se unen a grupos tiol y desnaturalizan la proteína: a mayor concentración de plomo, menos color. En el gráfico se pone la concentración de Pb²⁺ en abscisas y la actividad (color o absorbancia) en ordenadas, con una curva descendente.',
  'Blanqueo o escaldado: calentamiento breve de frutas y hortalizas para inactivar sus enzimas (peroxidasa, polifenol oxidasa) antes de congelar o envasar. Se controla buscando actividad de peroxidasa o de catecol oxidasa en el material tratado: si ya no da color, el blanqueo fue efectivo.',
  'Otros ensayos: la catalasa (oxidorreductasa: 2 H₂O₂ → 2 H₂O + O₂) se reconoce por el burbujeo de oxígeno al agregar agua oxigenada a un extracto vegetal o hepático. La pepsina se ensaya a pH ácido (óptimo cercano a 2, se logra con HCl) siguiendo la digestión de una proteína como la clara de huevo coagulada o la caseína.'],
 'tb': []}
if TP['t'] not in TE:
    d['teoria'].append(TP)
else:
    TE[TP['t']].update(TP)

SRC1 = 'Química Biológica · 1.er parcial 07/09/2011, tema {} (resumen de Felipe)'
SRCF = 'Química Biológica · final {} (resumen de Felipe)'
OJO = 'El examen no trae la resolución; la respuesta la redactó Claude.'
items = []
def it(k, t, q, src, **kw):
    x = {'id': f'qbF-{len(items)+1:03d}', 'm': 'qbio', 'k': k, 't': t, 'q': q, 'src': src, 'ojo': kw.pop('ojo', OJO)}
    x.update(kw)
    items.append(x)

BE, GL, EN, TPL = 'Bioenergética', 'Metabolismo terminal y de glúcidos', 'Enzimas y cinética enzimática', 'Trabajos prácticos de laboratorio'

it('prob', BE, 'Calcular el rendimiento energético de la reacción NADH + H⁺ + ½ O₂ → NAD⁺ + H₂O. Datos: ΔE°′ = +1,14 V; F = 23,1 kcal/V·mol.', SRC1.format(1),
   a='ΔG°′ ≈ −52,7 kcal/mol; con 3 ATP (7,3 kcal c/u) se conservan 21,9 kcal: rendimiento ≈ 42 %.',
   s=[{'t': 'Energía libre de la reacción redox', 'e': 'ΔG°′ = −n·F·ΔE°′ = −2 × 23,1 × 1,14', 'r': '−52,7 kcal/mol'},
      {'t': 'Energía guardada como ATP', 'e': '3 ATP × 7,3 kcal/mol (valor clásico por NADH)', 'r': '21,9 kcal/mol'},
      {'t': 'Rendimiento', 'e': '21,9 / 52,7 × 100', 'r': '≈ 42 %'}],
   ojo=OJO + ' Con el valor moderno de 2,5 ATP por NADH el rendimiento da ≈ 35 %.')
it('prob', BE, 'Calcular el rendimiento energético de la reacción FADH₂ + ½ O₂ → FAD + H₂O. Datos: ΔE°′ = +1,0 V; F = 23,1 kcal/V·mol.', SRC1.format(3),
   a='ΔG°′ = −46,2 kcal/mol; con 2 ATP se conservan 14,6 kcal: rendimiento ≈ 32 %.',
   s=[{'t': 'Energía libre', 'e': 'ΔG°′ = −2 × 23,1 × 1,0', 'r': '−46,2 kcal/mol'},
      {'t': 'Energía en ATP', 'e': '2 ATP × 7,3 kcal/mol (valor clásico por FADH₂)', 'r': '14,6 kcal/mol'},
      {'t': 'Rendimiento', 'e': '14,6 / 46,2 × 100', 'r': '≈ 32 %'}])
it('prob', BE, 'Verificar si es energéticamente posible: Acetato + CoASH + ATP → Acetil-SCoA + AMP + PPi. Datos: ΔG°′ de hidrólisis de acetil-SCoA = −31,4 kJ/mol; ATP + H₂O → AMP + PPi, ΔG°′ = −61 kJ/mol.', SRC1.format(2),
   a='Sí: ΔG°′ total = +31,4 − 61 = −29,6 kJ/mol (exergónica).',
   s=[{'t': 'Formar el tioéster es la inversa de su hidrólisis', 'e': 'Acetato + CoASH → Acetil-SCoA + H₂O', 'r': '+31,4 kJ/mol'},
      {'t': 'Se acopla con la hidrólisis del ATP a AMP', 'e': 'ATP + H₂O → AMP + PPi', 'r': '−61 kJ/mol'},
      {'t': 'Suma', 'e': '+31,4 + (−61)', 'r': '−29,6 kJ/mol: posible'}],
   w='La hidrólisis posterior del PPi por la pirofosfatasa hace la reacción todavía más irreversible.')
it('prob', BE, 'La ΔG°′ de hidrólisis de la glucosa-1-fosfato a pH 7 y 37 °C es −5,0 kcal/mol. Calcular la constante de equilibrio de Glucosa-1-P + H₂O → Glucosa + Pi.', SRC1.format(4),
   a='K′eq ≈ 3,4 × 10³',
   s=[{'t': 'Relación entre ΔG°′ y K', 'e': 'ΔG°′ = −R·T·ln K → ln K = 5000 / (1,987 × 310)', 'r': 'ln K ≈ 8,12'},
      {'t': 'Antilogaritmo', 'e': 'K = e^8,12', 'r': '≈ 3,35 × 10³'}])
it('ms', BE, 'Con respecto al ATP, señalar lo correcto:', SRC1.format(4),
   o=['Tiene 2 enlaces fosfoanhídrido', 'Tiene 3 enlaces fosfoanhídrido', 'En la célula sus cargas negativas se neutralizan sobre todo con Mg²⁺', 'La ribosa se une al trifosfato por un enlace éster fosfórico', 'La ribosa se une a la adenina por un enlace N-glicosídico', 'La ribosa se une a la adenina por un enlace O-glicosídico'],
   c=[0, 2, 3, 4], a='2 enlaces fosfoanhídrido; Mg²⁺; éster fosfórico; N-glicosídico',
   w='Entre los tres fosfatos hay dos uniones anhídrido (las de «alta energía»); el fosfato α está esterificado al C5′ de la ribosa, y el C1′ se une al N9 de la adenina.')
it('open', BE, 'Una reacción espontánea tiene ΔG < 0. Si además tiene ΔH > 0, ¿cómo deberá ser su ΔS? Definir entropía.', SRC1.format(2),
   a='La entropía mide el desorden del sistema (la energía que no puede convertirse en trabajo útil). Como ΔG = ΔH − TΔS, si ΔH es positivo la única forma de que ΔG sea negativo es que ΔS sea positivo y lo bastante grande para que TΔS supere a ΔH: la reacción está impulsada por el aumento de entropía.')
it('mc', BE, 'Ordenar de menos oxidado a más oxidado: CH₃–CHO, CH₂=CH₂, HOOC–COOH, CH₃COOH.', SRC1.format(3),
   o=['CH₂=CH₂ < CH₃–CHO < CH₃COOH < HOOC–COOH', 'CH₃–CHO < CH₂=CH₂ < CH₃COOH < HOOC–COOH', 'CH₂=CH₂ < CH₃COOH < CH₃–CHO < HOOC–COOH', 'HOOC–COOH < CH₃COOH < CH₃–CHO < CH₂=CH₂'],
   c=0, a='CH₂=CH₂ < CH₃–CHO < CH₃COOH < HOOC–COOH',
   w='Estado de oxidación promedio del carbono: eteno −2, acetaldehído −1, ácido acético 0, ácido oxálico +3.')
it('vf', BE, '«El estado estacionario implica grandes cambios en las concentraciones de los componentes celulares.»', SRC1.format(3),
   c=False, a='Falso', w='En el estado estacionario las concentraciones se mantienen casi constantes: lo que se forma se consume a la misma velocidad.')
it('open', BE, '¿Qué criterio ordena los transportadores de la cadena respiratoria? ¿Cuál es el último transportador de hidrógenos?', SRC1.format(4),
   a='Se ordenan según su potencial de reducción creciente: los electrones van del par más negativo (NAD⁺/NADH) hacia el más positivo (O₂/H₂O). El último que transporta hidrógenos completos es la ubiquinona (coenzima Q); desde ahí, los citocromos solo transportan electrones.')
it('open', BE, 'Cadena respiratoria: ¿cuál es la carga del hierro oxidado del hemo de los citocromos? ¿Por dónde vuelven los H⁺ a la matriz?', SRC1.format(3),
   a='El hierro oxidado es Fe³⁺ (al reducirse pasa a Fe²⁺). Los protones vuelven a la matriz a través del canal Fo de la ATP sintasa, y ese flujo impulsa la síntesis de ATP.')
it('open', BE, '¿Por qué se dice que la fosforilación oxidativa está acoplada a la cadena respiratoria?', SRC1.format(1),
   a='Porque una depende de la otra a través del gradiente de protones: el transporte de electrones bombea H⁺ al espacio intermembrana y ese gradiente es lo que usa la ATP sintasa. Si no hay ADP la cadena se frena (control respiratorio), y si un desacoplante disipa el gradiente la cadena sigue pero no se forma ATP.')
it('open', 'Digestión', '¿Cuántas enzimas actúan en la digestión de los glúcidos? ¿Cuál es su origen y dónde están?', SRC1.format(1),
   a='La α-amilasa salival (glándulas salivales, actúa en la boca), la α-amilasa pancreática (páncreas, actúa en la luz del duodeno) y las disacaridasas del borde en cepillo del enterocito: maltasa, isomaltasa (α-dextrinasa), sacarasa, lactasa y trehalasa. Las disacaridasas son las que atacan los disacáridos de la dieta (sacarosa, lactosa) y los productos de la amilasa (maltosa, isomaltosa).')
it('vf', 'Digestión', '«La enteroquinasa convierte el pepsinógeno en pepsina.»', SRC1.format(4),
   c=False, a='Falso', w='La enteroquinasa del duodeno activa el tripsinógeno a tripsina. El pepsinógeno se activa en el estómago por el HCl y luego por la propia pepsina (autocatálisis).')
it('open', 'Enzimas y cinética enzimática', 'Definir zimógeno y dar un ejemplo.', SRC1.format(3),
   a='Es el precursor inactivo de una enzima, que se activa por proteólisis parcial (se corta un fragmento). Así las proteasas digestivas no dañan el tejido que las fabrica. Ejemplos: pepsinógeno → pepsina, tripsinógeno → tripsina, quimotripsinógeno → quimotripsina.')
it('open', GL, '¿Cuál es el destino del NADH formado en la glucólisis citoplasmática en aerobiosis? ¿Cuál es la función de la lanzadera del glicerol-fosfato y su balance?', SRC1.format(1),
   a='La membrana mitocondrial interna no deja pasar NADH, así que sus equivalentes de reducción entran por lanzaderas y terminan en la cadena respiratoria. En la del glicerol-fosfato, la DHAP se reduce a glicerol-3-P en el citosol y la glicerol-3-P deshidrogenasa mitocondrial (con FAD) lo reoxida, entregando los electrones a la ubiquinona: rinde 2 ATP por NADH (valor clásico) en vez de 3. La lanzadera malato-aspartato conserva los 3.')
it('ms', GL, 'Para la dihidroxiacetona fosfato (DHAP), señalar lo correcto:', SRC1.format(1),
   o=['Es producto de la acción de la aldolasa', 'Es sustrato de la triosa fosfato isomerasa', 'Participa en el transporte de equivalentes de reducción del citosol a la mitocondria (lanzadera del glicerol-fosfato)', 'Es metabolito de la rama no oxidativa de la ruta de las pentosas', 'Es sustrato de la aldolasa en la gluconeogénesis'],
   c=[0, 1, 2, 4], a='Producto de la aldolasa; sustrato de la TPI; lanzadera del glicerol-P; sustrato de la aldolasa en la gluconeogénesis',
   w='La rama no oxidativa de las pentosas produce gliceraldehído-3-P, no DHAP.')
it('open', GL, 'Escribir las 3 reacciones de la glucólisis que no se usan en la gluconeogénesis. ¿Qué tienen en común?', SRC1.format(1),
   a='Hexoquinasa (glucosa + ATP → glucosa-6-P + ADP), fosfofructoquinasa-1 (fructosa-6-P + ATP → fructosa-1,6-bisP + ADP) y piruvato quinasa (fosfoenolpiruvato + ADP → piruvato + ATP). Las tres tienen ΔG muy negativo, son irreversibles en la célula y son los puntos de regulación; la gluconeogénesis las rodea con otras enzimas (glucosa-6-fosfatasa, fructosa-1,6-bisfosfatasa, piruvato carboxilasa + PEP carboxiquinasa).')
it('open', GL, 'Indicar un modulador negativo para: i) la hexoquinasa; ii) la fosfofructoquinasa; iii) la piruvato quinasa.', SRC1.format(4),
   a='i) Glucosa-6-fosfato (su producto). ii) ATP en exceso y citrato. iii) ATP, alanina y acetil-CoA; en el hígado además la fosforilación inducida por glucagón.')
it('open', GL, '¿Qué función cumple el ciclo de Cori?', SRC1.format(4),
   a='El lactato que producen el músculo en ejercicio y los glóbulos rojos va por sangre al hígado, que lo convierte otra vez en glucosa por gluconeogénesis y la devuelve a la sangre. Así se recicla el lactato, se regenera NAD⁺ para que la glucólisis anaeróbica continúe y se mantiene la glucemia; el hígado paga el costo energético (6 ATP por glucosa contra 2 obtenidos en el músculo).')
it('prob', GL, 'Calcular el rendimiento en moles de ATP del catabolismo completo (hasta CO₂ + H₂O) de: a) fructosa; b) acetil-CoA.', SRC1.format(1),
   a='a) 38 ATP (36 si el NADH citosólico entra por la lanzadera del glicerol-P); b) 12 ATP.',
   s=[{'t': 'Fructosa → 2 piruvato', 'e': 'Igual que la glucosa: −2 ATP + 4 ATP + 2 NADH (2 × 3)', 'r': '8 ATP'},
      {'t': '2 piruvato → 2 acetil-CoA', 'e': '2 NADH × 3', 'r': '6 ATP'},
      {'t': '2 acetil-CoA por Krebs y cadena', 'e': '2 × (3 NADH × 3 + FADH₂ × 2 + 1 GTP)', 'r': '24 ATP'},
      {'t': 'Totales', 'e': 'a) 8 + 6 + 24; b) un acetil-CoA = 3 NADH + 1 FADH₂ + 1 GTP', 'r': 'a) 38 ATP; b) 12 ATP'}],
   ojo=OJO + ' Usa los valores clásicos de la cátedra (NADH = 3, FADH₂ = 2).')
it('prob', GL, 'Calcular el rendimiento en moles de ATP del catabolismo completo (hasta CO₂ + H₂O) de: a) gliceraldehído-3-fosfato; b) piruvato.', SRC1.format(2),
   a='a) 20 ATP (19 con la lanzadera del glicerol-P); b) 15 ATP.',
   s=[{'t': 'Gliceraldehído-3-P → piruvato', 'e': '1 NADH (3) + 2 ATP (fosfoglicerato quinasa y piruvato quinasa)', 'r': '5 ATP'},
      {'t': 'Piruvato → acetil-CoA', 'e': '1 NADH (piruvato deshidrogenasa)', 'r': '3 ATP'},
      {'t': 'Acetil-CoA → CO₂', 'e': 'Krebs + cadena', 'r': '12 ATP'},
      {'t': 'Totales', 'e': 'a) 5 + 3 + 12; b) 3 + 12', 'r': 'a) 20 ATP; b) 15 ATP'}],
   ojo=OJO + ' Valores clásicos (NADH = 3, FADH₂ = 2).')
it('prob', GL, 'Calcular el rendimiento en moles de ATP del catabolismo completo (hasta CO₂ + H₂O) de la fructosa-1,6-bisfosfato.', SRC1.format(3),
   a='40 ATP (38 con la lanzadera del glicerol-P).',
   s=[{'t': 'Ya está fosforilada', 'e': 'No se gastan los 2 ATP de hexoquinasa y fosfofructoquinasa', 'r': '0 ATP invertidos'},
      {'t': '2 triosas → 2 piruvato', 'e': '4 ATP + 2 NADH (2 × 3)', 'r': '10 ATP'},
      {'t': '2 piruvato → CO₂', 'e': '2 × 15', 'r': '30 ATP'},
      {'t': 'Total', 'e': '10 + 30', 'r': '40 ATP'}],
   ojo=OJO + ' Valores clásicos (NADH = 3, FADH₂ = 2).')
it('mc', GL, '¿Qué enzima convierte el piruvato en acetil-coenzima A?', SRC1.format(3),
   o=['Piruvato carboxilasa', 'Piruvato deshidrogenasa', 'Piruvato descarboxilasa', 'Lactato deshidrogenasa'],
   c=1, a='Piruvato deshidrogenasa',
   w='Es un complejo mitocondrial que hace la descarboxilación oxidativa del piruvato y une la glucólisis con el ciclo de Krebs. La piruvato carboxilasa da oxalacetato y la piruvato descarboxilasa (levaduras) da acetaldehído.')
it('open', GL, 'En el ciclo de Krebs, ¿se genera o se consume agua? ¿Cuántos moles?', SRC1.format(3),
   a='Se consumen 2 moles de agua por vuelta: uno en la citrato sintasa (hidrólisis del citril-CoA) y otro en la fumarasa (hidratación del fumarato a malato). La deshidratación y rehidratación de la aconitasa se compensan.')
it('open', GL, 'Reconocer en el ciclo de Krebs la secuencia hidroxiácido Cₓ → cetoácido Cₓ → cetoácido Cₓ₋₁, nombrando los compuestos.', SRC1.format(2),
   a='Isocitrato (hidroxiácido de 6 C) → oxalosuccinato (cetoácido de 6 C, unido a la enzima) → α-cetoglutarato (cetoácido de 5 C). Lo cataliza la isocitrato deshidrogenasa, con formación de NADH y liberación de CO₂.')
it('open', GL, 'Escribir la reacción de la glucógeno fosforilasa. ¿Qué balance en ATP tiene?', SRC1.format(1),
   a='(Glucosa)ₙ + Pi → (glucosa)ₙ₋₁ + glucosa-1-fosfato. Es una fosforólisis: no consume ni produce ATP (balance nulo). Como la glucosa sale ya fosforilada, si sigue por glucólisis se ahorra el ATP de la hexoquinasa (3 ATP netos en vez de 2).')
it('open', GL, 'Si se marca la glucosa en el C2, ¿dónde queda la marca en el producto de la rama oxidativa de la ruta de las pentosas?', SRC1.format(1),
   a='En la 6-fosfogluconato deshidrogenasa se pierde el C1 como CO₂; el antiguo C2 pasa a ser el C1 de la ribulosa-5-fosfato.')
it('open', GL, 'Para la rama oxidativa de la ruta de las pentosas a partir de glucosa libre, indicar ATP, NADPH, FADH₂ y producto. ¿Qué enzimas son oxidorreductasas y qué coenzima usan?', SRC1.format(4),
   a='ATP: −1 (hexoquinasa). NADPH: +2. FADH₂: 0. Producto: ribulosa-5-fosfato + CO₂. Las oxidorreductasas son la glucosa-6-fosfato deshidrogenasa y la 6-fosfogluconato deshidrogenasa, ambas con NADP⁺.')
it('open', GL, '¿Cuántos carbonos transfiere la transaldolasa? ¿Y la transcetolasa?', SRC1.format(3),
   a='La transaldolasa transfiere 3 carbonos (unidad de dihidroxiacetona) y la transcetolasa 2 carbonos (unidad glicolaldehído, con tiamina pirofosfato como coenzima).')
it('open', GL, '¿Qué enzimas se necesitan para sintetizar glucógeno a partir de glucosa? ¿Cuántos enlaces de alta energía cuesta guardar una glucosa?', SRC1.format(3),
   a='Hexoquinasa (o glucoquinasa en el hígado), fosfoglucomutasa, UDP-glucosa pirofosforilasa, glucógeno sintasa y enzima ramificante; la glucogenina inicia la molécula nueva. Cuesta 2 enlaces de alta energía por glucosa: el ATP de la hexoquinasa y el UTP que forma la UDP-glucosa (el PPi liberado se hidroliza y hace irreversible el paso).')
it('open', GL, 'Lactosa sintetasa: ¿cuáles son sus sustratos y qué tipo de enzima es?', SRC1.format(2),
   a='Sustratos: UDP-galactosa y glucosa; productos: lactosa y UDP. Es una transferasa (galactosiltransferasa) que en la glándula mamaria se asocia a la α-lactoalbúmina, que cambia su especificidad para que acepte glucosa.')
it('open', GL, 'Glucogenólisis: ¿qué enzimas participan y cuál es su balance energético?', SRC1.format(2),
   a='Glucógeno fosforilasa (con piridoxal fosfato), enzima desramificante (transferasa + α-1,6-glucosidasa) y fosfoglucomutasa; en el hígado además la glucosa-6-fosfatasa libera glucosa a la sangre. El balance es nulo: no se consume ni se forma ATP.')

it('mc', 'Bioenergética', 'Si la muestra analizada es leche pasteurizada adulterada con leche cruda, ¿qué resultado da el ensayo de Dupouy?', SRC1.format(1), t0=None,
   o=['Positivo: aparece color porque la peroxidasa de la leche cruda sigue activa', 'Negativo: la pasteurización inactivó todas las enzimas', 'Positivo solo si se agrega catalasa', 'No se puede saber con este ensayo'],
   c=0, a='Positivo', w='La peroxidasa de la leche cruda agregada sigue activa y colorea el reactivo. Una leche pasteurizada pura da negativo.')
for x in items[-1:]:
    x['t'] = TPL; x.pop('t0', None)
it('open', TPL, '¿Qué clase de enzima es la fosfatasa alcalina? Dar la ecuación. ¿Para qué se usa en el control de la leche?', SRC1.format(1),
   a='Es una hidrolasa (fosfomonoesterasa): R–O–PO₃²⁻ + H₂O → R–OH + Pi, con pH óptimo alcalino. Se inactiva con una pasteurización correcta, así que si la leche pasteurizada todavía muestra actividad, el tratamiento fue insuficiente. En el ensayo se usa un sustrato artificial (fenilfosfato o p-nitrofenilfosfato) y se revela el producto liberado con color.')
it('open', TPL, '¿Cómo se observa el efecto de concentraciones crecientes de Pb²⁺ sobre la catecol oxidasa? Dar la reacción de la enzima.', SRC1.format(1),
   a='Catecol + ½ O₂ → o-benzoquinona + H₂O; las quinonas polimerizan a pigmentos pardos. Con más Pb²⁺ aparece menos color (menos pardeamiento), porque los metales pesados se unen a los grupos tiol de la proteína y la inactivan. En un gráfico, [Pb²⁺] en el eje x y actividad (color o absorbancia) en el eje y, con una curva descendente.')
it('open', TPL, '¿Cómo se controla la efectividad del blanqueo de frutas u hortalizas? ¿Cómo se llama el proceso térmico?', SRC1.format(1),
   a='El proceso se llama blanqueo o escaldado (calentamiento breve). Se controla buscando actividad de enzimas termolábiles del vegetal, como la peroxidasa o la catecol oxidasa: si el material tratado ya no da color con el reactivo, las enzimas se inactivaron y el blanqueo fue efectivo.')
it('open', TPL, 'Ensayo de deshidrogenasas en leche con azul de metileno: ¿qué cambio se observa, qué importancia tiene el tiempo y para qué sirve?', SRC1.format(3),
   a='El azul de metileno actúa como aceptor de hidrógenos de las deshidrogenasas bacterianas y se reduce a su forma leuco, incolora: la leche pasa de azul a blanca. Cuanto más rápido se decolora, más bacterias hay. Sirve para estimar la calidad higiénica (carga microbiana) de la leche.')

SF12 = SRCF.format('diciembre 2012')
SF13 = SRCF.format('diciembre 2013, tema 3')
SFT = 'Química Biológica · final, preguntas de Tancioni y Ciaschini (resumen de Felipe)'
it('mc', EN, 'La enzima EC 2.1.2.1 es una:', SF12,
   o=['Oxidorreductasa', 'Liasa', 'Transferasa', 'Isomerasa'], c=2, a='Transferasa',
   w='El primer número del código EC indica la clase: 1 oxidorreductasas, 2 transferasas, 3 hidrolasas, 4 liasas, 5 isomerasas, 6 ligasas. La 2.1.2.1 es la serina hidroximetiltransferasa.')
it('mc', EN, 'En la representación de Lineweaver-Burk de una enzima michaeliana, el valor Km/Vmax corresponde a:', SF12,
   o=['La pendiente', 'La ordenada al origen', 'El punto de inflexión', 'La abscisa al origen'], c=0, a='La pendiente',
   w='1/v = (Km/Vmax)·(1/[S]) + 1/Vmax: la ordenada al origen es 1/Vmax y la abscisa al origen −1/Km.')
it('ms', EN, 'Señalar lo que NO es correcto para una enzima alostérica:', SFT,
   o=['Tiene centro catalítico (sitio activo) y centro regulador (sitio alostérico)', 'Es una proteína unitaria con estructura terciaria globular', 'Presenta un equilibrio entre dos estados de diferente actividad', 'El efector siempre interactúa con la enzima en el sitio activo', 'La curva de velocidad en función de [S] es sigmoidea'],
   c=[1, 3], a='«Proteína unitaria» y «el efector actúa en el sitio activo» son incorrectas',
   w='Las alostéricas suelen ser oligoméricas (varias subunidades) y el efector se une en un sitio distinto del activo.')
it('ms', EN, '¿En qué tipos de inhibición se forma el complejo ESI?', SFT,
   o=['Competitiva', 'No competitiva', 'Acompetitiva (incompetitiva)', 'En ninguna'], c=[1, 2], a='No competitiva y acompetitiva',
   w='El inhibidor competitivo solo se une a la enzima libre (EI); el no competitivo se une a E y a ES, y el acompetitivo solo a ES.')
it('mc', EN, '¿Qué inhibidor enzimático altera la Km pero no la Vmax?', SFT,
   o=['Competitivo', 'No competitivo', 'Acompetitivo', 'Irreversible'], c=0, a='Competitivo',
   w='Compite por el sitio activo: aumenta la Km aparente, pero con sustrato suficiente se alcanza la misma Vmax.')
it('ms', 'Lípidos', '¿Qué moléculas forman parte de las membranas celulares?', SF12,
   o=['Fosfolípidos', 'Proteínas', 'Esteroides (colesterol)', 'Oligosacáridos (en glucolípidos y glucoproteínas)', 'Triglicéridos', 'Ácidos biliares', 'Terpenos libres'],
   c=[0, 1, 2, 3], a='Fosfolípidos, proteínas, colesterol y oligosacáridos',
   w='Los triglicéridos no forman bicapas porque no son anfipáticos.')
it('ms', 'Lípidos', 'Una especie química pequeña, polar y con carga, atraviesa la membrana por:', SF12,
   o=['Difusión simple a través de la bicapa', 'Transporte activo', 'Difusión facilitada a través de proteínas transmembrana (canales o transportadores)', 'No puede atravesarla de ninguna forma'],
   c=[1, 2], a='Transporte activo o difusión facilitada por proteínas',
   w='La carga le impide pasar por el interior hidrofóbico de la bicapa; necesita canales o transportadores, a favor del gradiente (difusión facilitada) o en contra con gasto de energía (transporte activo).')
it('open', 'Lípidos', 'Ordenar de más soluble en hexano a más soluble en agua: colesterol, fosfatidilcolina, fosfatidiletanolamina, palmitato de sodio, palmitato de colesterilo, triacilglicerol.', SF12,
   a='Palmitato de colesterilo y triacilglicerol (los más apolares) → colesterol (tiene un solo OH) → fosfatidiletanolamina y fosfatidilcolina (anfipáticos) → palmitato de sodio (sal, el más soluble en agua).',
   ojo=OJO + ' El orden entre los dos fosfolípidos y entre los dos lípidos neutros depende del criterio de la cátedra.')
it('open', 'Lípidos', '¿Cómo se pueden distinguir con reacciones un aceite vegetal de un aceite mineral?', SF13,
   a='El aceite vegetal es una mezcla de triglicéridos: se saponifica con álcali (da jabón y glicerol), tiene índice de yodo y decolora el Br₂/CCl₄ por sus dobles enlaces, y admite hidrogenación catalítica. El aceite mineral es una mezcla de hidrocarburos saturados: no se saponifica, no fija yodo ni decolora el bromo.')
it('ms', 'Ácidos nucleicos y biosíntesis de proteínas', '¿Cuáles de estas uniones NO existen en la estructura de los ácidos nucleicos?', SFT,
   o=['Triésteres', 'Atracciones iónicas', 'Enlaces O-glicosídicos', 'Hemiacetales', 'Uniones N-glicosídicas', 'Fosfodiéster', 'Anhídridos'],
   c=[0, 2, 3, 6], a='Triésteres, O-glicosídicos, hemiacetales y anhídridos',
   w='Existen uniones N-glicosídicas (base–azúcar), fosfodiéster (entre nucleótidos) y atracciones iónicas de los fosfatos con contraiones o histonas. Los anhídridos solo aparecen en los nucleósidos di y trifosfato libres.')
it('open', 'Ácidos nucleicos y biosíntesis de proteínas', '¿Cuál es más estable a la hidrólisis, el ADN o el ARN? ¿Por qué?', SFT,
   a='El ADN. El ARN tiene un OH en el C2′ de la ribosa que, en medio alcalino, ataca al fosfodiéster vecino y lo corta (forma un fosfato cíclico 2′,3′). La desoxirribosa del ADN no tiene ese OH.')
it('open', 'Aminoácidos y proteínas', 'Explicar qué ocurre a nivel molecular al cocinar un huevo y al ondular el cabello.', SF12,
   a='Huevo: el calor rompe los puentes de hidrógeno y las interacciones que mantienen la estructura nativa de las proteínas de la clara; se desnaturalizan, exponen grupos hidrofóbicos y se agregan de forma irreversible (coagulan). Cabello: la queratina tiene muchos puentes disulfuro; se reducen con un tiol, se da la forma deseada y se reoxidan, formando disulfuros en posiciones nuevas.')
it('open', 'Aminoácidos y proteínas', 'Calcular el pI de la asparagina. ¿Es un aminoácido polar, no polar, ácido o básico?', SF13,
   a='Solo tiene dos grupos ionizables (α-COOH, pKa ≈ 2,0, y α-NH₃⁺, pKa ≈ 8,8), así que pI = (2,0 + 8,8)/2 ≈ 5,4. Es polar neutro: la amida de su cadena lateral forma puentes de hidrógeno pero no se ioniza. A pH menor que 2 está como catión, cerca del pI como zwitterión y a pH mayor que 9 como anión.',
   ojo=OJO + ' Los pKa exactos los daba el enunciado; usar esos valores.')
it('ms', 'Aminoácidos y proteínas', 'Sobre la estructura de las proteínas, señalar lo correcto:', SRCF.format('tema 2'),
   o=['La conformación más estable de una proteína es la de menor energía libre', 'Hay libre rotación en la unión peptídica', 'Una proteína globular tiene interior apolar y exterior polar', 'Una proteína globular tiene interior polar y exterior apolar', 'Los puentes de hidrógeno son la principal fuerza que induce el plegamiento'],
   c=[0, 2], a='Menor energía libre; interior apolar y exterior polar',
   w='El enlace peptídico tiene carácter parcial de doble enlace y no rota. La principal fuerza que impulsa el plegamiento es el efecto hidrofóbico.')
it('vf', 'Aminoácidos y proteínas', '«La estructura primaria del colágeno es una repetición de (Gly–X–Pro).»', SRCF.format('julio 2008'),
   c=True, a='Verdadero (con matices)',
   w='El colágeno repite Gly–X–Y, donde X suele ser prolina e Y hidroxiprolina. La glicina cada tres residuos es indispensable porque es la única que cabe en el centro de la triple hélice.')

ids = {x['id'] for x in d['items']}
new = [x for x in items if x['id'] not in ids]
for x in new:
    x['t0'] = x['t']
d['items'].extend(new)
json.dump(d, open(P, 'w'), ensure_ascii=False, indent=0)
print('items', len(d['items']), 'nuevos', len(new), 'teoria', len(d['teoria']))
