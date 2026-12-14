# -*- coding: utf-8 -*-
# Química Medicinal: antibióticos betalactámicos y quimioterápicos sintéticos, a partir de
# «Resumen final_251130_231928.pdf» (manuscrito de 30 pág., 28 MB, leído página por página como imagen
# desde el disco sincronizado). Teoría redactada por Claude; la sección de opioides del resumen se omite.
import json
K = 'qmed'
d = json.load(open(f'site/data/{K}.json')); items = d['items']; n0 = len(items)
BL, QT = 'Antibióticos betalactámicos', 'Quimioterápicos sintéticos'
SR = 'Elaborada a partir del «Resumen final» manuscrito de Química Medicinal (carpeta «31.Quimica Medicinal»)'
OJ = 'Pregunta de práctica armada con el resumen: no es una consigna de la cátedra.'
OJC = 'Pregunta de práctica armada con el resumen. El resumen tenía un error en este punto; acá va corregido.'
def add(k, t, q, a, ojo=OJ, **kw):
    o = {'id': f'qmG-{len(items)-n0+1:03d}', 'm': K, 'k': k, 't': t, 'q': q, 'a': a, 'src': SR, 'ojo': ojo}
    o.update(kw); o['t0'] = t; items.append(o)
def mc(t, q, ops, c, x, ojo=OJ): add('mc', t, q, ops[c], ojo, o=ops, c=c, x=x)
def vf(t, q, c, x, ojo=OJ): add('vf', t, q, ('Verdadero. ' if c else 'Falso. ') + x, ojo, c=c)

