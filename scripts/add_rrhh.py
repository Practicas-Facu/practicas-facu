# -*- coding: utf-8 -*-
# Amplía Electiva II · RRHH con los TP resueltos de la carpeta «Electiva 2 - RRHH» del Drive
# (clases 1, 2, 3, 8, 11 y 13, resueltas por Darío Luciano Di Gregorio).
import json
K = 'rrhh'
d = json.load(open(f'site/data/{K}.json'))
T = {
 'ev': 'Evolución histórica del trabajo',
 'div': 'División del trabajo y fordismo',
 'org': 'Organigramas',
 'pp': 'Perfil de puesto',
 'e360': 'Evaluación de desempeño 360 grados',
 'cap': 'Capacitación y desarrollo',
}
SR = 'Trabajos prácticos de la carpeta «Electiva 2 - RRHH» del Drive, resueltos por Darío Luciano Di Gregorio (clases 1, 2, 3, 8, 11 y 13)'
OJ = 'Sale de los TP de la materia. Las consignas son de la cátedra; las respuestas que figuran en los archivos las escribió un alumno, no son una clave oficial.'

d['teoria'] += [
 {'t': T['ev'], 'tit': 'Cómo fue cambiando el trabajo', 'tb': [], 'p': [
  'La evolución del trabajo a lo largo de la historia se refleja también en el trabajo en Argentina: el uso de herramientas en el paleolítico, la división del trabajo en el neolítico, la implantación de las fábricas en la revolución industrial y la producción en masa dentro de una sociedad de consumo en el capitalismo.',
  'Todos esos hitos son, en mayor o menor medida, marcadores de las mejoras —o no— de las condiciones de trabajo y de la maximización del trabajo dentro de una población en desarrollo. El punto crítico es que en ciertos casos, para aumentar el desarrollo, se descuidan las condiciones del trabajador: el ejemplo clásico es la revolución industrial, con sus pésimas condiciones de vivienda y de trato.',
  'Una conclusión del TP que vale la pena retener: no se puede analizar el trabajo de un país como un todo, porque cada sector tiene su funcionamiento y sus peculiaridades. Una industria se maneja con un modelo más burocrático, con concepción mecánica de la organización de la dirección, la producción y el trabajo; un estudio creativo, en cambio, se apoya en una estructura mucho menos rígida que busca resultados mediante el trabajo por objetivos.']},
 {'t': T['div'], 'tit': 'División del trabajo', 'tb': [], 'p': [
  'La división del trabajo es la fragmentación o descomposición de una actividad productiva en sus tareas más elementales y su reparto entre distintas personas, según su fuerza física, habilidad y conocimientos. Eso permite el desarrollo de la especialización y, con ella, el aumento de la producción y la productividad.',
  'El concepto surge en la prehistoria, cuando el ser humano aprendió que agrupándose y cooperando tenía más probabilidades de sobrevivir: la división inicial fue por sexo, edad y características físicas, es decir de carácter natural. La evolución histórica mantuvo esa división y la fue profundizando: lo que antes hacía un herrero, hoy lo hace una fábrica entera.',
  'Fortalezas: aumenta la calidad del trabajo, mejora la asignación de recursos, disminuyen los tiempos, permite centrarse en un solo objetivo, genera mayor conocimiento e información, facilita el control y la supervisión, y a nivel personal facilita el desarrollo y estimula el compromiso.',
  'Debilidades: la compartimentación puede generar incompatibilidades, la responsabilidad puede quedar mal dividida, se consume tiempo en reuniones de organización y actualización, y hay que dividir recursos.',
  'El fordismo es una de las teorías de la división del trabajo; las otras que menciona el TP son el taylorismo, la teoría clásica de la organización de Fayol, la teoría de transición de Parker y la escuela de relaciones humanas.',
  'Rasgos del fordismo: aumento de la división del trabajo; profundización del control de los tiempos productivos del obrero, vinculando tiempo y ejecución; reducción de costos y aumento de la circulación de la mercancía; producción en serie; tareas más sencillas por operario, lo que disminuye el error; invención de nuevas máquinas; y políticas de acuerdo entre obreros organizados y el capitalista.',
  'La lógica económica del fordismo: al aumentar las fases de producción y estandarizarla para producir en serie se reduce el precio de costo, y eso, unido al aumento de ventas, aumenta el beneficio. El otro pilar es el salario que Ford pagaba a sus trabajadores: no solo los motivaba y aumentaba la productividad, sino que además hacía que ellos mismos pudieran comprar el producto, con lo que se expandía el mercado.']},
 {'t': T['org'], 'tit': 'Organigramas horizontales', 'tb': [], 'p': [
  'Los organigramas horizontales despliegan las unidades de izquierda a derecha y colocan al titular en el extremo izquierdo. Los niveles jerárquicos se ordenan en forma de columnas y las relaciones entre las unidades se ordenan por líneas dispuestas horizontalmente.',
  'Es la misma información jerárquica que un organigrama vertical, con otra disposición gráfica: el eje de la jerarquía pasa de arriba-abajo a izquierda-derecha. Suele leerse como una estructura menos imponente, porque el titular no queda «encima» sino al principio.',
  'La consigna del TP de la cátedra pedía armar un organigrama horizontal con funciones inventadas o reales, respetando un proceso jerárquico correcto de una organización; el alumno lo resolvió con un organigrama de la industria farmacéutica.']},
 {'t': T['pp'], 'tit': 'El perfil de puesto', 'tb': [], 'p': [
  'Un perfil de puesto describe qué hace el puesto y qué tiene que reunir quien lo ocupe. Los bloques que usa el TP son: identificación del puesto y departamento, características personales, tareas y responsabilidades, nivel de instrucción, idiomas, conocimientos informáticos, competencias requeridas y experiencia en puestos similares.',
  'El ejemplo desarrollado es Analista de Control de Calidad en un laboratorio. Sus tareas: análisis de materias primas y producto terminado, control de procesos en el área de producción, verificación del correcto funcionamiento de los equipos, eliminación de residuos, cumplimiento del orden y la limpieza del lugar de trabajo, evaluación de resultados con toma de decisiones directas sobre el departamento de producción y elaboración de reportes.',
  'Requisitos: formación universitaria en Farmacia, Bioquímica o Licenciatura en Química; inglés avanzado, porque se recurre a bibliografía en ese idioma; nivel intermedio de informática con fuertes conocimientos de Excel para armar las fórmulas de los reportes.',
  'Competencias: dinamismo, capacidad de trabajo en equipo, organización, capacidad de análisis de datos y reportes, habilidad para tomar decisiones y capacidad de adaptación.',
  'Por qué se pide experiencia: el puesto está relacionado directamente con producción mientras está en funcionamiento, así que la verificación del estado de los productos tiene que hacerse en los tiempos solicitados para evitar problemas que lleguen al producto final. Y como no siempre se elaboran los mismos productos, la capacidad de adaptación es un eje fundamental: cada producto exige conocimientos y organización distintos.',
  'Un detalle que la cátedra marca: en las características personales, el estado civil y el sexo se consignan como indistintos. Pedir un sexo o un estado civil determinado sería discriminatorio y no tiene relación con el desempeño del puesto.']},
 {'t': T['e360'], 'tit': 'Evaluación de desempeño 360 grados', 'tb': [], 'p': [
  'La evaluación de 360 grados, también llamada evaluación integral, busca dar al empleado la perspectiva más completa posible de su desempeño obteniendo aportes desde todos los ángulos: supervisores, compañeros, subordinados y clientes internos. Sus tres usos principales son medir el desempeño del personal, medir las competencias o conductas y diseñar programas de desarrollo.',
  'En sus inicios se aplicaba solo con fines de desarrollo; hoy se usa además para medir desempeño y competencias y para otras aplicaciones administrativas, como parte de la compensación dinámica.',
  'Su finalidad es dar retroalimentación al colaborador para mejorar su desempeño y su comportamiento de manera más objetiva, al contar con puntos de vista y perspectivas distintas. Es importante incluir una autoevaluación, porque permite a la persona una introspección y visualización de su propio desempeño: con la perspectiva propia más la del resto se mantiene el equilibrio y la mayor objetividad posible.',
  'Ventajas: fiabilidad, porque la información viene de varias perspectivas; calidad de la información, porque proviene de personas directamente relacionadas con el empleado; reducción de prejuicios, ya que con una o dos fuentes la información puede estar sesgada; mejor aceptación, porque el feedback anónimo se encaja mejor cuando viene de varios; trabajo en equipo, porque el mayor conocimiento fomenta la cohesión; desarrollo del empleado, que conoce sus aspectos de mejora; y transparencia, porque dar voz a más personas transmite que a la empresa le interesa escuchar.',
  'Dificultades: es un sistema más complejo, hay que formular las preguntas adecuadas y lograr que la gente responda sin temor; la sinceridad puede verse comprometida, porque aun con cuestionarios anónimos puede haber conflicto moral; el feedback negativo puede ser difícil de digerir; muchas veces falta acción, es decir se obtiene la información y no se hace nada con ella; es largo y costoso, muy burocrático; requiere formación para hacerlo con eficacia; y exige cuidar la selección de evaluadores, que debe ser equilibrada e imparcial para evitar el efecto halo, por el que los evaluadores tienden a elevar su percepción del rendimiento. El cuestionario debe ser corto pero detallado, incidiendo en los aspectos positivos sin dejar de lado los negativos.']},
 {'t': T['cap'], 'tit': 'Capacitación y desarrollo en el laboratorio', 'tb': [], 'p': [
  'La premisa de partida es contar con personal con educación profesional adecuada al puesto a ocupar; a partir de ese recurso humano se logra el perfeccionamiento profesional y una capacitación acorde a la función. El objetivo es la idoneidad en las tareas, la actualización continua de conocimientos, el aprovechamiento de recursos y el máximo nivel de calidad de los productos elaborados.',
  'Hay tres tipos de capacitación. Inicial: inmediatamente después de la incorporación del personal. Continua: según el cronograma anual de capacitación de cada sector; la capacitación ocasional es parte de la continua pero no está en el programa anual, y se hace cada vez que el responsable del departamento lo considera adecuado. Externa: a criterio de cada responsable de departamento y con aprobación de la Gerencia.',
  'La capacitación inicial incluye el reglamento de la empresa, la filosofía de trabajo bajo normas de Buenas Prácticas de Manufactura, las actividades inherentes al puesto, el conocimiento de los equipos, la metodología de las distintas actividades, las normativas y el manejo de documentación interna. Se complementa con conceptos de higiene y vestimenta, procedimientos de evaluación, normas de seguridad y lectura de Procedimientos Normalizados de Trabajo (PNT) con su correspondiente evaluación. Los jefes y supervisores realizan además un período de supervisión del personal involucrado.',
  'La capacitación continua comprende temas más específicos: conceptos teóricos de los procesos de fabricación o de control de calidad, higiene y seguridad. La divulgación de nuevos PNT permite su lectura y posterior evaluación.',
  'La capacitación externa la realizan organismos, instituciones y asociaciones con planes puntuales en forma de cursos y seminarios.',
  'Documentación y registro: hace falta material didáctico para la capacitación inicial y las puntuales; al finalizar una capacitación del cronograma anual se hace una evaluación escrita de los conocimientos adquiridos, para verificar el grado de incorporación; y se registran tanto la lectura de los PNT como las evaluaciones.',
  'El retorno: una correcta capacitación genera retroalimentación positiva a través de evaluaciones y encuestas al personal capacitado. Una buena elección de los temas disminuye el presupuesto asociado y genera ganancias a nivel de recurso humano, y las devoluciones constantes permiten a los supervisores desarrollar mejores métodos para las próximas capacitaciones.']},
]

