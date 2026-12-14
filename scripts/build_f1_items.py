# Farmacología I (plan 27, 4.º año) — materia nueva.
# Preguntas tomadas de los exámenes con respuesta de la carpeta 27.Farmacologia I del Drive:
# «Parciales Choi Con RTA.docx», «CHOI KUNFUPANDA RESPUESTAS..docx», «Farmaco choice por temas sin resolver.pdf»,
# «fin1.docx» y «fin1 (2).docx» (finales tema 1 y 2), «TP N°1 Curvas dosis respuesta.pdf» y
# «Cuestionario de RAM.pdf». La teoría la escribí yo a partir de las clases de la cátedra.
import json
K = 'farmaco1'
t = json.load(open('f1_teo.json'))
T, teoria = t['T'], t['teoria']
SR = {
 'choi': 'Parciales de Farmacología I de la cátedra Choi, con respuestas («Parciales Choi Con RTA.docx» del Drive)',
 'kfp': 'Banco de preguntas resueltas «CHOI KUNFUPANDA RESPUESTAS.docx» (carpeta 27.Farmacologia I del Drive)',
 'cho': 'Choice por temas de Farmacología I («Farmaco choice por temas sin resolver.pdf», resuelto)',
 'fin': 'Examen final de Farmacología I, cátedra Choi, temas 1 y 2 («fin1.docx» y «fin1 (2).docx»)',
 'tp1': 'TP N.º 1 de Farmacología I: Farmacodinamia y curvas dosis-respuesta (guía de la cátedra)',
 'ram': 'Cuestionario de Reacciones Adversas a Medicamentos de la cátedra (guía de preguntas)',
}
OJ_R = 'El enunciado salió del choice de la cátedra, que circula sin respuestas marcadas: la resolución es nuestra.'
OJ_P = 'La guía plantea la pregunta sin respuesta escrita: la resolución es nuestra.'
items = []
def it(k, tk, src, q, **kw):
    x = {'id': f'f1-{len(items)+1:03d}', 'm': K, 'k': k, 't': T[tk], 'q': q, 'src': src}
    x.update(kw); x['t0'] = x['t']; items.append(x)

# ---------------- Farmacodinamia ----------------
it('mc', 'fd', SR['choi'], 'Señale la opción correcta sobre los tipos de receptores:',
   o=['Los receptores tipo 1 son canales iónicos y un ejemplo es el muscarínico',
      'Los receptores tipo 2 son metabotrópicos y un ejemplo es el adrenérgico α',
      'Los receptores tipo 3 tienen actividad quinasa y un ejemplo es el β-adrenérgico',
      'Los receptores tipo 4 son intracelulares y un ejemplo es el glutamatérgico'],
   c=1, a='Los tipo 2 son metabotrópicos y un ejemplo es el α-adrenérgico',
   w='El muscarínico y el β-adrenérgico están acoplados a proteína G (tipo 2), no son canal iónico ni quinasa. El glutamatérgico es ionotrópico, no intracelular.')
it('mc', 'fd', SR['choi'], '¿Cuál de las siguientes opciones corresponde a la definición de agonista inverso?',
   o=['Tiene afinidad y actividad intrínseca menor a 1', 'No tiene afinidad pero sí actividad intrínseca',
      'Puede actuar como agonista o antagonista según la concentración del agonista completo',
      'Tiene afinidad y eficacia, pero ejerce el efecto opuesto', 'Puede actuar como antagonista o como agonista parcial'],
   c=3, a='Tiene afinidad y eficacia pero ejerce el efecto opuesto',
   w='Su actividad intrínseca es negativa (α = −1): reduce la actividad constitutiva del receptor. La opción del agonista parcial frente al agonista completo describe el dualismo competitivo.')
it('mc', 'fd', SR['choi'], '¿Cuál de las siguientes opciones corresponde a la definición de agonista parcial?',
   o=['Tiene afinidad y actividad intrínseca igual a 1', 'No tiene afinidad pero sí actividad intrínseca entre 0 y 1',
      'Puede actuar como agonista o antagonista según la concentración del agonista completo',
      'Tiene afinidad y actividad intrínseca menor a 1', 'No tiene afinidad ni actividad intrínseca'],
   c=3, a='Tiene afinidad y actividad intrínseca menor a 1',
   w='Ojo con la opción del dualismo competitivo: describe cómo se comporta, no la definición. Un agonista parcial no alcanza el efecto máximo aunque ocupe todos los receptores.')
