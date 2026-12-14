# -*- coding: utf-8 -*-
# Electiva I (materia extra) — Comportamiento organizacional
# Fuente: «Segundo Parcial domiciliario 2022 - Tema 2.docx» de la carpeta «Electiva I» del Drive,
# resuelto por el Equipo 2 sobre los capítulos 12 y 17 de Robbins y Judge, «Comportamiento organizacional» (13.ª ed.).
import json
K = 'elec1'
T = {
 'cult': 'Cultura organizacional (caso Wegmans)',
 'car': 'Liderazgo: teorías basadas en las características',
 'cm': 'Teoría del camino-meta',
 'tran': 'De colega a supervisor: la transición',
}
teoria = [
 {'t': T['cult'], 'tit': 'Cultura fuerte y cómo se mantiene', 'tb': [], 'p': [
  'Una cultura organizacional es fuerte cuando los valores nucleares se sostienen con intensidad y se comparten ampliamente, de modo que orientan el comportamiento sin necesidad de reglas escritas. El caso de Wegmans, una cadena de supermercados que aparece año tras año en la cima del ranking de mejores compañías para trabajar, es el ejemplo del capítulo: una cultura que trascendió muchos años y se mantuvo.',
  'La empresa mantiene sus valores nucleares de dos maneras: contratando gente apasionada por la industria de la comida y asignando a cada tienda nueva una parte de empleados ya existentes, que llevan consigo la cultura.',
  'Las ventajas de esa política, según la resolución del equipo: se mantiene la cultura de trabajo en equipo y no la de sobresalir individualmente; se da crédito por los trabajos bien hechos; los empleados con experiencia transmiten conocimientos y valores a los nuevos; se genera una cultura donde se trabaja por gusto y no por obligación; hay facilidad de crecimiento académico y personal a través de becas; y aunque haya rotación de personal, en todas las sedes se maneja el mismo ambiente laboral.',
  'Las desventajas: no se puede contratar a cualquiera, porque se seleccionan perfiles específicos; al no poderse modificar la cultura se pierde el desarrollo de ideas nuevas; y el crecimiento de la empresa es lento y meticuloso.',
  'La fuerza principal de la cultura de Wegmans es el amor por el trabajo: la empresa da beneficios y un ambiente que hacen que los empleados trabajen con dedicación y deseen superarse. Las historias y los rituales cumplen un papel central en mantenerla, porque son el vehículo por el que esa cultura dominante se transmite a los que entran, seleccionados justamente por su actitud hacia los intereses de la empresa.']},
 {'t': T['car'], 'tit': 'Los cinco grandes y el liderazgo', 'tb': [], 'p': [
  'Las teorías basadas en las características del liderazgo diferencian a quienes son líderes de quienes no lo son a partir de cualidades y rasgos personales. El marco que usa el capítulo es el modelo de los cinco grandes.',
  'Extroversión: captura el nivel de confort con las relaciones. Los extrovertidos tienden a ser gregarios, asertivos y sociables; los introvertidos, reservados, tímidos y callados.',
  'Adaptabilidad: la propensión de un individuo a aceptar los puntos de vista de otros. Las personas muy adaptables son cooperativas, cálidas y confiables.',
  'Meticulosidad: es una medida de la confiabilidad. Una persona muy meticulosa es responsable, organizada, confiable y persistente; quienes puntúan bajo se distraen con facilidad y son desorganizados.',
  'Estabilidad emocional, que suele denotarse por su inversa, la neurosis: describe la aptitud para manejar la tensión. Las calificaciones muy negativas corresponden a personas nerviosas y ansiosas.',
  'Apertura a las experiencias: aborda el rango y la fascinación de alguien con lo nuevo. Las personas muy abiertas son creativas, curiosas y con sensibilidad artística; en el otro extremo están las convencionales.',
  'Sobre esa base se clasificó el liderazgo. La extroversión es el rasgo más importante de los líderes eficaces, aunque se relaciona con más intensidad con el surgimiento de un líder que con su eficacia. La conclusión del capítulo es que a partir de los cinco grandes puede predecirse el tipo de liderazgo, y que esas características son los mejores indicadores para distinguir entre líderes eficaces e ineficaces.']},
 {'t': T['cm'], 'tit': 'La teoría del camino-meta', 'tb': [], 'p': [
  'Es una de las teorías de liderazgo basadas en la contingencia: el líder ayuda a sus seguidores a alcanzar sus metas despejando el camino, y el comportamiento que le conviene adoptar depende de la situación.',
  'Propone cuatro comportamientos posibles. El líder directivo hace saber a sus seguidores lo que se espera de ellos, programa el trabajo y da guías específicas sobre cómo cumplir las tareas; genera mayor satisfacción cuando las tareas son ambiguas. El líder apoyador es amistoso y se preocupa por las necesidades de su equipo, y da mejor desempeño y satisfacción cuando las tareas ya están estructuradas.',
  'El líder participativo consulta con sus seguidores y usa sus sugerencias antes de decidir: los empleados con locus de control interno estarán más satisfechos con este estilo. El líder orientado al logro fija metas difíciles y espera el máximo nivel de desempeño, con lo que aumenta la expectativa de los empleados de que el esfuerzo conduce a un buen resultado.',
  'La teoría propone dos clases de variables de contingencia que moderan la relación entre liderazgo, comportamiento y resultado: las que están en el ambiente, fuera del control del empleado, y las características personales del empleado. Los factores ambientales determinan qué comportamiento del líder se necesita como complemento para maximizar los resultados, y las características personales determinan cómo se interpretan tanto el ambiente como el comportamiento del líder.']},
 {'t': T['tran'], 'tit': 'El paso de colega a supervisor', 'tb': [], 'p': [
  'El caso presenta a Cheryl Kahn, Rob Carstons y Linda McGee, tres personas ascendidas a puestos de dirección dentro de sus propias organizaciones, que encontraron que la transición era un reto.',
  'Por qué muchos nuevos gerentes fracasan al elegir el estilo de liderazgo correcto: en las promociones dentro de un equipo suele faltar acompañamiento o capacitación de la empresa que haga del cambio un camino paulatino, tanto para el nuevo gerente como para el equipo. Además, el nuevo gerente tiene que acompañar, guiar y dirigir a personas que antes eran sus colegas y con las que compartía desde otra perspectiva: antes era responsable solo de su propio trabajo y ahora lo es del de otros.',
  'Qué dice esto sobre la capacitación para ser líder: las empresas tienen empleados que son o pueden ser líderes, y es clave que reciban capacitación para mejorar esas habilidades antes de tener que liderar equipos, en vez de descubrir los problemas sobre la marcha.',
  'Qué teoría ayuda en la transición: ninguna se dirige específicamente a líderes en transición, pero la del camino-meta se adapta bien, porque permite al nuevo líder elegir entre cuatro comportamientos según lo que la situación y su equipo necesiten.',
  'Sobre si es más fácil ascender internamente o llegar de afuera: en los dos casos es un reto. Conocer de antes a las personas con las que se va a trabajar puede ser una ventaja, pero también carga con la historia previa de la relación. La conclusión del equipo es que el liderazgo no es para todos y sería un error suponer que cualquiera tiene la capacidad de ser un buen líder: las cualidades personales importan.']},
]
SR = '«Segundo Parcial domiciliario 2022 – Tema 2» de la carpeta «Electiva I» del Drive, resuelto por el Equipo 2 sobre Robbins y Judge, «Comportamiento organizacional» (13.ª ed.), capítulos 12 y 17'
OJE = 'Enunciado del 2.º parcial domiciliario 2022 (Tema 2). La respuesta que figura es la que entregó el Equipo 2, no una clave de la cátedra.'
OJ = 'No salió de un parcial: es una pregunta de práctica que armó Claude con el material de ese trabajo.'
items = []
def it(k, tk, q, ex=None, **kw):
    x = {'id': f'e1-{len(items)+1:03d}', 'm': K, 'k': k, 't': T[tk], 'q': q, 'src': SR, 'ojo': OJE if ex else OJ}
    x.update(kw); x['t0'] = x['t']; items.append(x)