items = d['items']
def it(k, t, q, **kw):
    x = {'id': f'rh-{len(items)+1:03d}', 'm': K, 'k': k, 't': t, 'q': q, 'src': SR, 'ojo': OJ}
    x.update(kw); x['t0'] = x['t']; items.append(x)

it('open', T['div'], 'Contá con tus propias palabras, en no más de 6 renglones, cómo surge el concepto de división del trabajo, indicando su evolución histórica.',
   a='Surge en la prehistoria, cuando el ser humano aprendió que agrupándose y cooperando tenía más probabilidades de sobrevivir: ahí nace la civilización y, con ella, un primer reparto de tareas por sexo, edad y características físicas, '
     'es decir de carácter natural. La evolución histórica mantuvo esa división y la fue profundizando con la especialización y la tecnología, hasta el punto de que lo que antes hacía íntegramente un herrero hoy lo hace una fábrica completa con decenas de puestos distintos.')
it('ms', T['div'], 'Señalá las fortalezas de la división del trabajo en una organización:',
   o=['Aumenta la calidad del trabajo', 'Disminuyen los tiempos', 'Facilita el control y la supervisión',
      'Permite centrarse en un solo objetivo y genera mayor conocimiento',
      'Elimina la necesidad de coordinación'], c=[0, 1, 2, 3], a='Todas menos la última',
   w='Justamente al revés: una de las debilidades es el tiempo que hay que dedicar a reuniones de organización y actualización.')