it('open', 'fd', SR['choi'], 'Un fármaco A administrado por vía intravenosa aumenta el peristaltismo intestinal. Al agregar concentraciones crecientes '
   'del fármaco B, A pierde potencia y además su efecto máximo es menor que al inicio. Caracterizá a B y explicá qué pasa con la densidad de receptores '
   'tras un tratamiento prolongado con altas concentraciones de B.',
   a='B se comporta como antagonista no competitivo, o como antagonista competitivo irreversible. La clave es que no solo desplaza la curva a la derecha '
     '(pérdida de potencia) sino que además baja el Emax (pérdida de eficacia), cosa que un antagonista competitivo reversible no hace, porque ahí el agonista '
     'recupera el efecto máximo subiendo la dosis. Con un competitivo irreversible, si hay receptores de reserva, al principio solo se pierde potencia y recién '
     'con más antagonista cae la eficacia. En la curva: CE50 desplazada a la derecha y descenso progresivo del efecto máximo. '
     'Tras un tratamiento prolongado con un antagonista hay up-regulation: el receptor, al no recibir estímulo, aumenta en número y aparece supersensibilidad '
     '(con un agonista crónico pasa lo contrario, down-regulation).')
it('mc', 'fd', SR['choi'], 'Se realiza la curva de la droga A (aumenta la frecuencia cardíaca) en presencia de concentraciones crecientes de B. A bajas concentraciones de A, '
   'B suma sus efectos, pero a concentraciones altas de A, B se comporta como antagonista. ¿Qué son A y B?',
   o=['A agonista parcial y B agonista total', 'A agonista total y B antagonista competitivo irreversible',
      'A agonista total y B antagonista competitivo reversible', 'A agonista total y B agonista parcial',
      'A agonista parcial y B antagonista competitivo reversible'],
   c=3, a='A es agonista total y B agonista parcial',
   w='Es el dualismo competitivo: el agonista parcial, solo, produce efecto (suma); en presencia del agonista total compite por el receptor y, como su techo es más bajo, termina restando.')
it('mc', 'fd', SR['choi'], 'Señale la opción correcta para el pA2:',
   o=['Es la concentración del agonista que duplica el valor de la CE50', 'Es el menos logaritmo de la CE50 del agonista',
      'Es el menos logaritmo de la concentración del antagonista que duplica la CE50 del agonista',
      'Es el menos logaritmo de la CE50 del antagonista', 'Es la concentración de agonista que corresponde al doble de la del antagonista'],
   c=2, a='El menos logaritmo de la concentración de antagonista que duplica la CE50 del agonista',
   w='Es la medida de potencia de un antagonista competitivo: cuanto mayor el pA2, más potente.')
it('prob', 'fd', SR['choi'], 'Droga X: Bmax = 9,6 nmol/mg de proteína; Kd = 0,4 mM. Droga Y: Bmax = 18,2 pmol/mg de proteína; Kd = 5 µM. '
   '¿Qué se puede afirmar sobre afinidad y número de sitios de unión?',
   pi='Antes de comparar hay que llevar todo a las mismas unidades: es la trampa del ejercicio.',
   d=['X: Bmax 9,6 nmol/mg · Kd 0,4 mM', 'Y: Bmax 18,2 pmol/mg · Kd 5 µM'],
   s=[{'t': 'Unificar unidades', 'f': '1 nmol = 1000 pmol · 1 mM = 1000 µM',
       'c': 'X: Bmax = 9600 pmol/mg y Kd = 400 µM · Y: Bmax = 18,2 pmol/mg y Kd = 5 µM', 'r': 'Ahora son comparables'},
      {'t': 'Afinidad', 'e': 'La afinidad la da la Kd y es inversa: a menor Kd, mayor afinidad.',
       'c': '5 µM (Y) frente a 400 µM (X)', 'r': 'Y tiene 80 veces más afinidad'},
      {'t': 'Sitios de unión', 'e': 'El Bmax es la capacidad máxima de unión, o sea el número de sitios.',
       'c': '9600 pmol/mg (X) frente a 18,2 pmol/mg (Y)', 'r': 'X tiene muchísimos más sitios'}],
   a='La droga X tiene menos afinidad (Kd mayor) pero más sitios de unión (Bmax mayor). Como es menos afín, también es menos potente.',
   x='Un estudio de binding no dice nada sobre eficacia ni sobre efecto máximo: eso solo se ve en una curva concentración-respuesta.')
