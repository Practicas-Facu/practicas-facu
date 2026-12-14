# -*- coding: utf-8 -*-
# Amplía Farmacoeconomía con el material de la carpeta «39. Farmacoeconomia» del Drive:
# «RESUMEN DE FARMACOECONOMIA.pdf», «RESUMEN SEGUNDO PARCIAL 2017.pdf» (teoría de Javier Aracama),
# «SEGUNDO PARCIALES.pdf» y «parcial todos 4.doc» (rejunte de parciales con respuestas de alumnos)
# y «TP N° 3-CURTI..docx».
import json
K = 'fecon'
d = json.load(open(f'site/data/{K}.json'))
T = {
 'eco': 'Economía: conceptos base y proposiciones',
 'sal': 'Economía de la salud: eficiencia, eficacia y equidad',
 'bien': 'El medicamento como bien, oferta y demanda',
 'est': 'El rol del Estado y la contención del gasto',
 'pat': 'Patentes',
 'ets': 'Evaluación de tecnologías sanitarias y pregunta PICO',
 'eval': 'Evaluaciones económicas: costo-efectividad, utilidad y beneficio',
 'atc': 'ATC, conjuntos de prestaciones e indicadores',
}
SR = 'Resúmenes de teoría de Javier Aracama de la carpeta «39. Farmacoeconomia» del Drive'
SP = 'Rejunte de parciales de Farmacoeconomía (Javier Aracama) de la carpeta «39. Farmacoeconomia» del Drive'
OJ = 'No salió de un parcial: es una pregunta de práctica que armó Claude con los resúmenes de la cátedra.'
OP = 'Pregunta tomada en parcial. La respuesta que figura en el rejunte la escribió un alumno, no es una clave oficial de la cátedra; se revisó contra el resumen de teoría.'