it('open', 'cult', '¿Diría que la cultura en Wegmans es fuerte o débil? ¿Por qué? ¿Cómo es probable que la fuerza de esa cultura afecte a sus empleados, en particular a las nuevas contrataciones?', ex=1,
   a='Muy fuerte: trascendió muchos años y se mantuvo, al punto de ubicar a la empresa entre las compañías donde todos quieren trabajar. '
     'Sobre los empleados eso actúa en dos sentidos: los que ya están comparten valores nucleares que orientan su conducta sin necesidad de reglas escritas, y los que entran reciben esa cultura ya formada. '
     'Para las nuevas contrataciones eso tiene una cara favorable, porque encuentran un marco claro y gente con experiencia que les transmite los valores, y una exigente, porque se espera que se adapten a una cultura que no van a poder modificar.')
it('open', 'cult', 'Wegmans mantiene sus valores culturales nucleares contratando gente apasionada por la industria de la comida y asignando a las tiendas nuevas una parte de empleados ya existentes. ¿Cuáles son las ventajas y las desventajas?', ex=1,
   a='Ventajas: se mantiene la cultura de trabajo en equipo y no la de sobresalir individualmente; se da crédito por los trabajos bien hechos; los empleados con experiencia transmiten conocimientos y valores a los nuevos; se genera una cultura donde se trabaja por gusto y no por obligación; hay crecimiento académico y personal a través de becas; y aunque haya rotación, el ambiente laboral es el mismo en todas las sedes, lo que evita caídas de rendimiento. '
     'Desventajas: no se puede contratar a cualquiera, porque hacen falta perfiles específicos; al no poder modificarse la cultura se pierde el desarrollo de ideas nuevas; y el crecimiento de la empresa resulta lento y meticuloso.')