it('mc', 'fd', SR['choi'], 'Droga A: Emax = 100 %, CE50 = 1 × 10⁻⁸ M. Droga B: Emax = 10 %, CE50 = 1 × 10⁻⁶ M. ¿Qué opción es correcta?',
   o=['La droga A tiene mayor afinidad', 'La curva de B tiene mayor valor negativo en el eje X',
      'Con estos datos se hace un gráfico de Scatchard', 'La droga B tiene más sitios de unión'],
   c=0, a='La droga A tiene mayor afinidad',
   w='A tiene la CE50 cien veces menor, así que es más potente y más afín, y además con Emax 100 % es agonista total frente a B, que con 10 % es agonista parcial. '
     'El gráfico de Scatchard se arma con datos de binding (Bmax y Kd), no con curvas concentración-efecto.')
it('mc', 'fd', SR['kfp'], '¿Cuál de las siguientes características NO corresponde a los fármacos de acción específica?',
   o=['Necesitan altas concentraciones para actuar', 'Presentan antagonismo específico',
      'Presentan elevada especificidad química', 'Presentan elevada especificidad biológica', 'Un ejemplo es la acetilcolina'],
   c=0, a='Necesitan altas concentraciones para actuar',
   w='Los de acción específica actúan a concentraciones bajas, menores a 1 mM, porque se unen a un receptor. Los que precisan concentraciones altas y no tienen antagonista propio son los de acción inespecífica, como el etanol.')
it('mc', 'fd', SR['choi'], 'Definición de taquifilaxia y uno de sus mecanismos:',
   o=['Disminución rápida de la sensibilidad por dosis sucesivas separadas por intervalos cortos',
      'Disminución lenta de la sensibilidad por dosis separadas por intervalos largos',
      'Aumento rápido de la sensibilidad por dosis sucesivas', 'Pérdida de eficacia por metabolismo acelerado'],
   c=0, a='Caída rápida de la sensibilidad con dosis seguidas y próximas en el tiempo',
   w='Mecanismos: disociación lenta del agonista del receptor, cambio conformacional lento del receptor a la forma inactiva, desensibilización homóloga (fosforilación e internalización) y depleción de mediadores endógenos. '
     'Ojo con la opción que habla de depleción de sustancias exógenas: son endógenas.')
it('ms', 'fd', SR['tp1'], 'Sobre las curvas concentración-efecto, señalá lo correcto:', ojo=OJ_P,
   o=['En abscisas va la concentración en escala logarítmica', 'En ordenadas va el efecto en escala aritmética, en general como porcentaje del máximo',
      'Un antagonista competitivo desplaza la curva a la derecha sin bajar el Emax',
      'Un antagonista no competitivo baja el Emax', 'La escala logarítmica se usa para que la curva sea una recta'],
   c=[0, 1, 2, 3], a='Todas menos la última',
   w='La escala logarítmica se usa porque las concentraciones activas se reparten en varios órdenes de magnitud; la curva queda sigmoidea, no recta.')
it('open', 'fd', SR['tp1'], 'En un estudio de binding de receptores β2 del músculo liso bronquial se comparan animales control con animales tratados crónicamente '
   'con prednisona, y en otro experimento con salbutamol. ¿Qué cambia en cada gráfico y por qué?', ojo=OJ_P,
   a='El gráfico es un Scatchard: en abscisas la cantidad unida (U) y en ordenadas unido sobre libre (U/L); la intersección con la abscisa es el Bmax y la pendiente es −1/Kd. '
     'Con prednisona: los glucocorticoides aumentan la expresión y el acoplamiento del receptor β2, así que sube el Bmax y la recta se corre a la derecha, con la misma pendiente '
     '(la afinidad no cambia). Con salbutamol crónico: la exposición sostenida al agonista produce down-regulation, baja el Bmax y la recta se corre a la izquierda, también con igual pendiente. '
     'Esto explica por qué el corticoide inhalado rescata la respuesta al β2 en el asmático que usa mucho el broncodilatador.')
it('mc', 'ind', SR['choi'], 'Se define numéricamente como factor o margen de seguridad:',
   o=['DT50 / DE50', '((DL1 − DE99) / DE99) × 100', 'DE50 / DL1', 'DT50 / DT99'],
   c=1, a='((DL1 − DE99)/DE99) × 100',
   w='DT50/DE50 es el índice terapéutico, que promedia. El margen de seguridad compara los extremos: la dosis que ya mata al 1 % contra la que es efectiva en el 99 %.')