d['teoria'] += [
 {'t': T['eco'], 'tit': 'Qué estudia la economía', 'tb': [], 'p': [
  'Economía es la ciencia social que estudia el proceso de satisfacer necesidades ilimitadas de los seres humanos con recursos escasos. Asigna recursos en condiciones de escasez cuando esos recursos pueden tener usos alternativos: medicamentos u hospitales, salud o educación o defensa.',
  'Los tres elementos de la definición: es una ciencia social, porque se ocupa del hombre; hay múltiples fines o necesidades, así que hay que elegir; y los recursos son limitados. Los recursos pueden ser monetarios o financieros, o no monetarios: tiempo de trabajo médico, cantidad de médicos, de enfermeras, de hospitales, de camas, de medicamentos.',
  'Las necesidades se clasifican en individuales, sociales (las que surgen de vivir en sociedad, como festejar un cumpleaños de quince), colectivas (parten del individuo y se trasladan a la sociedad, como los hospitales) y públicas (surgen de la sociedad misma, como la seguridad y el orden público). También en primarias, para la conservación de la vida, y secundarias, para aumentar el bienestar. Según Maslow, lo primero a satisfacer son las fisiológicas —alimento, salud, agua—, después las de seguridad y luego las sociales.',
  'El marco valorativo de la economía son las proposiciones, que pueden ser positivas o normativas. Las positivas describen hechos, explican y predicen: responden cómo son, cómo se evitan, cómo serán, y son verdaderas o falsas; las hacen técnicos, médicos, encuestadores. Las normativas enuncian deseos, ideas y objetivos: responden cómo deberían ser y qué debemos hacer, son juicios de valor con criterios éticos, ideológicos o políticos, y se está o no de acuerdo con ellas.',
  'La economía positiva describe, explica y predice fenómenos económicos. La integran la teoría económica, con leyes y axiomas de resultados universales, y la economía aplicada, que estudia la economía aquí y ahora. Dentro de la teoría económica, la macroeconomía rige gran cantidad de agentes y se ocupa de inflación, desempleo, crecimiento, déficit público y externo y tipo de cambio; la microeconomía se ocupa de precios, salarios, oferta y demanda, y del costo de la salud en cuanto a gastos de atención médica. Conociendo el PBI, que es macroeconomía, se determina la asignación de salud, que es microeconomía.',
  'La economía normativa toma decisiones en función de juicios de valor, prioridades y objetivos: es la gestión. Tiene tres niveles. La macrogestión o gestión pública es la intervención del Estado, que corrige fallas y mejora el bienestar. La mesogestión o gestión de centros es el nexo entre esa intervención y la decisión clínica: hospitales, laboratorios, centros de salud, farmacias, aseguradoras; en un hospital es el director, que recibe la partida y la distribuye. La microgestión o gestión clínica es la de quien está a cargo de una unidad: el médico en su servicio o el farmacéutico en la farmacia comunitaria, y busca el bienestar del paciente.',
  'La política económica es la rama de la economía normativa que obtiene los recursos para conseguir los objetivos de la gestión. Sus instrumentos son la política monetaria (recursos financieros), la política fiscal o impositiva, la política de rentas (redistribución y subvenciones), la política cambiaria y la política de oferta.']},
 {'t': T['sal'], 'tit': 'Economía de la salud y sus cuatro criterios', 'tb': [], 'p': [
  'La economía de la salud es una disciplina reciente que integra las ciencias económicas y las ciencias de la salud. Es una rama de la economía del bienestar cuyo objetivo es obtener el máximo de salud para la población con recursos que siempre son limitados.',
  'Sirve, en el enfoque sanitario, para la regulación del mercado farmacéutico y hospitalario, la introducción de nuevas tecnologías médicas, la medida del producto hospitalario, los programas costo-efectivos, el grado de intervención pública en sanidad y la organización y eficiencia en la provisión de servicios sanitarios.',
  'Los cuatro criterios que hay que distinguir bien, porque es pregunta clásica de parcial. Eficacia: relación entre los objetivos y los resultados previstos y alcanzados; mide el efecto que genera el medicamento en condiciones ideales. Efectividad: es comparativa, es el incremento de salud producido por los cuidados efectivamente prestados. Eficiencia: relación entre los resultados asistenciales y los recursos usados, es decir maximizar la calidad de atención y la satisfacción de los usuarios con los menores costos.',
  'Equidad: brindar a todos los recursos necesarios para alcanzar un estado de bienestar. Puede darse como resultado del reparto —igual recurso para igual necesidad, o igual oportunidad de acceso— o como resultado de preferencias, es decir el tiempo y el esfuerzo que cada uno dedica a producir su salud, criterio que discrimina por ejemplo a los fumadores con un mayor pago en prepagas. La equidad horizontal da lo mismo a todos los que tienen la misma enfermedad; la vertical busca que todos lleguen al mismo lugar, partan de donde partan.',
  'El principio que ordena todo: hay que invertir en salud y no en enfermedad. La promoción y la prevención disminuyen costos futuros, y para distribuir mejor los recursos hay que conocer las enfermedades prevalentes de la sociedad, los indicadores como la tasa de mortalidad infantil y los factores socioeconómicos.']},
 {'t': T['bien'], 'tit': 'El medicamento como bien, elasticidad y costo de oportunidad', 'tb': [], 'p': [
  'Para el Estado el medicamento es un bien social. Eso lo distingue de un bien de consumo común y es lo que justifica la intervención pública sobre su precio y su acceso.',
  'La elasticidad de la demanda es el porcentaje de variación de la cantidad demandada cuando el precio aumenta un 1 %. Si la elasticidad es baja, menor a la unidad, los bienes son inelásticos porque son necesarios: alimentos, medicamentos. Si es alta, mayor que uno, son bienes de lujo —viajes, bebidas importadas— y es fácil dejar de consumirlos si suben de precio. Por eso la insulina es mucho más inelástica que un suplemento dietario.',
  'El costo de oportunidad es lo que se deja de hacer por usar los recursos en otra cosa: perder la oportunidad de una cosa por destinar recursos limitados a otro fin. El ejemplo de la cátedra: un cuentapropista que va al médico tiene como costo de oportunidad el tiempo que espera para ser atendido, es decir los ingresos que deja de generar en ese rato.',
  'En la demanda en salud hay que separar quién la genera. La demanda generada por los usuarios responde a su percepción de necesidad; la demanda generada por los médicos es la que induce el prescriptor, y es una particularidad del mercado sanitario, porque quien decide el consumo no es quien lo paga ni quien lo usa. También se distingue demanda individual, global o de mercado e institucional.']},
 {'t': T['est'], 'tit': 'Qué puede hacer el Estado para contener el gasto', 'tb': [], 'p': [
  'Primero, fijar precios con un criterio distinto del simple costo industrial, a través de un ente especializado. Las modalidades de fijación son por costo, por beneficio, por menor precio y por precios de referencia. En Argentina ese ente no existe dentro de la ANMAT porque rige la desregulación económica.',
  'Segundo, políticas farmacéuticas que generen contención de precios propia del mercado, como la Ley 25.649 de prescripción por nombre genérico.',
  'Tercero, formularios terapéuticos nacionales con cobertura de enfermedades crónicas en un 70 %. Cuarto, planes federales de atención primaria de la salud basados en prevención y promoción. Quinto, controlar el correcto cumplimiento terapéutico.',
  'Sobre la política de precios de referencia, dos precisiones que suelen tomarse: su objetivo principal no es fijar el precio máximo de mercado sino controlar el gasto farmacéutico en el sector público, y en Argentina los grupos se arman por grupos farmacológicos —principios activos y sus combinaciones— y no por nivel terapéutico.',
  'La política de contención de gastos que se ejerce sobre los farmacéuticos es la posibilidad de venta de productos hospitalarios o fraccionados.']},
 {'t': T['pat'], 'tit': 'Patentes de invención', 'tb': [], 'p': [
  'Una patente de invención es un derecho exclusivo que el Estado otorga al inventor a cambio de que brinde a la sociedad el fruto de su investigación. Le da al fabricante derecho de exclusión: transforma el invento en un bien privado. Las patentes generan aumento de los precios de los medicamentos, con el consiguiente problema de acceso y de salud pública.',
  'Los plazos: la solicitud se publica a los 18 meses y deja de ser secreta; el trámite hasta la concesión dura unos 5 años en promedio según el área técnica; la patente dura 20 años, durante los cuales el titular puede impedir que terceros exploten su invención; pasado ese lapso pasa a dominio público y cualquiera puede usarla sin pagar regalías. Es un bien intangible: puede venderse, heredarse o regalarse por cesión de derechos.',
  'Una vez concedida hay que pagar anualidades para mantenerla. Si no se abonan, la ley estipula que opera la caducidad de pleno derecho: la patente caduca.',
  'La ley exige tres requisitos para que una invención sea patentable. Novedad: que no esté divulgada ni nacional ni internacionalmente; es un punto flexible que cada país define —en Estados Unidos debe no estar divulgado por escrito, y hay países donde el uso público hace perder la novedad, como en el caso de la cúrcuma, cuyo uso medicinal Estados Unidos quiso patentar hasta que apareció publicado en la medicina ayurveda. Mérito o actividad inventiva: que el proceso creativo o su resultado no se deduzca del estado de la técnica de forma evidente para una persona versada en la materia, es decir que lo descubierto no sea obvio; cada país fija el nivel de obviedad y cuanto más alto, más difícil patentar. Y aplicación industrial.',
  'Una invención es una acumulación de conocimientos sumados que generan un invento. La innovación puede ser mayor, cuando surge una industria o se produce un cambio tecnológico, o menor, cuando tras el descubrimiento llegan mejoras por acumulación de conocimiento.',
  'Lo que se patenta en medicamentos va mucho más allá de la molécula. Procedimientos análogos: patentar el procedimiento bloquea la comercialización aun sin patente medicinal, como Pfizer con el besilato de amlodipina por salificación en Argentina. Composiciones y formulaciones: se patenta la combinación como novedad terapéutica, y también la forma farmacéutica, como el inyectable y el oral de la ofloxacina. Isómeros ópticos: si un enantiómero es más activo que el otro, en Europa el racémico se acepta como novedad. Metabolitos activos, profármacos y sales, que extienden la patente aunque no agreguen altura inventiva. Y las patentes de selección, que protegen un subgrupo de compuestos para estirar el plazo, como el caso del fluconazol de Pfizer dentro del grupo que ICI no había especificado.',
  'Una teoría sobre por qué se otorgan las patentes, que es pregunta de parcial: en el siglo XX la patente se otorga para recuperar los gastos de investigación y desarrollo. Desaparece el inventor individual, la invención pasa a ser financiada por empresas y para ellas es una inversión que deben recuperar para seguir descubriendo. A partir de ese momento la patente promueve la inversión y no la invención, porque el invento pasa a ser algo vendible a futuro.']},
 {'t': T['ets'], 'tit': 'Evaluación de tecnologías sanitarias y la pregunta PICO', 'tb': [], 'p': [
  'La evaluación de tecnologías sanitarias (ETS) es el conjunto de procesos y actividades continuas de investigación relevantes para la gestión en salud, con enfoque en los efectos a corto y largo plazo del uso de tecnologías y modos de intervención, como apoyo a la gestión en sus tres niveles de atención. Se enfoca en problemas relevantes de la gestión sanitaria e incluye los resultados de la investigación clínica y de otros campos del saber. Su objetivo principal es transferir el conocimiento de la investigación clínica a la toma de decisiones, como uno de los elementos necesarios, aunque no el único.',
  'La medicina basada en evidencia (MBE) es el uso consistente, explícito y juicioso de la mejor evidencia disponible para tomar decisiones clínicas en individuos enfermos: integra la clínica individual del médico con la mejor evidencia obtenida por exploración sistemática de la literatura. La relación entre ambas es de parte a todo: la MBE es un insumo de la ETS. La ETS decide sobre poblaciones y sistemas; la MBE, sobre el paciente que está adelante.',
  'La pregunta PICO estructura la búsqueda: P de paciente o población, I de intervención, C de comparador y O de outcome o resultado. En «¿el enalapril es más costo-efectivo que la amlodipina para el tratamiento de pacientes hipertensos con hipercolesterolemia?», P son los pacientes hipertensos con hipercolesterolemia, I el enalapril, C la amlodipina y O la costo-efectividad.',
  'Sobre el tipo de evidencia: cuando una tecnología lleva más de diez años en el mercado, o la patología es muy prevalente, la mejor evidencia no es un ensayo clínico aleatorizado sino una revisión sistemática de la evidencia científica según métodos explícitos y reproducibles.']},
 {'t': T['eval'], 'tit': 'Los tipos de evaluación económica', 'tb': [], 'p': [
  'La diferencia entre los tipos de análisis está en cómo se mide el resultado, no en cómo se mide el costo: el costo siempre va en unidades monetarias.',
  'Costo-minimización: se usa cuando las alternativas tienen la misma efectividad demostrada, así que solo se comparan costos. Costo-efectividad: el resultado se mide en unidades clínicas naturales, como años de vida ganados, casos evitados o milímetros de mercurio de descenso de presión. Costo-utilidad: la efectividad se ajusta por calidad de vida, típicamente en AVAC o QALY. Costo-beneficio: tanto los costos como los resultados se expresan en unidades monetarias.',
  'El cociente costo-efectividad de una alternativa es su costo total dividido por su efectividad total. El cociente costo-efectividad incremental (ICER) compara dos alternativas: es la diferencia de costos dividida por la diferencia de efectividad, y responde cuánto cuesta cada unidad adicional de resultado que se gana al pasar de la opción más barata a la más cara.',
  'El AVAD, años de vida ajustados por discapacidad, se calcula como la suma de los años de vida con discapacidad más los años de vida perdidos. No es solamente la suma de años perdidos respecto de la esperanza de vida: esa es una confusión que la cátedra marca como falsa.']},
 {'t': T['atc'], 'tit': 'ATC, conjuntos de prestaciones e indicadores', 'tb': [], 'p': [
  'La clasificación ATC ordena los medicamentos en cinco niveles. El primer nivel es el grupo anatómico, identificado por una letra: A para el tracto alimentario y metabolismo, C para el sistema cardiovascular, J para antiinfecciosos de uso sistémico, M para el sistema musculoesquelético, N para el sistema nervioso. Leer la primera letra ya ubica el órgano o sistema sobre el que actúa.',
  'Dos ejemplos que la cátedra toma en parcial: M01AA02 corresponde a antirreumáticos y antiinflamatorios, es decir sistema musculoesquelético; J01CA04 es la amoxicilina, antiinfecciosos de uso sistémico, y no un cardiovascular.',
  'Una droga puede tener más de un código ATC: un principio activo tiene varias indicaciones, así que existen varios códigos para él. Es falso que una droga posea un solo ATC.',
  'Un conjunto de prestaciones es una lista de servicios y tecnologías sanitarias que se financia total o parcialmente por el Estado, que son objeto de derecho para los beneficiarios y de obligación para los financiadores. Para definirlo hay que tener en cuenta las enfermedades prevalentes, porque son las que determinan la situación basal de salud del individuo y, con ella, las necesidades de salud en términos económicos.',
  'Los indicadores de estado de salud más importantes son natalidad, mortalidad, morbilidad y calidad de vida.']},
]