it('ms', T['div'], 'Señalá las debilidades de la división del trabajo:',
   o=['La compartimentación puede generar incompatibilidades', 'La responsabilidad puede quedar mal dividida',
      'Consume tiempo en reuniones de organización y actualización', 'Obliga a dividir recursos',
      'Reduce la productividad'], c=[0, 1, 2, 3], a='Todas menos la última',
   w='La productividad sube: ese es el motivo por el que se divide el trabajo.')
it('mc', T['div'], '¿Cómo define el TP la división del trabajo?',
   o=['La fragmentación de una actividad productiva en sus tareas más elementales y su reparto entre distintas personas según su fuerza física, habilidad y conocimientos',
      'La contratación de personal especializado', 'La separación entre patrones y obreros',
      'El reparto de las ganancias entre los trabajadores'], c=0, a='Fragmentar la actividad y repartir las tareas')
it('ms', T['div'], '¿Cuáles son rasgos del fordismo?',
   o=['Producción en serie', 'Profundización del control de los tiempos productivos del obrero',
      'Trabajos más sencillos por operario, lo que disminuye el error',
      'Políticas de acuerdo entre obreros organizados y el capitalista',
      'Trabajo artesanal por encargo'], c=[0, 1, 2, 3], a='Todas menos la última')
it('open', T['div'], '¿Por qué el salario que Ford pagaba a sus trabajadores es considerado un pilar del fordismo y no solo una política de personal?',
   a='Porque cumple dos funciones a la vez. Hacia adentro motiva al trabajador y aumenta la productividad. Hacia afuera convierte al propio obrero en consumidor: con ese salario puede comprar el producto que fabrica, '
     'y eso expande el mercado. Combinado con la estandarización y la producción en serie, que reducen el precio de costo, el resultado es más ventas y más beneficio. '
     'Por eso el fordismo se describe como una estrategia de expansión del mercado y no solamente como una forma de organizar la planta.')