it('mc', 'ind', SR['choi'], 'Señale la opción correcta respecto al índice de seguridad:',
   o=['Relaciona la DL50 sobre la DE50', 'Relaciona la DL1 sobre la DE99',
      'Relaciona la DL1 de una droga X sobre la DE99 de la droga Y', 'Ninguna es correcta'],
   c=1, a='DL1 / DE99',
   w='DL50/DE50 es el índice terapéutico. Siempre dentro de la misma droga: comparar la dosis letal de una con la efectiva de otra no tiene sentido.')
it('mc', 'ind', SR['kfp'], 'Efecto que representa la suma de los efectos de dos sustancias usadas en combinación a dosis fijas:',
   o=['Sinérgico', 'Aditivo', 'Antagónico', 'Agonista'], c=1, a='Aditivo',
   w='Si el resultado supera la suma se habla de sinergia o potenciación; si uno reduce el efecto del otro, de antagonismo.')
it('mc', 'ind', SR['kfp'], 'Enlace químico entre el fármaco y el receptor que en general causa un efecto irreversible:',
   o=['Polar', 'Covalente', 'De hidrógeno', 'Fuerzas de Van der Waals'], c=1, a='Covalente',
   w='Es el caso de la aspirina sobre la COX y de los organofosforados sobre la acetilcolinesterasa: el efecto dura hasta que se sintetiza enzima nueva.')
it('mc', 'ind', SR['kfp'], 'Fármaco que se une a un receptor y despierta una respuesta mayor que la del agonista endógeno:',
   o=['Antagonismo', 'Superagonismo', 'Tolerancia', 'Taquifilaxia', 'Sinergismo'], c=1, a='Superagonismo')

# ---------------- RAM y farmacogenética ----------------
it('mc', 'ram', SR['choi'], 'La sequedad de boca durante un tratamiento con anticolinérgicos corresponde a un:',
   o=['Efecto tóxico', 'Efecto colateral', 'Efecto secundario', 'Reacción alérgica', 'Reacción idiosincrásica'],
   c=1, a='Efecto colateral',
   w='Es no deseado pero predecible y deriva del mismo mecanismo (bloqueo muscarínico) que el efecto buscado. Es la pareja clásica con la hipopotasemia por diuréticos de asa, que sí es un efecto secundario.')
it('mc', 'ram', SR['choi'], 'La hipopotasemia por tratamiento con diuréticos de asa corresponde a un:',
   o=['Efecto tóxico', 'Efecto secundario', 'Reacción alérgica', 'Reacción idiosincrásica'],
   c=1, a='Efecto secundario',
   w='No forma parte del mecanismo buscado (eliminar sodio y agua), sino que es una consecuencia en cadena de ese efecto.')
it('mc', 'ram', SR['choi'], '¿Cuál de las siguientes características corresponde a una reacción adversa de tipo B?',
   o=['Tienen alta incidencia', 'Requieren ajuste de dosis', 'No son previsibles', 'Dependen de la dosis', 'Tienen baja mortalidad'],
   c=2, a='No son previsibles',
   w='Las tipo B son raras, no dependen de la dosis, tienen mortalidad alta y obligan a suspender el fármaco, no a ajustarlo. Lo contrario de las tipo A.')
it('ms', 'ram', SR['choi'], 'Sobre la clasificación de las reacciones adversas, señalá lo correcto:',
   o=['Las de tipo A dependen de la dosis y son previsibles', 'Las de tipo B incluyen las alérgicas y las idiosincrásicas',
      'Las de tipo C aparecen con la administración prolongada', 'Las de tipo D incluyen teratogénesis y carcinogénesis',
      'Las de tipo A son independientes de la dosis'], c=[0, 1, 2, 3], a='Todas menos la última',
   w='Justamente la dependencia de la dosis es lo que define a las tipo A (augmented).')
it('mc', 'ram', SR['choi'], 'Respuesta anormal que se presenta en un pequeño porcentaje de pacientes, determinada genéticamente:',
   o=['Reacción tóxica', 'Idiosincrasia', 'Reacción alérgica', 'Reacción adversa', 'Efecto secundario'],
   c=1, a='Idiosincrasia',
   w='La alérgica también es rara pero siempre implica un mecanismo inmunológico y requiere exposición previa; la idiosincrásica es genética, como la hemólisis por déficit de G6PD.')
it('mc', 'ram', SR['choi'], 'Polimorfismo genético es:',
   o=['El fenotipo más frecuente en más del 1 % de la población', 'El fenotipo más raro en menos del 1 % de la población',
      'El fenotipo más raro presente en más del 1 % de la población', 'El fenotipo más frecuente en menos del 1 % de la población'],
   c=2, a='El fenotipo más raro, cuando está en más del 1 % de la población',
   w='El umbral del 1 % es lo que separa un polimorfismo de una mutación rara.')