it('open', 'cult', '¿Cuál es la fuerza principal de la cultura de Wegmans y cómo ha sido posible mantenerla? ¿Qué papel juegan las historias y los rituales?', ex=1,
   a='La fuerza principal es el amor por el trabajo: la empresa da beneficios y un ambiente que logran que los empleados trabajen con dedicación y con deseo de superarse cada día. '
     'Se mantiene seleccionando a los nuevos empleados por su actitud hacia los intereses de la empresa y mezclándolos con personal con experiencia. '
     'Las historias y los rituales son el vehículo concreto de esa transmisión: no es un manual lo que enseña la cultura, sino los relatos sobre cómo se hicieron las cosas y las prácticas repetidas que los nuevos ven y adoptan.')
it('mc', 'cult', '¿Qué define a una cultura organizacional fuerte?',
   o=['Que los valores nucleares se sostienen con intensidad y se comparten ampliamente',
      'Que la empresa tiene un reglamento interno extenso', 'Que hay poca rotación de personal',
      'Que la empresa es grande'], c=0, a='Valores nucleares intensos y compartidos')
it('ms', 'cult', 'Según la resolución del caso, ¿cuáles son desventajas de la política cultural de Wegmans?',
   o=['No se puede contratar a cualquier persona: se buscan perfiles específicos',
      'Al no modificarse la cultura se pierde el desarrollo de ideas nuevas',
      'El crecimiento de la empresa es lento y meticuloso',
      'El ambiente laboral varía mucho de una sede a otra'], c=[0, 1, 2], a='Las tres primeras',
   w='Lo último es justamente una ventaja: aunque haya rotación, en todas las sedes se maneja el mismo ambiente laboral.')
it('open', 'tran', 'Muchos nuevos gerentes fracasan al seleccionar el estilo de liderazgo correcto cuando pasan a la administración. ¿Por qué piensa que ocurre esto?', ex=1,
   a='Por dos motivos que el trabajo señala. Primero, porque en las promociones internas suele faltar acompañamiento o capacitación de la empresa que haga del cambio un camino paulatino, tanto para el nuevo gerente como para el equipo. '
     'Segundo, por la naturaleza misma del cambio: el nuevo gerente pasa a acompañar, guiar y dirigir a personas que hasta ayer eran sus colegas, con las que compartía desde otra perspectiva, y pasa de ser responsable solo de su propio trabajo a ser responsable del de otros.')