it('ms', T['div'], 'Además del fordismo, ¿qué otras teorías de la división del trabajo menciona el TP?',
   o=['El taylorismo', 'La teoría clásica de la organización de Fayol', 'La teoría de transición de Parker',
      'La escuela de relaciones humanas', 'La teoría de las restricciones'], c=[0, 1, 2, 3], a='Las cuatro primeras')
it('mc', T['org'], '¿Cómo se despliega un organigrama horizontal?',
   o=['Las unidades van de izquierda a derecha, con el titular en el extremo izquierdo y los niveles jerárquicos ordenados en columnas',
      'De arriba hacia abajo, con el titular arriba', 'En círculos concéntricos',
      'Sin jerarquías'], c=0, a='De izquierda a derecha, titular a la izquierda',
   w='Las relaciones entre unidades se ordenan por líneas dispuestas horizontalmente. Es la misma información que un organigrama vertical, con el eje jerárquico girado.')
it('mc', T['ev'], 'Según el TP, ¿por qué es complicado analizar las teorías que rigen el trabajo en Argentina como un todo?',
   o=['Porque cada sector tiene su propio funcionamiento y sus peculiaridades: no se maneja igual una industria que un estudio creativo',
      'Porque no hay datos estadísticos', 'Porque la legislación cambia todos los años',
      'Porque el trabajo informal no se puede medir'], c=0, a='Porque cada sector funciona distinto',
   w='El contraste que usa el TP: la industria se apoya en un modelo más burocrático, con concepción mecánica de la organización; el estudio creativo, en una estructura mucho menos rígida que busca resultados por objetivos.')
it('ms', T['ev'], 'Relacioná cada etapa histórica con su marca en la evolución del trabajo:',
   o=['Paleolítico: el uso de herramientas', 'Neolítico: la división del trabajo',
      'Revolución industrial: la implantación de las fábricas',
      'Capitalismo: la producción en masa dentro de una sociedad de consumo',
      'Edad Media: la producción en serie'], c=[0, 1, 2, 3], a='Las cuatro primeras')
it('mc', T['ev'], '¿Qué ejemplo usa el TP para mostrar que a veces se descuidan las condiciones del trabajador para aumentar el desarrollo?',
   o=['La revolución industrial, con sus pésimas condiciones de vivienda y de trato',
      'El neolítico', 'La producción artesanal medieval', 'El teletrabajo actual'],
   c=0, a='La revolución industrial')