items = d['items']
def it(k, t, q, ex=None, **kw):
    x = {'id': f'fe-{len(items)+1:03d}', 'm': K, 'k': k, 't': t, 'q': q, 'src': SP if ex else SR, 'ojo': OP if ex else OJ}
    x.update(kw); x['t0'] = x['t']; items.append(x)

# --- de parcial ---
it('open', T['pat'], 'Patentes: enunciá una de las teorías que fueron modificándose en el tiempo por las cuales se otorgan.', ex=1,
   a='En el siglo XX la patente se otorga para recuperar los gastos de investigación y desarrollo. Desaparece el inventor individual: la invención pasa a ser financiada por empresas, '
     'y para ellas es una inversión que deben recuperar para seguir descubriendo y dar ganancias. A partir de ese momento la patente promueve la inversión y no la invención, '
     'porque el invento pasa a ser algo vendible a futuro.')
it('vf', T['est'], 'La política de precios de referencia que agrupa por nivel terapéutico es la que se aplica en Argentina.', ex=1,
   c=False, a='Falso', w='En Argentina se agrupan por grupos farmacológicos, es decir por principios activos y sus combinaciones.')
it('vf', T['pat'], 'La patente genera un dominio exclusivo sobre un producto y no provoca aumento de precios.', ex=1,
   c=False, a='Falso', w='Las patentes generan aumento de los precios de los medicamentos, con el consiguiente problema de acceso y de salud pública.')