T = [
 {'t': BL, 'tit': 'Anillo betalactámico, penicilinas, cefalosporinas, carbapenemes y resistencia',
  'p': ['El farmacóforo es el anillo betalactámico: una amida cíclica de cuatro miembros. Por la tensión del anillo y porque el nitrógeno, al estar en un sistema bicíclico, no puede deslocalizar bien su par de electrones sobre el carbonilo, la amida es mucho más reactiva que una amida común: actúa como agente acilante.',
        'Mecanismo: el betalactámico imita al extremo D-alanil-D-alanina del peptidoglicano y acila de forma covalente a las transpeptidasas, las proteínas fijadoras de penicilina (PBP), que arman los entrecruzamientos de la pared. Sin pared resistente, la bacteria no soporta la diferencia de presión osmótica con el medio: entra agua y se lisa. Son bactericidas y actúan sobre bacterias en crecimiento.',
        'Las penicilinas tienen el anillo betalactámico fusionado a un tiazolidínico (penam). El núcleo es el ácido 6-aminopenicilánico (6-APA), que se obtiene por fermentación de Penicillium; la cepa original, P. notatum, rendía poco, y se mejoró con P. chrysogenum. Agregando distintos precursores al medio, o acilando el 6-APA por semisíntesis, se cambia la cadena lateral unida por amida al nitrógeno de la posición 6, que es el único punto donde se puede sustituir sin perder actividad.',
        'Bencilpenicilina (penicilina G): la primera. Es lábil en medio ácido, así que no sirve por vía oral, y se elimina rápido, por lo que hay que darla seguido o en forma de depósito (penicilina benzatínica). Fenoximetilpenicilina (penicilina V): el oxígeno de la cadena lateral atrae electrones y reduce la participación del carbonilo de la cadena en el ataque al anillo, con lo que resiste el ácido gástrico y se puede dar por vía oral. Ambas actúan sobre todo contra cocos gram positivos.',
        'El espectro depende de la pared. En las gram positivas el peptidoglicano es grueso pero está expuesto: el antibiótico llega a las PBP sin barreras. En las gram negativas el peptidoglicano es fino pero está cubierto por una membrana externa lipídica, que el betalactámico debe atravesar por las porinas. Las aminopenicilinas, como la ampicilina y la amoxicilina, tienen un grupo amino en la cadena lateral que las vuelve más hidrófilas y les permite pasar por las porinas: amplían el espectro a gram negativas. Como contrapartida alteran la flora intestinal y dan diarrea con más frecuencia.',
        'Las cefalosporinas tienen el betalactámico fusionado a un anillo dihidrotiazínico de seis miembros (cefem), con núcleo de ácido 7-aminocefalosporánico (7-ACA). Tienen dos puntos de sustitución, en C7 y en C3, y son en general más estables frente a betalactamasas. Por generaciones: la primera es fuerte sobre gram positivas, como las de la piel, y se usa en infecciones de piel y profilaxis quirúrgica; la segunda amplía hacia gram negativas; la tercera es más activa sobre gram negativas y algunas, como la ceftazidima, sobre Pseudomonas, y varias atraviesan la meninge inflamada; la cuarta combina ambos espectros.',
        'Los carbapenemes, como el imipenem y el meropenem, tienen el espectro más amplio y son muy resistentes a las betalactamasas. Se reservan para infecciones graves por gérmenes multirresistentes. Los monobactámicos, como el aztreonam, tienen el anillo betalactámico solo, y actúan únicamente sobre gram negativas.',
        'Resistencia. Hay tres mecanismos: las betalactamasas, enzimas que hidrolizan el anillo y lo inactivan, que es el más importante; las PBP modificadas con baja afinidad, como en el estafilococo resistente a meticilina; y la menor permeabilidad o las bombas de eflujo en gram negativas. Las respuestas químicas: cadenas laterales voluminosas que impiden el acceso de la enzima, como en la meticilina y la oxacilina; y los inhibidores de betalactamasas, que se combinan con el antibiótico, como el ácido clavulánico con la amoxicilina, el sulbactam con la ampicilina o el tazobactam con la piperacilina.',
        'En general los betalactámicos atraviesan mal la barrera hematoencefálica, salvo cuando la meninge está inflamada. Su principal efecto adverso es la alergia: el anillo abierto se une covalentemente a proteínas propias y actúa como hapteno.']},
 {'t': QT, 'tit': 'Antipalúdicos, antifolatos, nitrofuranos, nitroimidazoles y quinolonas',
  'p': ['Quimioterápico es todo fármaco que actúa selectivamente sobre un agente causal (bacteria, hongo, protozoo o célula tumoral) con mínimo daño al huésped. Clásicamente se distinguía antibiótico, de origen natural, de quimioterápico, sintético; hoy el término antibiótico se usa para ambos.',
        'Antipalúdicos quinolínicos. La quinina, alcaloide de la corteza de quina, fue el prototipo. Por simplificación molecular se llegó a las aminoquinolinas sintéticas. La cloroquina, una 4-aminoquinolina, actúa sobre las formas sanguíneas de todas las especies de Plasmodium: se acumula en la vacuola digestiva del parásito e impide que este detoxifique el hemo de la hemoglobina que digiere. La primaquina, una 8-aminoquinolina, actúa sobre las formas hepáticas latentes, pero es más tóxica, con hemólisis en déficit de glucosa-6-fosfato deshidrogenasa.',
        'Antifolatos (diaminopirimidinas). Inhiben la dihidrofolato reductasa, que convierte el ácido fólico en su forma activa, necesaria para sintetizar las bases del ADN. La selectividad se logra con la estructura: la trimetoprima tiene afinidad mucho mayor por la enzima bacteriana que por la humana, y se combina con el sulfametoxazol, que bloquea un paso previo de la misma vía; la pirimetamina es selectiva para la de protozoos y se usa en toxoplasmosis y paludismo. El metotrexato, análogo del ácido fólico con un amino en lugar del oxo en 4 y un metilo en el N10, inhibe la enzima humana: es antineoplásico e inmunosupresor.',
        'Nitrofuranos. El grupo nitro sobre un anillo de furano se reduce en la célula del microorganismo y genera intermediarios reactivos que dañan el ADN; por eso son también mutagénicos. La nitrofurazona se usa solo por vía tópica; la nitrofurantoína alcanza concentraciones útiles solo en orina, en infecciones urinarias; el nifurtimox se usa en la enfermedad de Chagas.',
        'Nitroimidazoles. El mismo principio, con el grupo nitro sobre un imidazol: el metronidazol se activa por reducción en anaerobios y protozoos (tricomonas, giardias, amebas), que tienen el sistema reductor necesario. La mutagenicidad depende del anillo al que está unido el grupo nitro.',
        'Quinolonas. Derivan del ácido nalidíxico, un subproducto de la síntesis de la cloroquina con actividad antibacteriana. Inhiben la ADN girasa y la topoisomerasa IV bacterianas, enzimas que manejan el superenrollamiento del ADN. Las fluoroquinolonas, con un flúor en la posición 6 y una piperazina en la 7, como la ciprofloxacina y la levofloxacina, tienen mucho más espectro y mejor distribución. Hay que separarlas de los antiácidos con calcio, magnesio o aluminio, que las quelan, y están desaconsejadas en niños por el riesgo sobre el cartílago.']},
]
d['teoria'].extend(T)