it('ms', T['pp'], '¿Qué bloques tiene un perfil de puesto, según el TP?',
   o=['Identificación del puesto y departamento', 'Tareas y responsabilidades',
      'Nivel de instrucción, idiomas e informática', 'Competencias requeridas y experiencia previa',
      'Salario pretendido del postulante'], c=[0, 1, 2, 3], a='Los cuatro primeros')
it('mc', T['pp'], 'En el perfil del Analista de Control de Calidad, el estado civil y el sexo figuran como «indistinto». ¿Por qué?',
   o=['Porque no tienen relación con el desempeño del puesto y pedir uno determinado sería discriminatorio',
      'Porque el puesto es temporario', 'Porque lo decide después Recursos Humanos',
      'Porque se trata de un puesto de baja responsabilidad'], c=0, a='Porque no hacen al desempeño y serían discriminatorios')
it('ms', T['pp'], 'Según el perfil desarrollado, ¿qué tareas tiene el Analista de Control de Calidad?',
   o=['Análisis de materias primas y producto terminado', 'Control de procesos en el área de producción',
      'Verificar el correcto funcionamiento de los equipos',
      'Evaluación de resultados con toma de decisiones sobre el departamento de producción',
      'Definir el plan comercial del laboratorio'], c=[0, 1, 2, 3], a='Todas menos la última')
it('open', T['pp'], '¿Por qué el perfil exige capacidad de adaptación y experiencia previa para ese puesto?',
   a='Por dos motivos que el propio perfil explica. Primero, porque el puesto está relacionado directamente con el área de producción mientras está en funcionamiento: la verificación del estado de los productos tiene que hacerse en los tiempos solicitados, '
     'o los problemas llegan al producto final. Eso exige una persona proactiva y organizada, porque la responsabilidad es grande. '
     'Segundo, porque no siempre se elaboran los mismos productos: cada producto requiere conocimientos distintos y una organización distinta a la hora de evaluar los resultados, y por eso la adaptación es un eje fundamental.')
it('mc', T['pp'], '¿Por qué el perfil pide inglés avanzado?',
   o=['Porque se recurre a bibliografía en ese idioma', 'Porque la empresa es multinacional',
      'Porque los equipos tienen el software en inglés', 'Porque hay que atender clientes del exterior'],
   c=0, a='Por la bibliografía')
it('mc', T['e360'], '¿Qué significa que una evaluación sea «de 360 grados»?',
   o=['Que obtiene aportes desde todos los ángulos: supervisores, compañeros, subordinados y clientes internos',
      'Que se hace una vez al año', 'Que evalúa 360 competencias',
      'Que la hace únicamente el jefe directo'], c=0, a='Que recoge todas las perspectivas')
it('ms', T['e360'], '¿Cuáles son los tres usos principales de la evaluación de 360 grados?',
   o=['Medir el desempeño del personal', 'Medir las competencias o conductas',
      'Diseñar programas de desarrollo', 'Fijar el organigrama de la empresa'],
   c=[0, 1, 2], a='Los tres primeros',
   w='En sus inicios la herramienta se aplicaba solo con fines de desarrollo; hoy se usa también para medir desempeño y competencias y como parte de la compensación dinámica.')
it('mc', T['e360'], '¿Por qué es importante incluir la autoevaluación en el proceso de 360 grados?',
   o=['Porque permite a la persona una introspección y visualización de su propio desempeño, y sumada a la mirada de los demás mantiene el equilibrio y la objetividad',
      'Porque reemplaza la evaluación del jefe', 'Porque abarata el proceso',
      'Porque es un requisito legal'], c=0, a='Por el equilibrio entre la mirada propia y la ajena')
it('ms', T['e360'], 'Señalá las ventajas de la evaluación de 360 grados:',
   o=['Fiabilidad, porque la información viene de varias perspectivas',
      'Reducción de prejuicios respecto de tener una o dos fuentes',
      'Mejor aceptación del feedback anónimo cuando viene de varios',
      'Transparencia y fomento del trabajo en equipo',
      'Es un proceso rápido y barato'], c=[0, 1, 2, 3], a='Todas menos la última',
   w='Una de sus desventajas declaradas es justamente que es largo y costoso: crear y entregar cuestionarios, recopilar la información y analizarla es un proceso muy burocrático que consume recursos.')
it('mc', T['e360'], '¿Qué es el efecto halo y por qué hay que evitarlo en la evaluación 360?',
   o=['La tendencia de los evaluadores a elevar su percepción del rendimiento; por eso el equipo evaluador debe ser equilibrado e imparcial',
      'La tendencia a evaluar peor a los subordinados', 'El sesgo de responder siempre lo mismo',
      'La influencia del salario en la evaluación'], c=0, a='Elevar la percepción del rendimiento')