it('vf', T['atc'], 'El ATC M01AA02 corresponde a un producto cuyo mecanismo de acción es en el sistema musculoesquelético.', ex=1,
   c=True, a='Verdadero', w='Corresponde a antirreumáticos y antiinflamatorios. La M del primer nivel es la del sistema musculoesquelético.')
it('vf', T['atc'], 'Una droga posee un solo código ATC.', ex=1, c=False, a='Falso',
   w='Un principio activo tiene varias indicaciones, así que existen varios códigos ATC para él.')
it('vf', T['ets'], 'Si una tecnología tiene más de diez años de presencia en el mercado, la mejor evidencia que se puede hallar es un ensayo clínico aleatorizado.', ex=1,
   c=False, a='Falso', w='Cuando la tecnología lleva años o la patología es altamente prevalente, es preferible una revisión sistemática de la evidencia científica según métodos explícitos y reproducibles.')
it('vf', T['atc'], 'Los conjuntos de prestaciones se definen sin tener en cuenta la prevalencia de la enfermedad.', ex=1,
   c=False, a='Falso', w='Hay que tener en cuenta las enfermedades prevalentes para definir la situación basal de salud del individuo a la hora de determinar las necesidades de salud en términos económicos.')
it('vf', T['eval'], 'El AVAD se calcula como la suma de los años perdidos en relación con la esperanza de vida.', ex=1,
   c=False, a='Falso', w='Se calcula como la suma de los años de vida con discapacidad en relación con los años de vida perdidos.')