mc(BL, '¿Qué hace que la amida del anillo betalactámico sea tan reactiva como agente acilante?', [
    'La tensión del anillo de cuatro miembros y la menor deslocalización del par electrónico del nitrógeno sobre el carbonilo',
    'La presencia del azufre del anillo tiazolidínico, que actúa como nucleófilo', 'El grupo carboxilo libre, que acidifica el medio', 'La cadena lateral aromática en la posición 6'], 0,
    'En una amida común el nitrógeno estabiliza el carbonilo por resonancia. En el sistema bicíclico tenso esa resonancia está impedida, y el carbonilo queda muy electrofílico: acila con facilidad a la serina de las PBP.')
add('open', BL, 'Explicá el mecanismo de acción de los betalactámicos y por qué son bactericidas.',
    'Imitan al extremo D-alanil-D-alanina de los precursores del peptidoglicano y acilan de forma covalente e irreversible a las transpeptidasas (PBP), que son las que entrecruzan las cadenas de la pared. '
    'La bacteria sigue creciendo pero arma una pared defectuosa. Como su interior es mucho más concentrado que el medio, entra agua y se lisa. Por eso son bactericidas, y actúan sobre bacterias en división activa.')
add('open', BL, '¿Por qué la penicilina V se puede administrar por vía oral y la penicilina G no?',
    'La penicilina G es inestable en medio ácido: el carbonilo de su cadena lateral ataca al anillo betalactámico y lo abre, así que el jugo gástrico la destruye. '
    'En la penicilina V, el oxígeno del grupo fenoxi atrae electrones y disminuye la capacidad de ese carbonilo de participar en el ataque. Así resiste la hidrólisis ácida y llega intacta al intestino. No impide la hidrólisis, pero la retarda lo suficiente.')
add('open', BL, '¿Por qué las aminopenicilinas, como la ampicilina, amplían el espectro a gram negativas?',
    'Las gram negativas tienen una membrana externa lipídica sobre el peptidoglicano, y el antibiótico tiene que atravesarla por las porinas, canales que dejan pasar moléculas pequeñas e hidrófilas. '
    'El grupo amino de la cadena lateral hace más hidrófila a la molécula y le permite atravesar las porinas. Como contrapartida, al actuar sobre más bacterias intestinales, altera la flora y da diarrea con más frecuencia.')
vf(BL, 'Los betalactámicos llegan mejor a las gram positivas porque su pared es más fina.', False,
   'Es al revés: las gram positivas tienen un peptidoglicano grueso, pero expuesto, sin membrana externa, así que el antibiótico llega a las PBP sin barreras. Las gram negativas tienen un peptidoglicano fino cubierto por una membrana externa lipídica, que es la verdadera barrera. El resumen lo decía al revés.', ojo=OJC)
add('open', BL, '¿Cuál es el único punto de las penicilinas donde se puede sustituir sin perder actividad, y cómo se obtienen las semisintéticas?',
    'El nitrógeno de la cadena lateral en la posición 6, que lleva la acilamida. El núcleo bicíclico y el carboxilo deben conservarse. '
    'Las semisintéticas se obtienen a partir del ácido 6-aminopenicilánico (6-APA), producido por fermentación de Penicillium, al que se le acila el amino de la posición 6 con distintos ácidos. Así se modulan la estabilidad en ácido, el espectro y la resistencia a betalactamasas.')
add('open', BL, 'Describí los mecanismos de resistencia bacteriana a los betalactámicos y las estrategias químicas para superarlos.',
    'Mecanismos: las betalactamasas, que hidrolizan el anillo y lo inactivan, son el más importante; las PBP modificadas con baja afinidad, como en el estafilococo resistente a meticilina; y la reducción de porinas o las bombas de eflujo en gram negativas. '
    'Estrategias: cadenas laterales voluminosas que impiden el acceso de la enzima, como en la meticilina y la oxacilina; inhibidores de betalactamasas asociados, como clavulánico con amoxicilina o tazobactam con piperacilina; núcleos intrínsecamente más estables, como las cefalosporinas de generaciones altas y los carbapenemes.')