it('ms', T['e360'], '¿Qué dificultades enfrenta la empresa que aplica una evaluación 360?',
   o=['Es un sistema más complejo: hay que formular bien las preguntas y lograr que respondan sin temor',
      'La sinceridad puede verse comprometida aun con cuestionarios anónimos',
      'El feedback negativo puede ser difícil de digerir para el trabajador',
      'Falta de acción: se obtiene la información y no siempre se actúa con ella',
      'No permite medir competencias'], c=[0, 1, 2, 3], a='Todas menos la última')
it('mc', T['e360'], '¿Cómo debe ser el cuestionario de una evaluación 360?',
   o=['Corto pero detallado, incidiendo en los aspectos positivos sin dejar de lado los negativos',
      'Lo más extenso posible', 'Solo sobre aspectos positivos', 'Con preguntas abiertas únicamente'],
   c=0, a='Corto pero detallado, y equilibrado')
it('ms', T['cap'], '¿Cuáles son los tres tipos de capacitación que define el procedimiento?',
   o=['Inicial: inmediatamente después de la incorporación del personal',
      'Continua: según cronograma anual de cada sector',
      'Externa: a criterio del responsable de departamento y con aprobación de Gerencia',
      'Remedial: solo cuando hay una desviación'], c=[0, 1, 2], a='Las tres primeras',
   w='La capacitación ocasional es parte de la continua, pero no está incluida en el programa anual: se hace cada vez que el responsable del departamento lo considera adecuado.')
it('ms', T['cap'], '¿Qué incluye la capacitación inicial en el laboratorio?',
   o=['El reglamento de la empresa y la filosofía de trabajo bajo normas de Buenas Prácticas de Manufactura',
      'Las actividades del puesto, los equipos, las normativas y el manejo de documentación interna',
      'Higiene y vestimenta, normas de seguridad y lectura de PNT con su evaluación',
      'Un período de supervisión por parte de jefes y supervisores',
      'La negociación del convenio colectivo'], c=[0, 1, 2, 3], a='Todas menos la última')
it('mc', T['cap'], '¿Cómo se verifica que la capacitación efectivamente sirvió?',
   o=['Con una evaluación escrita al finalizar cada capacitación del cronograma anual, para verificar el grado de incorporación de conocimientos, más el registro de lectura de los PNT',
      'Con la firma de asistencia', 'Con la opinión del capacitador',
      'No se verifica'], c=0, a='Evaluación escrita y registro documentado')
it('open', T['cap'], 'Según el TP, ¿qué retorno le deja a la empresa una buena política de capacitación?',
   a='Tres cosas. Una retroalimentación positiva sobre los conocimientos adquiridos, que se mide con evaluaciones y encuestas al personal capacitado. '
     'Una disminución del presupuesto asociado, porque elegir bien los temas evita gastar en capacitaciones que no hacen falta, lo que se traduce en ganancias a nivel de recurso humano. '
     'Y devoluciones constantes de los propios capacitados a los supervisores, que les permiten desarrollar métodos nuevos o mejores para las capacitaciones siguientes.')
it('mc', T['cap'], '¿De qué depende que un operario o analista vaya a una capacitación externa?',
   o=['Es optativa de cada jefe de departamento y debe ser aprobada por la Gerencia',
      'Es obligatoria una vez al año', 'La decide el propio empleado',
      'La impone la autoridad sanitaria'], c=0, a='Criterio del jefe, con aprobación de Gerencia')
it('mc', T['cap'], '¿Cuál es el objetivo declarado del programa de capacitación?',
   o=['Idoneidad en las tareas, actualización continua de conocimientos, aprovechamiento de recursos y máximo nivel de calidad de los productos',
      'Cumplir con una exigencia de la inspección', 'Reducir la rotación de personal',
      'Aumentar los salarios'], c=0, a='Idoneidad, actualización, recursos y calidad')

json.dump(d, open(f'site/data/{K}.json', 'w'), ensure_ascii=False)
b = json.load(open('site/bank.json'))
for m in b['materias']:
    if m['key'] == K: m['n'] = len(items); m['nt'] = len(d['teoria'])
json.dump(b, open('site/bank.json', 'w'), ensure_ascii=False)
print(len(items), 'items ·', len(d['teoria']), 'temas')