it('vf', T['atc'], 'Los indicadores de estado de salud más importantes son natalidad, mortalidad, morbilidad y calidad de vida.', ex=1,
   c=True, a='Verdadero')
it('vf', T['est'], 'El objetivo principal de la política de precios de referencia es fijar el precio máximo de mercado.', ex=1,
   c=False, a='Falso', w='Su objetivo principal es el control del gasto farmacéutico en el sector público.')
it('vf', T['atc'], 'El ATC J01CA04 corresponde a un medicamento que actúa en el sistema cardiovascular.', ex=1,
   c=False, a='Falso', w='Corresponde a antiinfecciosos de uso sistémico. La trampa está en la C del tercer nivel: el grupo anatómico lo fija la primera letra, que acá es J.')
it('vf', T['atc'], 'Un conjunto de prestaciones es una lista de servicios y tecnologías sanitarias que se financia total o parcialmente por el Estado, objeto de derecho para los beneficiarios y de obligación para los financiadores.', ex=1,
   c=True, a='Verdadero')
it('prob', T['eval'], 'De 100 pacientes que reciben el tratamiento A, con un costo total de $8.000, responden el 40 %. De 100 pacientes que reciben el tratamiento B, con un costo total de $9.000, responden el 60 %. '
   'Calculá el costo-efectividad de ambas intervenciones y el costo-efectividad incremental.', ex=1,
   pi='El cociente de cada opción es costo total sobre efectividad total; el incremental es la diferencia de costos sobre la diferencia de efectividad.',
   d=['A: $8.000, 40 respondedores de 100', 'B: $9.000, 60 respondedores de 100'],
   s=[{'t': 'Costo-efectividad de A', 'c': 'CE(A) = 8.000 / 40', 'r': '$200 por paciente que responde'},
      {'t': 'Costo-efectividad de B', 'c': 'CE(B) = 9.000 / 60', 'r': '$150 por paciente que responde'},
      {'t': 'Incremental', 'c': 'ICER = (9.000 − 8.000) / (60 − 40) = 1.000 / 20', 'r': '$50 por respondedor adicional'}],
   a='CE(A) = $200 por respondedor, CE(B) = $150 por respondedor e ICER = $50 por cada respondedor adicional al pasar de A a B. '
     'B domina: es más efectivo y además más barato por unidad de resultado, y cada respondedor extra cuesta apenas $50.',
   x='Ojo con no confundir el costo total con el costo por unidad de resultado: B cuesta más en total ($9.000 contra $8.000) pero menos por paciente que responde.')
it('prob', T['eval'], 'El tratamiento A produce 4 años de vida ganados y cuesta $10.000. El tratamiento B produce 8 AVG y cuesta $26.000. '
   'Calculá el costo-efectividad de ambas intervenciones y el costo-efectividad incremental.', ex=1,
   pi='Mismo procedimiento que el problema anterior, pero la unidad de efectividad son años de vida ganados.',
   d=['A: $10.000, 4 AVG', 'B: $26.000, 8 AVG'],
   s=[{'t': 'Costo-efectividad de A', 'c': 'CE(A) = 10.000 / 4', 'r': '$2.500 por AVG'},
      {'t': 'Costo-efectividad de B', 'c': 'CE(B) = 26.000 / 8', 'r': '$3.250 por AVG'},
      {'t': 'Incremental', 'c': 'ICER = (26.000 − 10.000) / (8 − 4) = 16.000 / 4', 'r': '$4.000 por AVG adicional'}],
   a='CE(A) = $2.500 por AVG, CE(B) = $3.250 por AVG e ICER = $4.000 por cada año de vida adicional. '
     'Acá no hay dominancia: B da el doble de años pero cada año extra cuesta $4.000, por encima del costo medio de las dos opciones, y la decisión depende de cuánto esté dispuesto a pagar el financiador por un año de vida.',
   x='Es el caso contrario al problema anterior, y por eso los toman juntos: ahí la opción más cara era además la más eficiente, acá no.')
it('mc', T['eval'], 'En el análisis de costo-utilidad:', ex=1,
   o=['La efectividad se ajusta en calidad de vida', 'La efectividad se ajusta en unidades monetarias',
      'La calidad de vida se transforma en unidades monetarias', 'Se calcula la efectividad en años de vida ganados'],
   c=0, a='La efectividad se ajusta en calidad de vida',
   w='Si la calidad de vida se transformara en unidades monetarias sería costo-beneficio; si la efectividad se midiera solo en años de vida ganados, sin ajustar, sería costo-efectividad.')