it('mc', 'ram', SR['choi'], 'Elegí la opción que define farmacogenómica:',
   o=['Estudia la influencia de la herencia sobre la respuesta a los fármacos',
      'Estudia las bases moleculares y genéticas de las enfermedades para desarrollar nuevas vías de tratamiento',
      'Estudia las diferencias étnicas en los patrones genéticos', 'Estudia las interrelaciones entre los seres vivos'],
   c=1, a='Estudia las bases genéticas de la enfermedad para identificar nuevos blancos terapéuticos',
   w='La que estudia la influencia de la herencia sobre la respuesta individual a los fármacos es la farmacogenética. Las dos se superponen, pero en el parcial se las separa así.')
it('prob', 'ram', SR['choi'], 'El acenocumarol aumenta el tiempo de coagulación y se metaboliza por CYP2C9, que tiene tres alelos: el 1, con actividad normal, dominante, '
   'y el 2 y el 3, con mayor actividad, recesivos. Un paciente lleva una semana con 4 mg/día (dosis habitual) y los tiempos de coagulación no se modificaron. '
   '¿Qué genotipo tiene, es homocigota o heterocigota, y qué habrías hecho sabiéndolo de antemano?',
   pi='Si no hay efecto con la dosis habitual, el fármaco se está metabolizando demasiado rápido.',
   d=['Alelo 1: actividad normal, dominante', 'Alelos 2 y 3: mayor actividad, recesivos', '4 mg/día una semana sin cambios en la coagulación'],
   s=[{'t': 'Qué fenotipo tiene', 'e': 'Sin respuesta a dosis plenas, el paciente es metabolizador ultrarrápido: destruye el fármaco antes de alcanzar concentraciones efectivas.',
       'r': 'Fenotipo ultrarrápido'},
      {'t': 'Qué genotipo lo explica', 'e': 'Como los alelos de alta actividad son recesivos, para expresarse no puede haber ningún alelo 1.',
       'r': 'Homocigota 2/2 o 3/3, o heterocigota compuesta 2/3. No puede ser 1/2 ni 1/3, porque el alelo 1 es dominante e impondría actividad normal'},
      {'t': 'Conducta', 'e': 'Conociendo el genotipo antes de empezar.',
       'r': 'Arrancar con dosis mayor que la habitual, controlar el RIN más seguido y ajustar por respuesta; o elegir un anticoagulante que no dependa del CYP2C9'}],
   a='Es metabolizador ultrarrápido: homocigota 2/2 o 3/3, o heterocigota compuesta 2/3 (nunca con un alelo 1, que es dominante y da actividad normal). '
     'Sabiéndolo de antemano se empieza con dosis más alta, con controles de RIN más frecuentes.',
   x='El metabolismo es de fase I, hidroxilación por citocromo P450: agrega un hidroxilo, vuelve a la molécula más polar y facilita la conjugación y la eliminación renal o biliar.')
it('open', 'ram', SR['ram'], 'Definí reacción adversa a medicamentos y explicá qué se considera un efecto adverso serio.', ojo=OJ_P,
   a='Reacción adversa es toda respuesta nociva y no intencionada que aparece con las dosis usadas en el ser humano para profilaxis, diagnóstico o tratamiento. '
     'Es seria cuando causa la muerte, pone en riesgo la vida, obliga a hospitalizar o prolonga la internación, produce incapacidad persistente o significativa, o causa una anomalía congénita. '
     'Ojo: serio no es lo mismo que grave en intensidad; lo que define lo serio es la consecuencia, no cuánto molesta.')
it('open', 'ram', SR['ram'], '¿Cuál es el concepto de tolerancia y en qué se diferencia de la taquifilaxia?', ojo=OJ_P,
   a='Tolerancia es la necesidad de dosis cada vez mayores para obtener el mismo efecto, y se instala lentamente con el uso crónico (por down-regulation de receptores, '
     'inducción enzimática o adaptación fisiológica). La taquifilaxia es la caída rápida de la respuesta cuando se repiten dosis separadas por intervalos cortos, '
     'y se explica por desensibilización aguda del receptor o por depleción de mediadores endógenos. La diferencia está en la velocidad y en el mecanismo: '
     'la taquifilaxia aparece en minutos u horas y se recupera con el descanso entre dosis.')

json.dump({'items': items}, open('f1_items_a.json', 'w'), ensure_ascii=False)
print(len(items), 'items parte A')