it('open', 'car', 'Explicá el modelo de los cinco grandes y su relación con el liderazgo.', ex=1,
   a='Extroversión: el nivel de confort con las relaciones; los extrovertidos son gregarios, asertivos y sociables, los introvertidos reservados, tímidos y callados. '
     'Adaptabilidad: la propensión a aceptar los puntos de vista de otros; los muy adaptables son cooperativos, cálidos y confiables. '
     'Meticulosidad: una medida de la confiabilidad; el muy meticuloso es responsable, organizado, confiable y persistente. '
     'Estabilidad emocional, que suele denotarse por su inversa, la neurosis: la aptitud para manejar la tensión. '
     'Apertura a las experiencias: el rango y la fascinación con lo nuevo; los muy abiertos son creativos, curiosos y con sensibilidad artística. '
     'En cuanto al liderazgo, la extroversión es el rasgo más importante de los líderes eficaces, aunque se relaciona con más intensidad con el surgimiento de un líder que con su eficacia. '
     'La conclusión es que a partir de los cinco grandes puede predecirse el tipo de liderazgo, y que son los mejores indicadores para distinguir entre líderes eficaces e ineficaces.')
it('mc', 'car', 'Según el capítulo, ¿cuál es el rasgo más importante de los líderes eficaces?',
   o=['La extroversión', 'La meticulosidad', 'La adaptabilidad', 'La apertura a las experiencias'],
   c=0, a='La extroversión',
   w='Con un matiz importante: se relaciona con mayor intensidad con el surgimiento de un líder que con su eficacia. Que alguien aparezca como líder no garantiza que lo sea bien.')
it('mc', 'car', '¿Cuál de los cinco grandes es "una medida de la confiabilidad"?',
   o=['Meticulosidad', 'Adaptabilidad', 'Estabilidad emocional', 'Extroversión'], c=0, a='Meticulosidad',
   w='Una persona muy meticulosa es responsable, organizada, confiable y persistente; quienes puntúan bajo se distraen con facilidad y son desorganizados.')
it('mc', 'car', 'La estabilidad emocional suele denotarse por su inversa. ¿Cuál es?',
   o=['La neurosis', 'La introversión', 'La rigidez', 'La baja adaptabilidad'], c=0, a='La neurosis',
   w='Describe la aptitud para manejar la tensión: las calificaciones muy negativas corresponden a personas nerviosas y ansiosas.')
it('mc', 'car', 'La propensión de un individuo a aceptar los puntos de vista de otros es:',
   o=['Adaptabilidad', 'Apertura a las experiencias', 'Extroversión', 'Meticulosidad'],
   c=0, a='Adaptabilidad')
it('open', 'cm', '¿Cuáles teorías del liderazgo ayudarían a los nuevos líderes en su transición?', ex=1,
   a='Ninguna de las teorías de liderazgo se dirige específicamente a líderes en transición, pero la situación puede adecuarse a la teoría del camino-meta, dentro de las teorías basadas en la contingencia. '
     'Sirve porque le ofrece al nuevo líder cuatro comportamientos entre los que elegir según lo que pidan la tarea y su equipo: directivo, apoyador, participativo y orientado al logro. '
     'Como la teoría contempla variables de contingencia ambientales y personales, le da al que recién asume un criterio para decidir qué estilo adoptar con cada persona y cada tarea, en vez de aplicar uno solo a todo.')
it('ms', 'cm', '¿Cuáles son los cuatro comportamientos del líder en la teoría del camino-meta?',
   o=['Líder directivo', 'Líder apoyador', 'Líder participativo', 'Líder orientado al logro',
      'Líder transaccional'], c=[0, 1, 2, 3], a='Los cuatro primeros')