it('open', T['ets'], 'Evaluación de tecnologías sanitarias: explicá qué entendés y sus diferencias con la medicina basada en evidencias.', ex=1,
   a='La ETS es el conjunto de procesos y actividades continuas de investigación relevantes para la gestión en salud, con enfoque en los efectos a corto y largo plazo del uso de tecnologías y modos de intervención, '
     'como apoyo a la gestión en sus tres niveles de atención. Se enfoca en problemas relevantes de la gestión sanitaria e incluye resultados de la investigación clínica y de otros campos. '
     'Su objetivo principal es transferir a la toma de decisiones el conocimiento hallado en la investigación clínica, como uno de los elementos necesarios aunque no el único. '
     'La MBE, en cambio, es el uso consistente, explícito y juicioso de la mejor evidencia disponible para tomar decisiones clínicas en individuos enfermos: integra la clínica individual del médico con la mejor evidencia '
     'obtenida por exploración sistemática de la literatura. La diferencia clave es de alcance y de destinatario: la ETS decide sobre poblaciones y sistemas y la MBE sobre el paciente concreto; y la relación entre ambas es que la MBE es un insumo de la ETS.')
it('open', T['pat'], 'Explicá dos aspectos que podrían patentarse de los medicamentos.', ex=1,
   a='Procedimientos análogos: se patenta el procedimiento, lo que bloquea la comercialización del producto aun sin patente medicinal. El ejemplo es Pfizer, que obtuvo en Argentina la patente del besilato de amlodipina por salificación, '
     'algo que no era válido en Estados Unidos. '
     'Composiciones y formulaciones: se patenta la combinación como novedad terapéutica —en Estados Unidos, hasta 2002, la combinación de aspirina 325 mg, carisoprodol 200 mg y fosfato de codeína 16 mg— y también se otorgan patentes por forma farmacéutica, como el inyectable y el oral de la ofloxacina. '
     'Otros aspectos patentables que menciona la cátedra son los isómeros ópticos, los metabolitos activos, los profármacos, las sales y las patentes de selección.')
it('open', T['pat'], '¿Cuáles son los motivos que pueden causar la pérdida temporal de una patente una vez otorgada?', ex=1,
   a='Una vez concedida la patente deben pagarse anualidades para mantenerla. Si no se abonan, la ley de patentes estipula que opera la caducidad de pleno derecho, es decir que la patente caduca.')
it('open', T['eco'], '¿Qué es la economía de la salud y para qué sirve?', ex=1,
   a='Es una disciplina reciente que integra las ciencias económicas y las ciencias de la salud: una rama de la economía del bienestar cuyo objetivo es obtener el máximo de salud para la población con recursos que siempre son limitados. '
     'En el enfoque sanitario sirve para la regulación del mercado farmacéutico y hospitalario, la introducción de nuevas tecnologías médicas, la medida del producto hospitalario, los programas costo-efectivos, '
     'el grado de intervención pública en sanidad, la organización y eficiencia en la provisión de servicios sanitarios y la redistribución de las organizaciones sanitarias.')
it('open', T['eco'], 'Explicá qué entendés por política económica.', ex=1,
   a='Es la rama de la economía normativa que obtiene los recursos para conseguir los objetivos de la gestión, por distintos métodos. '
     'Sus instrumentos son la política monetaria, que maneja los recursos financieros; la política fiscal o impositiva, que define qué impuestos y cómo se recauda; la política de rentas, que redistribuye recursos mediante subvenciones; '
     'y también la política cambiaria y la de oferta.')
it('mc', T['bien'], '¿Qué tipo de bien es el medicamento para el Estado?', ex=1,
   o=['Un bien social', 'Un bien de lujo', 'Un bien privado puro', 'Un bien de capital'], c=0, a='Un bien social')
it('open', T['bien'], '¿Qué demanda es más elástica, la de insulina o la de suplementos dietarios?', ex=1,
   a='La de suplementos dietarios. La elasticidad de la demanda es el porcentaje de variación de la cantidad demandada cuando el precio sube un 1 %. '
     'Si la elasticidad es baja, menor a la unidad, el bien es inelástico porque es necesario: ese es el caso de la insulina, que el paciente va a comprar aunque suba de precio. '
     'Si es alta, mayor que uno, se trata de bienes de los que es fácil prescindir si suben, como los suplementos dietarios.')
it('open', T['est'], '¿Qué acciones puede realizar el Estado para contener el gasto en medicamentos dentro del gasto sanitario?', ex=1,
   a='Cinco líneas. Fijación de precios con un criterio distinto del simple costo industrial, mediante un ente especializado, ya sea por costo, por beneficio, por menor precio o por precios de referencia; '
     'ese ente no existe dentro de la ANMAT porque rige la desregulación económica. Políticas farmacéuticas que generen contención de precios propia del mercado, como la Ley 25.649. '
     'Formularios terapéuticos nacionales con cobertura de enfermedades crónicas en un 70 %. Creación de planes federales de atención primaria de la salud basados en prevención y promoción. Y controlar el correcto cumplimiento terapéutico.')