mc(BL, 'Las cefalosporinas de tercera generación se caracterizan por:', [
    'Mayor actividad sobre gram negativas, incluso Pseudomonas en algunas, y mayor estabilidad frente a betalactamasas',
    'Actividad casi exclusiva sobre cocos gram positivos de la piel', 'Ser inestables en ácido y no poder darse nunca por vía oral', 'Tener un núcleo de ácido 6-aminopenicilánico'], 0,
    'Su núcleo es el ácido 7-aminocefalosporánico. A medida que se avanza en generaciones, gana actividad sobre gram negativas; la primera es la de los gram positivos.')
add('open', BL, '¿Por qué los betalactámicos son alergénicos?',
    'Porque el anillo, al abrirse, acila de forma covalente a proteínas propias, igual que acila a las PBP. El derivado peniciloil unido a la proteína se comporta como hapteno con su carrier y desencadena la respuesta inmune, que puede ir desde una erupción hasta la anafilaxia mediada por IgE.')
add('open', QT, 'Diferenciá cloroquina y primaquina: estructura, sobre qué formas del Plasmodium actúan y toxicidad.',
    'La cloroquina es una 4-aminoquinolina. Actúa sobre las formas sanguíneas de todas las especies: se concentra en la vacuola digestiva del parásito y le impide detoxificar el hemo que libera al digerir la hemoglobina. '
    'La primaquina es una 8-aminoquinolina. Actúa sobre las formas hepáticas latentes, lo que evita las recaídas. Es más tóxica: da hemólisis en personas con déficit de glucosa-6-fosfato deshidrogenasa y daño hepático.')
add('open', QT, '¿Cómo se logra la selectividad de las diaminopirimidinas sobre la dihidrofolato reductasa de distintos organismos?',
    'Las tres inhiben la misma enzima, pero pequeñas diferencias estructurales cambian la afinidad por la enzima de cada especie. La trimetoprima se une miles de veces más a la de las bacterias que a la humana: antibacteriano. La pirimetamina es selectiva para la de protozoos: toxoplasmosis y paludismo. El metotrexato, análogo del ácido fólico, inhibe la enzima humana: antineoplásico e inmunosupresor. '
    'La trimetoprima se combina con el sulfametoxazol porque bloquean dos pasos sucesivos de la misma vía, y el efecto es sinérgico.')
add('open', QT, '¿Cuál es el mecanismo común de nitrofuranos y nitroimidazoles y qué consecuencia tiene sobre su seguridad?',
    'Son profármacos: el grupo nitro se reduce dentro del microorganismo y genera intermediarios reactivos, radicales, que dañan el ADN. La selectividad viene de que los anaerobios y los protozoos tienen el sistema reductor que los activa. '
    'La consecuencia es que son mutagénicos. La nitrofurazona se limita al uso tópico, y el nifurtimox se reserva para la enfermedad de Chagas, donde el beneficio justifica el riesgo.')
mc(QT, 'Las quinolonas actúan inhibiendo:', ['La ADN girasa y la topoisomerasa IV bacterianas', 'La síntesis de la pared por acilación de las PBP', 'La dihidrofolato reductasa', 'La subunidad 30S del ribosoma'], 0,
   'Derivan del ácido nalidíxico. El flúor en 6 y la piperazina en 7 de las fluoroquinolonas amplían el espectro y mejoran la distribución.')
vf(QT, 'Las fluoroquinolonas pueden tomarse junto con antiácidos de magnesio o aluminio sin problemas.', False,
   'Los cationes di y trivalentes forman quelatos con el grupo cetoácido de la quinolona y reducen mucho su absorción. Hay que separarlas varias horas.')

json.dump(d, open(f'site/data/{K}.json', 'w'), ensure_ascii=False)
b = json.load(open('site/bank.json'))
for m in b['materias']:
    if m['key'] == K: m['n'] = len(items); m['nt'] = len(d['teoria'])
json.dump(b, open('site/bank.json', 'w'), ensure_ascii=False)
print(f'+{len(items)-n0} → {len(items)} · temas {len(d["teoria"])}')