it('mc', 'cm', 'El líder directivo genera mayor satisfacción cuando:',
   o=['Las tareas son ambiguas', 'Las tareas ya están estructuradas',
      'El empleado tiene locus de control interno', 'Las metas son muy difíciles'],
   c=0, a='Cuando las tareas son ambiguas',
   w='El líder apoyador, en cambio, da mejor desempeño y satisfacción cuando las tareas ya están estructuradas: lo que la situación no aporta, lo aporta el líder.')
it('mc', 'cm', '¿Con qué estilo estarán más satisfechos los empleados con locus de control interno?',
   o=['El líder participativo', 'El líder directivo', 'El líder orientado al logro', 'El líder apoyador'],
   c=0, a='El participativo',
   w='Porque consulta con sus seguidores y usa sus sugerencias antes de tomar una decisión, lo que encaja con quien siente que controla sus propios resultados.')
it('mc', 'cm', 'El líder orientado al logro fija metas difíciles. ¿Qué efecto busca?',
   o=['Incrementar las expectativas de los empleados de que el esfuerzo conducirá a un buen desempeño',
      'Reducir la ambigüedad de la tarea', 'Mejorar el clima interpersonal',
      'Delegar la decisión en el equipo'], c=0, a='Elevar la expectativa esfuerzo-desempeño')
it('ms', 'cm', '¿Qué dos clases de variables de contingencia propone la teoría del camino-meta?',
   o=['Las que están en el ambiente, fuera del control del empleado',
      'Las características personales del empleado', 'El tamaño de la organización',
      'El nivel salarial'], c=[0, 1], a='Ambientales y personales',
   w='Los factores ambientales determinan qué comportamiento del líder se necesita como complemento para maximizar los resultados; las características personales determinan cómo se interpretan tanto el ambiente como el comportamiento del líder.')
it('open', 'tran', '¿Piensa usted que es más fácil o más difícil ascender internamente a una posición formal de liderazgo que llegar como externo? Explique su respuesta.', ex=1,
   a='En los dos casos ocupar un puesto gerencial es un reto. A favor del ascenso interno está el conocimiento previo de las personas con las que se va a trabajar, lo que ahorra tiempo de adaptación; en contra, que hay que reconfigurar relaciones que ya existían como pares, y eso es justamente lo que complica la transición de colega a supervisor. '
     'La conclusión del equipo es que el liderazgo no es para todos y que sería un error suponer que cualquiera tiene la capacidad de ser un buen líder: las cualidades y características personales importan, y por eso la capacitación previa es clave en cualquiera de los dos caminos.')
it('mc', 'tran', 'Según la resolución, ¿qué les falta a muchas promociones internas para que la transición funcione?',
   o=['Acompañamiento o capacitación de la empresa que haga del cambio un camino paulatino',
      'Un aumento de sueldo', 'Un cambio de sede', 'Más personal a cargo'],
   c=0, a='Acompañamiento y capacitación')
it('vf', 'tran', 'Según el trabajo, existe una teoría del liderazgo dirigida específicamente a los líderes en transición.',
   c=False, a='Falso',
   w='Ninguna se dirige específicamente a ese caso; lo que hace el trabajo es adecuar la situación a la teoría del camino-meta.')

data = {'key': K, 'items': items, 'teoria': teoria, 'exams': [], 'lessons': {}}
json.dump(data, open(f'site/data/{K}.json', 'w'), ensure_ascii=False)
b = json.load(open('site/bank.json'))
b['materias'] = [m for m in b['materias'] if m['key'] != K]
b['materias'].append({'key': K, 'nombre': 'Electiva I (Comportamiento organizacional)', 'corto': 'Electiva I',
                      'color': '#455a64', 'n': len(items), 'nt': len(teoria)})
for x in b.get('otras', []):
    if x['nombre'].startswith('Electiva'): x['key'] = K
json.dump(b, open('site/bank.json', 'w'), ensure_ascii=False)
p = json.load(open('site/pref.json')); p['e1-'] = K; json.dump(p, open('site/pref.json', 'w'), ensure_ascii=False)
print(len(items), 'items ·', len(teoria), 'temas')