it('open', T['bien'], 'Explicá el costo de oportunidad.', ex=1,
   a='Es lo que se deja de hacer por usar los recursos en otra cosa: perder la oportunidad de hacer algo por destinar recursos limitados a otro fin. '
     'El ejemplo de la cátedra es un cuentapropista que va al médico: su costo de oportunidad es el tiempo que espera para ser atendido, es decir los ingresos que deja de generar en ese rato.')
it('prob', T['ets'], 'Indicá los componentes PICO de esta pregunta: «¿el enalapril es más costo-efectivo que la amlodipina para el tratamiento de pacientes hipertensos con hipercolesterolemia?»', ex=1,
   pi='PICO son cuatro: paciente, intervención, comparador y resultado.',
   d=['Pregunta de investigación sobre dos antihipertensivos'],
   s=[{'t': 'P', 'r': 'Pacientes hipertensos con hipercolesterolemia'},
      {'t': 'I', 'r': 'Enalapril'},
      {'t': 'C', 'r': 'Amlodipina'},
      {'t': 'O', 'r': 'La costo-efectividad, es decir saber cuál de los dos lo es más'}],
   a='P: pacientes hipertensos con hipercolesterolemia. I: enalapril. C: amlodipina. O: la costo-efectividad comparada de ambos.',
   x='En el rejunte de parciales esta respuesta aparece incompleta, con solo P y O. Los cuatro componentes son los que figuran arriba.')

# --- de práctica ---
it('mc', T['eco'], '¿Cuál es la diferencia entre una proposición positiva y una normativa?',
   o=['La positiva describe, explica y predice hechos y es verdadera o falsa; la normativa enuncia deseos y objetivos y es un juicio de valor con el que se está o no de acuerdo',
      'Al revés', 'La positiva la hacen los políticos y la normativa los técnicos',
      'Son sinónimos'], c=0, a='Hechos versus juicios de valor',
   w='La positiva responde cómo son las cosas y cómo serán; la normativa, cómo deberían ser y qué debemos hacer. Las positivas las hacen técnicos, médicos y encuestadores; las normativas, todos.')
it('ms', T['eco'], '¿Cuáles son los tres niveles de gestión de la economía normativa?',
   o=['Macrogestión o gestión pública: la intervención del Estado',
      'Mesogestión o gestión de centros: hospitales, laboratorios, farmacias, aseguradoras',
      'Microgestión o gestión clínica: el médico a cargo de una unidad o el farmacéutico comunitario',
      'Nanogestión: el paciente individual'], c=[0, 1, 2], a='Las tres primeras',
   w='La mesogestión es el nexo entre la intervención del Estado y la decisión clínica: en un hospital es el director, que recibe la partida y la distribuye entre las unidades.')
it('mc', T['sal'], '¿Cuál es la diferencia entre eficacia y efectividad?',
   o=['La eficacia es la relación entre objetivos y resultados previstos y alcanzados; la efectividad es comparativa y mide el incremento de salud producido por los cuidados realmente prestados',
      'Son sinónimos', 'La eficacia incluye los costos y la efectividad no',
      'La efectividad se mide solo en dinero'], c=0, a='Condiciones ideales versus práctica real',
   w='Y la eficiencia agrega la tercera dimensión: la relación entre los resultados asistenciales y los recursos usados.')
it('mc', T['sal'], 'La equidad vertical en salud significa que:',
   o=['Desde donde parta cada uno, todos deben llegar al mismo lugar',
      'Todos los que tienen la misma enfermedad reciben lo mismo',
      'Cada uno paga según su ingreso', 'Todos reciben exactamente los mismos recursos'],
   c=0, a='Partiendo de situaciones distintas, llegar al mismo lugar',
   w='La horizontal es la otra: todos los que tienen la misma enfermedad reciben lo mismo.')
it('ms', T['eco'], 'Según la clasificación de la cátedra, las necesidades pueden ser:',
   o=['Individuales', 'Sociales: surgen de vivir en sociedad', 'Colectivas: parten del individuo y se trasladan a la sociedad, como los hospitales',
      'Públicas: surgen de la sociedad misma, como la seguridad y el orden público',
      'Artificiales'], c=[0, 1, 2, 3], a='Todas menos la última',
   w='También se dividen en primarias, para la conservación de la vida, y secundarias, para aumentar el bienestar.')
it('mc', T['eco'], '¿De qué se ocupa la macroeconomía?',
   o=['Inflación, desempleo, crecimiento, déficit público y externo y tipo de cambio',
      'Precios, salarios, oferta y demanda', 'El costo de la atención médica individual',
      'Los juicios de valor'], c=0, a='Los grandes agregados',
   w='La microeconomía es la de precios, salarios, oferta y demanda, y el costo de la salud en cuanto a gastos de atención médica. Conociendo el PBI, que es macro, se determina la asignación de salud, que es micro.')
it('mc', T['pat'], '¿Cuánto dura una patente de invención y qué pasa después?',
   o=['20 años; después pasa a dominio público y cualquiera puede usarla sin pagar regalías',
      '5 años; después se renueva', '18 meses; después se publica', '20 años, renovables indefinidamente'],
   c=0, a='20 años, y después dominio público',
   w='Otros plazos del trámite: la solicitud se publica a los 18 meses y deja de ser secreta, y la concesión demora unos 5 años en promedio.')
it('ms', T['pat'], '¿Cuáles son los tres requisitos para que una invención sea patentable?',
   o=['Novedad absoluta', 'Actividad inventiva o mérito', 'Aplicación industrial', 'Utilidad terapéutica demostrada'],
   c=[0, 1, 2], a='Los tres primeros')
it('mc', T['pat'], 'El caso de la cúrcuma, que Estados Unidos quiso patentar y no pudo porque su uso medicinal aparecía publicado en la medicina ayurveda, ilustra el requisito de:',
   o=['Novedad', 'Actividad inventiva', 'Aplicación industrial', 'Altura inventiva'],
   c=0, a='Novedad',
   w='Y muestra que la novedad es un punto flexible que cada país define: en Estados Unidos debe no estar divulgado por escrito, mientras que en otros países el uso público de la invención ya hace perder la novedad.')
it('mc', T['eval'], '¿Cuándo corresponde un análisis de costo-minimización?',
   o=['Cuando las alternativas tienen la misma efectividad demostrada, así que solo se comparan costos',
      'Cuando los resultados se miden en años de vida ajustados por calidad',
      'Cuando los resultados se expresan en dinero', 'Cuando no hay comparador'],
   c=0, a='Cuando la efectividad es equivalente')
it('mc', T['eval'], 'En el análisis de costo-beneficio:',
   o=['Tanto los costos como los resultados se expresan en unidades monetarias',
      'Los resultados se miden en años de vida ganados', 'Los resultados se ajustan por calidad de vida',
      'No se miden costos'], c=0, a='Todo en unidades monetarias')
it('prob', T['eval'], 'Un financiador compara dos esquemas: el esquema X cuesta $40.000 y aporta 5 AVAC; el esquema Y cuesta $55.000 y aporta 7 AVAC. '
   'Calculá los cocientes y el incremental, y decidí qué tipo de análisis es.',
   pi='Fijate en qué unidad está medido el resultado: eso define el tipo de análisis.',
   d=['X: $40.000, 5 AVAC', 'Y: $55.000, 7 AVAC'],
   s=[{'t': 'Tipo de análisis', 'e': 'El resultado está en años de vida ajustados por calidad, es decir efectividad ajustada por calidad de vida.',
       'r': 'Es un análisis de costo-utilidad'},
      {'t': 'Cociente de X', 'c': '40.000 / 5', 'r': '$8.000 por AVAC'},
      {'t': 'Cociente de Y', 'c': '55.000 / 7', 'r': '≈ $7.857 por AVAC'},
      {'t': 'Incremental', 'c': 'ICER = (55.000 − 40.000) / (7 − 5) = 15.000 / 2', 'r': '$7.500 por AVAC adicional'}],
   a='Es un análisis de costo-utilidad. X cuesta $8.000 por AVAC, Y unos $7.857 por AVAC, y el incremental es de $7.500 por cada AVAC adicional. '
     'Como el costo del AVAC adicional es menor que el costo medio de cualquiera de las dos opciones, pasar a Y es conveniente.')
it('mc', T['atc'], 'En el código ATC, ¿qué indica la primera letra?',
   o=['El grupo anatómico: el órgano o sistema sobre el que actúa', 'El subgrupo terapéutico',
      'El principio activo', 'La forma farmacéutica'], c=0, a='El grupo anatómico',
   w='Por ejemplo A para tracto alimentario y metabolismo, C para cardiovascular, J para antiinfecciosos sistémicos, M para musculoesquelético y N para sistema nervioso. Es lo que resuelve las preguntas tipo «J01CA04 ¿es un cardiovascular?»: no, la C está en el tercer nivel.')
it('mc', T['bien'], 'Un bien con elasticidad de la demanda menor a la unidad es:',
   o=['Inelástico: es necesario, como los alimentos o los medicamentos',
      'Elástico: es un bien de lujo', 'Un bien público', 'Un bien de capital'],
   c=0, a='Inelástico')
it('mc', T['ets'], '¿Qué relación hay entre la ETS y la MBE?',
   o=['La MBE es un insumo de la ETS', 'La ETS es un insumo de la MBE',
      'Son lo mismo', 'Son enfoques incompatibles'], c=0, a='La MBE es insumo de la ETS',
   w='La ETS decide sobre poblaciones y sistemas; la MBE, sobre el paciente individual que tiene adelante el médico.')

json.dump(d, open(f'site/data/{K}.json', 'w'), ensure_ascii=False)
b = json.load(open('site/bank.json'))
for m in b['materias']:
    if m['key'] == K: m['n'] = len(items); m['nt'] = len(d['teoria'])
json.dump(b, open('site/bank.json', 'w'), ensure_ascii=False)
print(len(items), 'items ·', len(d['teoria']), 'temas ·', sum(1 for i in items if i['src'] == SP), 'de parcial')
