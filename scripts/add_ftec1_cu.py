# -*- coding: utf-8 -*-
# Agrega a Farmacotecnia I los cuestionarios de la cátedra (clases 1 a 11) de la carpeta
# «25.Farmacotecnia I» del Drive. Los .docx traen solo las consignas, sin respuestas:
# se resolvieron con la teoría ya cargada en la materia, que sale de las clases de la misma carpeta.
import json
K = 'ftec1'
d = json.load(open(f'site/data/{K}.json'))
IN, AG, EX, DI, SS, LI, SD, RE, SU, EM, GE = ('Introducción a la farmacotecnia', 'Agua para uso farmacéutico',
 'Excipientes', 'Disolución y solubilidad', 'Soluciones simples y compuestas', 'Formas farmacéuticas líquidas',
 'Sistemas dispersos', 'Reología', 'Suspensiones', 'Emulsiones', 'Geles, mucílagos y jaleas')
SR = 'Cuestionarios de la cátedra de las clases 1 a 11, carpeta «25.Farmacotecnia I» del Drive'
OJ = 'Consigna textual del cuestionario de la cátedra. El archivo no trae respuestas: esta resolución la armó Claude con las clases de la misma carpeta.'
items = d['items']
def it(t, q, a, x=None, k='open', **kw):
    o = {'id': f'f1q-{len(items)+1:03d}', 'm': K, 'k': k, 't': t, 'q': q, 'a': a, 'src': SR, 'ojo': OJ}
    if x: o['x'] = x
    o.update(kw); o['t0'] = t; items.append(o)

# Clase 1
it(IN, '¿Cuál es la importancia de la farmacotecnia? ¿De qué otras maneras puede llamarse a la actividad?',
   'Es la ciencia aplicada que transforma un principio activo en una forma farmacéutica: elige excipientes, operaciones y envase para que el fármaco sea estable, dosificable, aceptable para el paciente y llegue a su sitio de acción. '
   'Sin ella el principio activo es solo una sustancia química: lo que se administra siempre es una forma farmacéutica. '
   'También se la llama tecnología farmacéutica, técnica farmacéutica o farmacia galénica, este último nombre en homenaje a Galeno.')
it(IN, 'Definí droga o droga farmacéutica, excipiente, forma farmacéutica y medicamento.',
   'Droga o principio activo (IFA, ingrediente farmacéutico activo): la sustancia que produce el efecto terapéutico. '
   'Excipiente: toda sustancia de la fórmula distinta del principio activo —vehículo, conservador, corrector y demás—; idealmente inerte en cuanto a acción farmacológica, aunque nunca es indiferente para la estabilidad y la liberación. '
   'Forma farmacéutica: la presentación física final, es decir solución, jarabe, comprimido, pomada, inyectable. '
   'Medicamento: la forma farmacéutica terminada, lista para usar, con su envase y su rótulo.')
it(IN, '¿Qué es una especialidad medicinal y qué ley la promulga? ¿Qué diferencia hay entre la especialidad de referencia, el resto y el medicamento genérico?',
   'Una especialidad medicinal es todo medicamento de composición y forma farmacéutica definidas, preparado industrialmente, envasado uniformemente y con denominación y registro sanitario propios. La norma marco en Argentina es la Ley 16.463 de medicamentos, con sus decretos reglamentarios, y la prescripción por nombre genérico está dada por la Ley 25.649. '
   'La especialidad de referencia es la que se registró primero y es la que aportó los estudios clínicos completos de seguridad y eficacia: es el producto contra el cual se comparan los demás. '
   'Las similares y los genéricos se registran por similaridad con esa referencia, y lo que deben demostrar no es la eficacia clínica desde cero sino que se comportan igual. La diferencia entre genérico y similar es comercial más que técnica: el genérico se identifica por el nombre del principio activo y el similar lleva marca.')
it(IN, 'Para las definiciones de medicamento vistas, ¿cuál cuenta con estudios clínicos y cuál con ensayos de bioequivalencia? Evaluá su impacto.',
   'Los estudios clínicos corresponden al producto innovador o de referencia: es el que recorrió las fases I a III y demostró seguridad y eficacia en pacientes. '
   'Los genéricos y similares no repiten esos ensayos: aportan estudios de bioequivalencia, que comparan la biodisponibilidad del producto con la del de referencia en voluntarios sanos. '
   'El impacto es doble. Por un lado abarata y acelera enormemente el acceso, porque repetir los ensayos clínicos de cada copia sería inviable y encarecería el medicamento. '
   'Por otro, traslada toda la garantía a la calidad del estudio de bioequivalencia y a la calidad del producto: si la bioequivalencia no se exige o se exige mal, se está asumiendo que dos productos con el mismo activo se comportan igual, y eso no siempre es cierto, sobre todo en fármacos de estrecho margen terapéutico o de baja solubilidad.')
it(IN, '¿Qué representan las farmacopeas y cuál es la de referencia en Argentina? ¿Existe un códex para BPPMM?',
   'Las farmacopeas son los códigos oficiales de medicamentos: fijan monografías de materias primas, excipientes y productos terminados, métodos generales de análisis, reactivos y fórmulas oficinales. Lo que figura en ellas es de cumplimiento obligatorio. '
   'En Argentina la de referencia es la Farmacopea Argentina, hoy en su VII edición, y en forma supletoria se admiten USP, Farmacopea Europea y Farmacopea Británica según lo que disponga la autoridad sanitaria. '
   'Para las preparaciones magistrales y oficinales existe el Códex o guía de Buenas Prácticas de Preparación en Farmacia, que fija los requisitos de personal, instalaciones, materias primas, documentación y control.')
it(IN, 'Mencioná al menos 7 diferencias entre el medicamento industrial y el magistral.',
   '1) Quién lo prepara: el industrial, un laboratorio habilitado; el magistral, el farmacéutico en la farmacia. '
   '2) Para quién: el industrial se produce en serie para población general; el magistral, para un paciente determinado. '
   '3) Prescripción: el magistral exige receta con la fórmula; el industrial se dispensa por su nombre comercial o genérico. '
   '4) Registro: el industrial necesita registro sanitario; el magistral no se registra, se asienta en el libro recetario. '
   '5) Escala y lote: el industrial se hace por lotes grandes con número de lote; el magistral es una preparación única. '
   '6) Control de calidad: el industrial tiene análisis completo de lote y estudios de estabilidad; el magistral se controla por procedimiento, aspecto, peso o volumen y pH. '
   '7) Vencimiento: el industrial lleva vencimiento respaldado por estudios de estabilidad; el magistral lleva una fecha de uso corta, fijada por criterio. '
   '8) Envase y rotulado: el industrial tiene envase y prospecto aprobados; el magistral se rotula en la farmacia. '
   '9) Flexibilidad: el magistral permite dosis y combinaciones que no existen en el mercado, por ejemplo para pediatría.')
it(IN, 'Mencioná las responsabilidades del farmacéutico frente a las preparaciones magistrales en cuanto a personal, documentación y dispensación.',
   'Personal: el farmacéutico es el responsable de la preparación; debe capacitar y supervisar a quien lo asista, y garantizar higiene, vestimenta y entrenamiento documentado. '
   'Documentación: libro recetario con cada preparación asentada; procedimientos escritos; registro de materias primas con certificado de análisis y ficha de ingreso; registro de equipamiento y su calibración; y la copia del rótulo. '
   'Dispensación: validar la receta antes de preparar —dosis, vía, compatibilidades, interacciones—, rotular correctamente (rótulo rojo para uso interno, rojo y blanco o con leyenda para uso externo, emblema de veneno si corresponde) con fórmula, fecha, condiciones de conservación y plazo de uso, y dar al paciente la información necesaria para usarlo bien.')
it(IN, 'Manejo y control de materias primas: ¿qué consideraciones hay que tener?',
   'Cada materia prima debe ingresar con su certificado de análisis del proveedor y una ficha de ingreso donde quede registrado el proveedor, el lote, la fecha de vencimiento y la verificación de identidad. '
   'Debe cumplir calidad farmacopeica, estar correctamente rotulada y almacenarse según sus condiciones, protegida de luz, humedad y temperatura, con los productos tóxicos o controlados bajo llave. '
   'En uso: pesar con balanza calibrada y verificación, no devolver al envase original lo que sobró, cerrar bien, y controlar periódicamente los vencimientos y el estado de conservación.')
it(IN, 'Rotulado: aspectos relevantes en el rótulo del medicamento y en su trazabilidad.',
   'El rótulo debe identificar sin ambigüedad: nombre del preparado o fórmula, concentración del activo, forma farmacéutica, cantidad, vía de administración, condiciones de conservación, fecha de preparación y plazo de uso, número de asiento en el libro recetario, datos de la farmacia y del farmacéutico responsable, y el nombre del paciente en el magistral. '
   'El código de color: rótulo rojo para uso interno; rojo y blanco, o con la leyenda «uso externo», para uso externo; emblema de veneno para tóxicos. '
   'La trazabilidad es poder reconstruir el camino completo del producto: a qué paciente se dispensó, con qué receta, qué lote de cada materia prima se usó, quién lo preparó y cuándo. Eso es lo que permite actuar si después aparece un problema con una materia prima o con el preparado.')
it(IN, '¿Qué es la clasificación biofarmacéutica y cuál es su importancia? ¿Qué fármacos requieren bioequivalencia in vitro?',
   'El Sistema de Clasificación Biofarmacéutica (SCB) ordena los fármacos en cuatro clases según dos parámetros: solubilidad y permeabilidad. Clase I: alta solubilidad y alta permeabilidad. Clase II: baja solubilidad y alta permeabilidad. Clase III: alta solubilidad y baja permeabilidad. Clase IV: baja solubilidad y baja permeabilidad. '
   'Su importancia es que predice cuál es el paso limitante de la absorción y, con eso, cuándo la formulación puede cambiar el comportamiento del producto. '
   'En los de clase I —y en ciertos casos de clase III— la absorción no depende de la disolución, así que puede aceptarse una bioequivalencia demostrada in vitro, por perfil de disolución comparado, lo que se conoce como bioexención o bioexención basada en el SCB. '
   'En los de clase II, donde la disolución es el paso limitante, y en los de clase IV, la bioequivalencia debe demostrarse in vivo.')
# Clase 2
it(AG, '¿El agua es una materia prima para la elaboración de fármacos? ¿Qué calidades existen?',
   'Sí, y es la más usada de todas: funciona como vehículo de soluciones, jarabes e inyectables, como medio de extracción y como líquido de lavado de equipos y envases. Por eso la Farmacopea no habla de «agua» sino de calidades distintas según el uso. '
   'Agua potable: el punto de partida, apta para consumo, que sirve para lavar y como materia prima de las demás, pero no para preparar medicamentos. '
   'Agua purificada: obtenida del agua potable, para preparados no estériles. '
   'Agua para inyectables: además libre de pirógenos. '
   'Agua estéril para inyectables: la misma, envasada y esterilizada en su envase final.')
it(AG, '¿Qué pasos incluye una potabilización y qué consideraciones se tienen en cuenta?',
   'Captación, coagulación y floculación —se agrega un coagulante como el sulfato de aluminio para agrupar los coloides en flóculos—, sedimentación o decantación, filtración por lechos de arena y grava, y desinfección, habitualmente por cloración, a veces con ozono o ultravioleta. Puede sumarse corrección de pH y fluoración. '
   'Las consideraciones son que el agua resultante sea transparente, incolora, inodora e insípida, microbiológicamente segura, y que el desinfectante residual sea suficiente para proteger la red pero no tanto como para dar sabor o formar subproductos.')
it(AG, '¿Qué pasos incluye un pretratamiento y qué sistemas de purificación están habilitados? ¿En qué se basan?',
   'El pretratamiento acondiciona el agua potable antes del sistema de purificación propiamente dicho: filtración de partículas y de carbón activado para retener cloro y materia orgánica, ablandamiento para sacar dureza, y a veces ajuste de pH y dosificación de antiincrustantes. Es lo que protege a las membranas y las resinas de ensuciarse. '
   'Los sistemas habilitados son la destilación, el intercambio iónico, la ósmosis inversa y sus combinaciones; en la industria lo típico es ósmosis inversa seguida de resinas o de electrodesionización. '
   'La destilación se basa en el cambio de fase: se evapora y se condensa, de modo que quedan atrás sales, partículas, microorganismos y pirógenos. El intercambio iónico retiene cationes y aniones en resinas. La ósmosis inversa usa una membrana semipermeable.')
it(AG, '¿Qué es la ósmosis inversa?',
   'Es forzar el paso del agua a través de una membrana semipermeable en sentido contrario al flujo osmótico natural, aplicando sobre la solución concentrada una presión superior a su presión osmótica. '
   'El resultado es que el agua pasa al lado diluido y quedan retenidos del otro lado las sales disueltas, las moléculas orgánicas, los coloides, las bacterias y las endotoxinas, porque la membrana tiene un corte de tamaño molecular muy bajo. '
   'Da agua de alta calidad con bajo consumo de energía comparada con la destilación, pero exige pretratamiento y sanitización, porque la membrana se ensucia y es el punto crítico del sistema.')
it(AG, 'Parámetros fisicoquímicos y microbiológicos del agua purificada. ¿Por qué importan las partículas, coloides, gases e iones?',
   'Los dos parámetros fisicoquímicos centrales son la conductividad, que mide el contenido iónico total, y el carbono orgánico total (TOC), que mide la materia orgánica. A eso se suman aspecto, nitratos, metales pesados y, en los métodos clásicos, residuo por evaporación. '
   'Los microbiológicos son el recuento de aerobios totales y, en agua para inyectables, el ensayo de endotoxinas. '
   'Las partículas importan porque pueden terminar en el producto y, en un inyectable, embolizar. Los coloides ensucian membranas y resinas y escapan a los controles iónicos. Los gases disueltos, sobre todo CO₂, bajan el pH y afectan la conductividad, y el oxígeno favorece la oxidación de activos. Los iones alteran el pH, pueden catalizar degradaciones y, los metales pesados, son tóxicos.')
it(AG, '¿Qué es la dureza del agua y cómo se elimina?',
   'Es el contenido de sales de calcio y magnesio. Se distingue la dureza temporal, que es la de los bicarbonatos y precipita al hervir, de la permanente, que es la de sulfatos y cloruros y no se elimina con calor. '
   'Se elimina por ablandamiento con resinas de intercambio catiónico en ciclo sodio, que cambian calcio y magnesio por sodio; también por intercambio iónico completo, por ósmosis inversa o por destilación. '
   'Importa porque el calcio y el magnesio forman incrustaciones en equipos y membranas, precipitan con jabones y aniones, y pueden dar incompatibilidades en la fórmula.')
it(AG, 'Definí agua purificada y agua para inyectables. ¿Qué consideraciones tiene esta última?',
   'Agua purificada: la obtenida del agua potable por destilación, intercambio iónico, ósmosis inversa o combinaciones, destinada a preparados que no exigen esterilidad ni ausencia de pirógenos. Se controla por conductividad, TOC y recuento microbiano. '
   'Agua para inyectables: además debe estar libre de pirógenos. El método de referencia es la destilación, y se controla con el ensayo de endotoxinas bacterianas. '
   'Sus consideraciones son de uso y conservación: se usa recién obtenida o se almacena en tanques de acero inoxidable con recirculación continua a temperatura alta, alrededor de 80 °C, con circuitos sin zonas muertas y sanitización periódica. El motivo es que el agua de alta pureza es un medio excelente para que se forme biofilm.')
it(AG, '¿Qué es un pirógeno y cómo lo detecto?',
   'Es una sustancia que produce fiebre al administrarse por vía parenteral. Los más importantes son las endotoxinas, lipopolisacáridos de la pared de las bacterias gram negativas, que son termoestables y atraviesan los filtros esterilizantes: por eso un agua estéril puede ser pirogénica. '
   'Se detecta por el ensayo LAL, con lisado de amebocitos de Limulus, en sus variantes de gelificación, turbidimétrica y cromogénica, o por el ensayo de pirógenos en conejos, que mide el aumento de temperatura corporal. '
   'Prevenirlos es más eficaz que detectarlos: agua recién destilada o recirculada en caliente, despirogenización del vidrio por calor seco y limpieza de los circuitos.')
it(AG, '¿Por qué es importante validar una planta de tratamiento de agua purificada? ¿Es importante u obligatorio? Justificá.',
   'Es obligatorio, no una buena práctica opcional: el agua es la materia prima que más se usa y es la única que se fabrica en el mismo sitio donde se la consume, de forma continua, sin que haya un lote al que se le pueda hacer un análisis liberatorio previo. '
   'Como el producto se usa a medida que se produce, la garantía no puede venir del control final: tiene que venir del proceso. Validar es demostrar documentadamente que el sistema entrega siempre agua de la calidad declarada, en todos los puntos de uso y en todas las condiciones de operación. '
   'Clásicamente se hace en tres fases: dos de monitoreo intensivo diario durante varias semanas, que establecen el comportamiento del sistema y fijan los procedimientos operativos, y una tercera de un año, que cubre las variaciones estacionales del agua de alimentación. Después queda el monitoreo de rutina.')
# Clase 3
it(EX, '¿Qué es un excipiente, qué características debe tener, cómo está regulado y qué se considera para elegirlo?',
   'Es toda sustancia de la fórmula distinta del principio activo. Idealmente es inerte desde el punto de vista farmacológico, pero nunca es «nada»: condiciona estabilidad, liberación, absorción, sabor y aceptación del medicamento. '
   'Características: inocuo a la dosis usada, compatible con el activo y con el envase, estable y de calidad farmacopeica. '
   'Está regulado por las monografías de la Farmacopea y por las listas de sustancias permitidas de la autoridad sanitaria, que fijan identidad, pureza y, en algunos casos, límites de uso. '
   'Para elegirlo se considera la función que va a cumplir —que debe estar justificada—, la vía de administración, la compatibilidad con el activo y el resto de la fórmula, el pH de trabajo, la población a la que va dirigido (hay excipientes de declaración obligatoria por reacciones en pacientes susceptibles) y el costo y disponibilidad.')
it(EX, 'Definí conservador. ¿Cuándo se considera efectivo? Dé ejemplos.',
   'Es la sustancia que se agrega para impedir el desarrollo de microorganismos en el preparado durante su almacenamiento y uso. No corrige una contaminación: protege un producto que se elaboró limpio. '
   'Se considera efectivo cuando supera el ensayo de eficacia del conservador, que consiste en inocular el producto con microorganismos de prueba y verificar que la población se reduzca en los tiempos y magnitudes que fija la farmacopea. '
   'Ejemplos: parabenos (metil y propilparabeno, que suelen combinarse), ácido benzoico y benzoato de sodio, ácido sórbico y sorbato de potasio, alcohol bencílico, clorobutanol y cloruro de benzalconio.')
it(EX, 'Definí antioxidantes: importancia y mecanismo de acción.',
   'Son sustancias que previenen o retrasan la oxidación del principio activo o de los excipientes. Su importancia es que la oxidación es una de las vías de degradación más frecuentes y suele avanzar por un mecanismo en cadena de radicales libres, de modo que una pequeña cantidad de antioxidante protege mucho producto. '
   'Hay dos mecanismos. Los antioxidantes verdaderos o captadores de radicales interrumpen la cadena cediendo un hidrógeno, como el BHT, el BHA y el tocoferol, que se usan en fases oleosas. Los reductores o sacrificiales se oxidan preferentemente porque tienen menor potencial redox, como el bisulfito, el metabisulfito y el ácido ascórbico, que se usan en fases acuosas. '
   'A ellos se suman los sinérgicos o secuestrantes, como el EDTA y el ácido cítrico, que no son antioxidantes en sí mismos pero quelan los metales pesados que catalizan la oxidación.')
it(EX, 'Definí edulcorantes y poder edulcorante. Dé ejemplos.',
   'Los edulcorantes son los excipientes que aportan sabor dulce para enmascarar sabores desagradables y mejorar la aceptación, sobre todo en formas líquidas orales y pediátricas. '
   'El poder edulcorante es la capacidad de endulzar de una sustancia en comparación con la sacarosa, a la que se le asigna el valor 1 o 100: es una medida relativa, no una unidad absoluta. '
   'Edulcorantes nutritivos o calóricos: sacarosa, glucosa, fructosa, y los polioles como sorbitol, manitol y xilitol, que además no son cariogénicos. '
   'No nutritivos o intensos: sacarina (unas 300 veces la sacarosa), ciclamato, aspartamo (unas 200 veces, con la advertencia obligatoria para fenilcetonúricos), acesulfamo K y sucralosa.')
it(EX, 'Definí aromatizantes y saborizantes. Tipos y ejemplos. ¿Se evalúan regulatoriamente?',
   'El aromatizante actúa sobre el olfato y el saborizante sobre el gusto, aunque en la práctica trabajan juntos: buena parte de lo que se percibe como sabor es en realidad aroma. '
   'Tipos: naturales, obtenidos de fuentes vegetales o animales, como los aceites esenciales de naranja, limón, menta o anís y los extractos de vainilla; idénticos a los naturales, obtenidos por síntesis pero con la misma estructura química; y artificiales, sin equivalente natural. '
   'Sí se evalúan regulatoriamente: deben figurar en las listas positivas de sustancias permitidas de la autoridad sanitaria y cumplir especificaciones de identidad y pureza, con límites de uso según el caso.')
it(EX, 'Definí colorantes. ¿Cuál es apto en inyectables? En general, ¿cómo se elige?',
   'Son sustancias que se agregan para dar color, con tres objetivos: identificar el producto y diferenciar concentraciones, mejorar la aceptación y, en algunos casos, proteger de la luz. '
   'En inyectables la regla práctica es que no se colorean: la solución debe ser transparente para poder inspeccionar la presencia de partículas, y cualquier color dificulta ese control además de agregar una sustancia innecesaria por vía parenteral. Si hay color, es el del propio principio activo. '
   'Para elegir un colorante se considera que esté autorizado para la vía de administración, su solubilidad en el vehículo, su estabilidad frente a la luz, el pH y los oxidantes o reductores de la fórmula, y su compatibilidad: muchos colorantes son aniónicos y precipitan con activos catiónicos.')
it(EX, 'Definí soluciones reguladoras de pH y su importancia. Definí emulsionantes.',
   'Una solución reguladora o buffer es la mezcla de un ácido débil con su base conjugada, que resiste los cambios de pH frente al agregado de ácido o álcali o a la dilución. '
   'Su importancia es que el pH condiciona tres cosas a la vez: la estabilidad química del activo, que suele tener un pH de máxima estabilidad; su solubilidad, cuando es un ácido o una base débil; y la tolerancia del preparado en la mucosa o el tejido donde se aplica. Además, de él depende la eficacia de muchos conservadores. '
   'Los emulsionantes o emulgentes son las sustancias que estabilizan una emulsión: se ubican en la interfase entre las dos fases inmiscibles, bajan la tensión interfacial y forman una película alrededor de la gota que impide que coalesza.')
it(EX, 'Verdadero o falso: las soluciones acuosas de medicamentos siempre deben llevar un conservador. Justificá.',
   'Falso, aunque la regla general es que sí. Un preparado acuoso es un medio favorable para el desarrollo microbiano y, si es multidosis, se contamina con cada uso, de modo que necesita conservador. '
   'Pero hay excepciones. Los preparados monodosis que se usan y se descartan no lo requieren. Los que se esterilizan y se usan una sola vez tampoco. Están prohibidos en inyectables de gran volumen y en la vía intratecal, y en los colirios para ojo lesionado o cirugía intraocular. '
   'Y hay preparados autoconservados por su propia composición: el jarabe simple, por su alta concentración de sacarosa, que baja la actividad de agua, y las soluciones con alta graduación alcohólica.',
   k='vf', c=False)
it(EX, 'Una formulación conservada con benzoato de sodio alcanza en un momento de su vida útil un pH = 5,5. ¿Cuál cree que será el resultado del test de eficacia y del de contenido? ¿Por qué?',
   'El ensayo de contenido va a dar bien: el benzoato sigue estando, no se degradó, y la valoración lo va a encontrar completo. '
   'El de eficacia, en cambio, tiene muchas chances de fallar. El benzoato es la sal de un ácido débil, el ácido benzoico, cuyo pKa es aproximadamente 4,2, y la forma activa como conservador es la no disociada, porque es la que atraviesa la membrana del microorganismo. '
   'A pH 5,5, es decir más de una unidad por encima del pKa, la fracción no disociada cae a alrededor del 5 % del total: hay mucho benzoato y muy poco ácido benzoico libre. '
   'Es el caso típico donde el control fisicoquímico no detecta el problema y el microbiológico sí. La solución es bajar el pH de la fórmula, cambiar a un conservador que funcione en ese rango o combinar conservadores.',
   k='prob', pi='El benzoato es la sal de un ácido débil: pensá cuál de las dos formas es la activa.',
   d=['Conservador: benzoato de sodio', 'pKa del ácido benzoico ≈ 4,2', 'pH de la fórmula: 5,5'],
   s=[{'t': 'Forma activa', 'e': 'La actividad conservadora la tiene la forma no disociada, el ácido benzoico libre, que es la que atraviesa la membrana celular.', 'r': 'Importa la relación ácido/sal, no el total'},
      {'t': 'Relación a pH 5,5', 'c': 'pH − pKa = 5,5 − 4,2 = 1,3 → [A⁻]/[HA] ≈ 20', 'r': 'Solo alrededor del 5 % está como ácido libre'},
      {'t': 'Contenido', 'e': 'La valoración mide benzoato total, disociado y no disociado.', 'r': 'Conforme'},
      {'t': 'Eficacia', 'e': 'La concentración de forma activa es muy baja para el desafío microbiano.', 'r': 'Probablemente no conforme'}])
it(EX, 'La farmacia de un hospital prepara un gel de aplicación tópica según recomendaciones bibliográficas, pero no logra controlar el crecimiento bacteriano. ¿Qué estrategia le sugeriría?',
   'Primero revisar si el problema es de conservación o de contaminación de origen: controlar el agua que se usa, las materias primas —sobre todo las gomas y celulosas, que vienen con carga microbiana alta—, la limpieza del equipo y del envase y la técnica de preparación. Un conservador no arregla un preparado que nace contaminado. '
   'Si el problema es el sistema conservador, hay tres estrategias. Verificar el pH, porque los conservadores ácidos débiles pierden actividad por encima de su pKa. Revisar incompatibilidades: en un gel es muy frecuente que el conservador quede atrapado o inactivado por los polímeros no iónicos y los tensioactivos, que forman micelas y lo secuestran, de modo que hay conservador pero no está disponible. '
   'Y cambiar o combinar conservadores para ampliar el espectro, verificando el resultado con el ensayo de eficacia y no por suposición. '
   'Como medidas complementarias: agregar EDTA, que potencia a varios conservadores frente a gram negativas; bajar la actividad de agua con glicerina o propilenglicol; y, si el destino lo permite, pasar a envase monodosis o reducir el plazo de uso.')
it(EX, 'Diga si la siguiente solución oral está correctamente formulada. Principio activo A: 0,3 % p/p. Propilenglicol 20 % p/p. Dato: solubilidad de A en PG, 2 g en 100 g. '
   'Realice los cálculos para un niño de 40 kg de peso corporal (dosis a administrar de A: 20 mg cada 8 horas).',
   'No está correctamente formulada: el propilenglicol presente no alcanza para mantener disuelto el activo. '
   'En 100 g de preparado hay 0,3 g de A y 20 g de PG. Lo que el PG puede disolver es 2 g por cada 100 g, o sea 0,02 g por gramo: 20 g × 0,02 = 0,4 g. A primera vista 0,3 g < 0,4 g y entraría, pero hay que mirar la dosis: con 20 mg cada 8 horas el niño recibe 60 mg por día, y para tomar 20 mg necesita 6,67 g de preparado, que aportan 1,33 g de PG por toma y 4 g por día. '
   'El punto crítico es que la solubilidad del activo depende de la fracción de cosolvente, no del volumen total, de modo que cualquier dilución al administrar —agregar agua, jugo o leche— baja esa fracción y precipita el activo. '
   'Además, 4 g diarios de propilenglicol en un chico de 40 kg son 100 mg/kg/día, cerca del límite que se acepta en pediatría. La corrección es subir la proporción de cosolvente con margen de seguridad, bajar la concentración del activo o cambiar la estrategia de solubilización.',
   k='prob', pi='Calculá primero cuánto activo puede disolver el PG que hay, y después cuánta solución y cuánto PG recibe el chico por día.',
   d=['A: 0,3 % p/p', 'PG: 20 % p/p', 'Solubilidad de A en PG: 2 g / 100 g', 'Niño de 40 kg · 20 mg de A cada 8 h'],
   s=[{'t': 'Capacidad del cosolvente', 'c': '20 g PG × (2 g / 100 g) = 0,4 g de A', 'r': 'Puede disolver 0,4 g; hay 0,3 g'},
      {'t': 'Margen', 'c': '0,3 / 0,4 = 75 % de la saturación', 'r': 'Trabaja al 75 % de saturación: margen escaso'},
      {'t': 'Dosis diaria', 'c': '20 mg × 3 = 60 mg/día', 'r': '60 mg de A por día'},
      {'t': 'Cantidad de preparado', 'c': '20 mg ÷ 0,003 g/g = 6,67 g por toma; 20 g por día', 'r': '≈ 6,7 g por toma'},
      {'t': 'PG administrado', 'c': '20 g × 0,20 = 4 g de PG por día ÷ 40 kg', 'r': '100 mg/kg/día de propilenglicol'}],
   x='Las dos objeciones son independientes: aunque la cuenta de saturación diera cómoda, el aporte diario de propilenglicol en un paciente pediátrico sigue siendo el factor que obliga a reformular.')
# Clase 4 y 5
it(DI, 'Ventajas y desventajas de las formas farmacéuticas líquidas.',
   'Ventajas: el activo ya está disuelto, así que la absorción es más rápida y no depende de la disgregación ni de la disolución; permiten dosis flexibles y fraccionables, lo que las hace ideales para pediatría y geriatría; son fáciles de tragar; dan dosificación homogénea en las soluciones verdaderas; y son la forma obligada para varias vías, como las mucosas y la parenteral. '
   'Desventajas: son menos estables, porque el agua favorece la hidrólisis, la oxidación y el desarrollo microbiano; exigen conservador; pesan y ocupan volumen, lo que encarece transporte y envase; los sabores desagradables son más difíciles de enmascarar; la dosificación depende de que el paciente mida bien; y en las suspensiones y emulsiones hay riesgo de dosificar mal si no se agita.')
it(DI, '¿Cómo se expresa la concentración de las soluciones?',
   'Porcentaje peso en peso (% p/p): gramos de soluto en 100 g de solución; es independiente de la temperatura y se usa cuando los dos componentes se pesan. '
   'Porcentaje peso en volumen (% p/v): gramos de soluto en 100 mL de solución; es la forma más usada en farmacia. '
   'Porcentaje volumen en volumen (% v/v): mililitros de soluto en 100 mL de solución, para líquidos como el alcohol. '
   'Partes por millón, para trazas. Molaridad, molalidad y normalidad, en el laboratorio analítico. Y las relaciones de partes, como 1:1.000, que indican una parte de soluto en mil de solución.')
it(DI, 'Solubilidad de gases en líquidos y de líquidos en líquidos. Sistemas ternarios.',
   'Gases en líquidos: la rige la ley de Henry, según la cual la cantidad de gas disuelto es proporcional a la presión parcial del gas sobre el líquido. A diferencia de casi todos los sólidos, la solubilidad de los gases disminuye al aumentar la temperatura, y también baja por el agregado de electrolitos. '
   'Líquidos en líquidos: pueden ser miscibles en toda proporción, como el agua y el alcohol; parcialmente miscibles, en cuyo caso cada uno se satura en el otro y aparecen dos capas, como el fenol y el agua; o prácticamente inmiscibles, como el agua y el aceite. En los parcialmente miscibles existe una temperatura crítica de solución por encima o por debajo de la cual pasan a ser miscibles en toda proporción. '
   'Sistemas ternarios: tres líquidos en los que un par es parcialmente miscible y se agrega un tercero que es miscible con ambos; ese tercer componente aumenta la miscibilidad del par. Se representan en un diagrama triangular, donde la curva binodal separa la zona de una sola fase de la de dos fases.')
it(DI, 'Factores que intervienen en la solubilidad de sólidos en líquidos. Efecto de las sales sobre la solubilidad de los no electrolitos.',
   'Factores: la polaridad y la capacidad de formar puentes de hidrógeno tanto del soluto como del solvente —los grupos OH, COOH, NH₂ y SO₃H aumentan la hidrosolubilidad—; el peso molecular, porque al polimerizar baja la solubilidad, como se ve al pasar de glucosa a glucógeno o celulosa; la estructura cristalina, ya que las formas amorfas y los polimorfos metaestables son más solubles que la forma cristalina estable; la temperatura, que casi siempre la aumenta si la disolución es endotérmica; y el pH, decisivo para ácidos y bases débiles. '
   'Efecto de las sales sobre no electrolitos: el salting out, en el que el agregado de un electrolito muy soluble disminuye la solubilidad del no electrolito, porque los iones compiten por las moléculas de agua y la dejan menos disponible para solvatar; y el salting in, el efecto contrario, menos frecuente, en el que ciertas sales aumentan la solubilidad.')
it(DI, '¿Qué es una disolución? ¿Cuáles son las etapas del proceso? ¿Qué es el coeficiente de solubilidad y cómo impacta en la biodisponibilidad?',
   'La disolución es el proceso por el cual un soluto se dispersa molecularmente en un solvente dando un sistema homogéneo de una sola fase. '
   'Ocurre en tres etapas: se rompen las uniones soluto-soluto, es decir se vence la energía de red cristalina; se abre una cavidad en el solvente, rompiendo uniones solvente-solvente; y la molécula de soluto se ubica en esa cavidad formando uniones soluto-solvente, que es la solvatación. Se disuelve bien cuando la energía liberada en la tercera etapa compensa la gastada en las dos primeras: de ahí la regla de que lo semejante disuelve a lo semejante. '
   'El coeficiente de solubilidad es la máxima cantidad de soluto que se disuelve en una cantidad dada de solvente a una temperatura dada, formando una solución saturada. '
   'Impacta directamente en la biodisponibilidad porque solo el fármaco disuelto atraviesa membranas: si el activo no se disuelve, no se absorbe, por más que la dosis administrada sea la correcta.')
it(DI, '¿Qué factores afectan la velocidad de disolución?',
   'Los describe la ecuación de Noyes-Whitney. La velocidad aumenta con la superficie expuesta, por eso la micronización acelera la disolución; con la solubilidad del fármaco en el medio; con el gradiente de concentración, es decir con la diferencia entre la saturación y lo que ya hay disuelto, lo que explica la importancia de las condiciones sink; y con la agitación, que renueva el medio en contacto. '
   'Y disminuye con el espesor de la capa de difusión que rodea la partícula y con la viscosidad del medio. '
   'Hay que distinguirla de la solubilidad: la solubilidad dice cuánto se disuelve como máximo, la velocidad de disolución dice cuán rápido se llega ahí. Dos formas cristalinas pueden tener solubilidades distintas y dos tamaños de partícula del mismo cristal, la misma solubilidad pero velocidades muy diferentes.')
it(DI, '¿Por qué es importante que la hidrosolubilidad sea menor a 1 mg/mL y cómo se logra lo contrario? Solubilización: consideraciones e importancia.',
   'El valor de 1 mg/mL es el umbral práctico que marca cuándo un fármaco se considera poco soluble y, por lo tanto, cuándo la disolución pasa a ser el paso limitante de la absorción: por debajo de él hay que intervenir sobre la formulación, y por eso ese límite se usa como alerta al diseñar. Una baja hidrosolubilidad, por otra parte, puede buscarse a propósito para enmascarar sabor, dar acción prolongada o mejorar la estabilidad química. '
   'Para aumentar la solubilidad hay tres caminos. Modificar la molécula: formar sales, obtener profármacos más polares. Modificar el estado sólido: formas amorfas, polimorfos, dispersiones sólidas, coprecipitados, micronización. Y modificar el solvente, que es la solubilización propiamente dicha: cosolvencia con alcohol, propilenglicol o glicerina; micelación con tensioactivos por encima de la concentración micelar crítica; complejación con ciclodextrinas; y ajuste de pH en ácidos y bases débiles. '
   'El vocabulario de la cátedra distingue tres figuras: el cosolvente es otro solvente que se agrega para ayudar a disolver, el intermediario es la sustancia que facilita la solubilidad formando un complejo, y el coadyuvante es el que ayuda a la acción terapéutica del activo.')
# Clase 6
it(SS, 'Dé ejemplos de soluciones simples y compuestas. ¿Qué característica tiene el agua de Goulard?',
   'Simples, con un solo soluto: glucosa isotónica al 5 % e hipertónica, agua de cal —solución saturada de hidróxido de calcio, antiácida y astringente—, agua boricada, fenol líquido, colirio de nitrato de plata, amoníaco diluido y formaldehído. '
   'Compuestas, con dos o más solutos: agua de Dalibour, que lleva sulfato de cobre, sulfato de cinc y alcanfor y es antiséptica y astringente; solución de Dakin, de hipoclorito de sodio; y la solución de acetato básico de plomo o extracto de Saturno. '
   'El agua de Goulard o agua blanca es justamente la dilución de ese extracto de Saturno: es astringente, de uso exclusivamente externo, y lo que hay que recordar de ella es que es tóxica, porque es una sal de plomo, de modo que nunca se usa en mucosas ni en superficies extensas o lesionadas.')
it(SS, 'Diferencia entre solución isotónica y solución fisiológica.',
   'Isotónica es la que tiene la misma presión osmótica que el líquido biológico de referencia, sin importar qué soluto la produzca: una solución de glucosa al 5 % es isotónica y no contiene ningún ion del plasma. '
   'Fisiológica es la que además imita la composición del líquido del organismo. La solución fisiológica por antonomasia es el cloruro de sodio al 0,9 %, isotónica; la de Ringer agrega potasio y calcio, acercándose más a la composición iónica real, y la de Ringer-lactato o Hartmann suma lactato como precursor de bicarbonato para corregir la acidosis. '
   'Es decir: toda solución fisiológica es isotónica, pero no toda solución isotónica es fisiológica.')
it(SS, 'Cosolventes: definición, importancia y características. ¿Qué formas farmacéuticas se obtienen utilizando alcohol?',
   'Un cosolvente es un solvente que se agrega al principal para aumentar la solubilidad de un activo poco soluble, modificando la polaridad del medio. Su importancia es que permite formular como solución lo que de otro modo sería una suspensión, con la ventaja de dosificación y absorción que eso implica. '
   'Características que debe reunir: ser atóxico a la concentración usada y fisiológicamente aceptable, miscible con el solvente principal, compatible y estable, no irritante y de sabor tolerable. Los principales son etanol, glicerina, propilenglicol y PEG líquidos. '
   'Formas con alcohol: alcoholados o tinturas, por extracción de drogas vegetales con alcohol; alcoholatos, que son destilados de drogas con alcohol; alcoholaturos, obtenidos de plantas frescas; gliceroalcoholados; elixires, que son soluciones hidroalcohólicas edulcoradas y aromatizadas; y los extractos fluidos, blandos o secos según cuánto se concentre el líquido extractivo.')
it(SS, 'Alcohol etílico: características. Diferencia entre grado alcohólico absoluto y aparente. ¿Qué se debe considerar en su dilución?',
   'El etanol es un líquido incoloro, volátil, de olor característico, miscible con agua en toda proporción, buen solvente de principios activos poco polares y además conservador por encima de aproximadamente 15-20 %. El alcohol de uso externo suele desnaturalizarse, agregándole sustancias de mal sabor y un colorante como la eosina, para que no se beba. '
   'El grado alcohólico real o absoluto es el porcentaje en volumen de etanol medido a 15 °C. El grado aparente es el que se lee a cualquier otra temperatura, y hay que corregirlo: grado real = grado aparente + (15 − t) × 0,4. Si se mide por encima de 15 °C el aparente da de más y la corrección resta. '
   'En la dilución hay que considerar la contracción de volumen: al mezclar alcohol y agua el volumen final es menor que la suma de los volúmenes, por la interacción entre ambas moléculas. Por eso no se calcula por suma directa sino con tablas alcoholimétricas, y conviene trabajar en peso o llevar a volumen final en lugar de agregar un volumen calculado de agua.')
# Clase 8
it(SD, 'Definí sistemas dispersos, sus características y su clasificación.',
   'Un sistema disperso tiene una fase dispersa —partículas, gotas o burbujas— distribuida en una fase continua o dispersante. Es heterogéneo: hay dos fases y, por lo tanto, una interfase, y de las propiedades de esa interfase depende casi todo el comportamiento del sistema. '
   'Se clasifican por el tamaño de la fase dispersa en dispersiones moleculares o soluciones verdaderas, menores a 1 nm; coloidales, de 1 nm a 1 µm; y groseras, mayores a 1 µm, que son las suspensiones y las emulsiones. '
   'Y también en coherentes, cuando las dos fases se interpenetran formando una red tridimensional, como en los geles, o incoherentes, cuando las fases están bien definidas, como en suspensiones, emulsiones y soles.')
it(SD, 'Consideraciones para lograr la estabilidad de un sistema disperso.',
   'El problema de fondo es termodinámico: dividir una fase crea una enorme superficie interfacial y el sistema tiende espontáneamente a reducirla, agregándose. La estabilidad siempre es cinética, no termodinámica: se trata de frenar ese proceso. '
   'Las vías son: mantener alta la repulsión entre partículas, con un potencial zeta elevado en valor absoluto, lo que da un sistema desfloculado; dar estabilización estérica con polímeros o tensioactivos adsorbidos que impidan el acercamiento; reducir el tamaño de partícula y acercar las densidades de las dos fases, para frenar la sedimentación o el cremado según la ley de Stokes; aumentar la viscosidad del medio; y usar coloides protectores. '
   'A eso se suma la estabilidad química y microbiológica: conservadores, antioxidantes, secuestrantes y control del pH.')
it(SD, '¿Qué es un coloide? Características, propiedades y clasificación.',
   'Un coloide es un sistema disperso cuyas partículas miden entre 1 nm y 1 µm: lo bastante grandes para constituir una fase aparte y lo bastante chicas para no sedimentar por gravedad. '
   'Propiedades: efecto Tyndall, porque dispersan la luz y hacen visible el haz; movimiento browniano; difusión lenta; baja presión osmótica, ya que hay pocas partículas aunque mucha masa; gran capacidad de adsorción, por su enorme superficie; y carga eléctrica superficial, que genera la doble capa. '
   'Clasificación: liófilos o hidrófilos, afines al medio, como la gelatina o la goma arábiga en agua, que se dispersan espontáneamente y son estables; liófobos, sin afinidad, como el oro o el azufre coloidal, que necesitan energía para formarse y son inestables; y coloides de asociación, que son las micelas que forman los tensioactivos por encima de la concentración micelar crítica.')
it(SD, 'Coloide hidrófobo: ¿cómo se logra su estabilidad? Desarrollá dos conceptos.',
   'Su estabilidad es puramente eléctrica, porque no tiene afinidad con el medio: depende de que las partículas se repelan. '
   'Primer concepto, la doble capa eléctrica y el potencial zeta. La partícula cargada atrae contraiones que forman una capa fija, la capa de Stern, y una capa difusa de Gouy-Chapman que se extiende hasta la electroneutralidad. El potencial zeta es el potencial en el plano de deslizamiento y mide la repulsión efectiva entre partículas: valores de alrededor de 40-50 mV en valor absoluto dan buena repulsión y un sistema estable. Al agregar electrolitos la doble capa se comprime, el potencial zeta cae y el sistema flocula; la regla de Schulze-Hardy dice que son más eficaces los iones de mayor carga opuesta. '
   'Segundo concepto, la teoría DLVO: la energía total de interacción entre dos partículas es la suma de la atracción de Van der Waals, que no se puede modificar, y la repulsión electrostática, que sí. Si predomina la repulsión hay una barrera de energía que las partículas no superan y el sistema es estable; si la barrera baja, se produce la agregación. La curva presenta además un mínimo secundario, poco profundo, donde las partículas quedan unidas en forma débil y reversible: eso es la floculación.')
it(SD, 'Coloide hidrófilo: uso y características. ¿Son mucílagos? Justificá.',
   'Los coloides hidrófilos tienen afinidad por el agua, se hidratan y se dispersan espontáneamente, y son mucho más estables que los hidrófobos: su estabilidad no depende solo de la carga sino de la capa de hidratación que los rodea. Por eso no floculan con cantidades pequeñas de electrolito, aunque sí pueden precipitar con concentraciones altas de sales, que los deshidratan: eso es el salting out. '
   'En farmacia se usan como espesantes, agentes de suspensión, emulgentes, formadores de gel y coloides protectores: un coloide hidrófilo rodea a uno hidrófobo y lo protege de la coagulación por electrolitos. Su eficacia se mide con el número de oro, que es la cantidad de protector necesaria para evitar que un sol de oro vire de rojo a azul: cuanto menor, mejor protector. '
   'Los mucílagos son un caso particular de coloide hidrófilo: dispersiones viscosas de gomas en agua, como la arábiga o el tragacanto. Es decir que todos los mucílagos son coloides hidrófilos, pero no todos los coloides hidrófilos son mucílagos; la gelatina o un carbómero también lo son y no se llaman mucílagos.')
it(GE, 'Geles: definición, características y métodos de obtención. ¿Con qué materias primas obtendría un gel? Clasificación.',
   'Un gel es un sistema coherente semisólido en el que una red tridimensional continua retiene una gran cantidad de líquido. Lo característico es esa estructura: las dos fases se interpenetran, de modo que el sistema se comporta como un sólido en reposo aunque esté compuesto mayormente por líquido. '
   'Se obtienen a partir de un sol liófilo por enfriamiento, como la gelatina; por evaporación del solvente; por agregado de solventes que desolvatan, como alcohol o acetona; o por agregado de electrolitos (salting out). También por neutralización, que es el caso del carbómero. '
   'Materias primas: derivados de celulosa (metil, carboximetil, hidroxietil, hidroxipropilmetil), carbómeros, gomas naturales (arábiga, tragacanto, xantana), alginatos, agar, carragenatos, gelatina, almidón, y minerales como bentonita, Veegum y sílice coloidal. '
   'Clasificación: hidrogeles, con agua, glicerina o propilenglicol, y lipogeles u oleogeles, oclusivos, a base de parafina con polietileno, aceites con sílice coloidal o jabones de aluminio; monofásicos o bifásicos; y elásticos, como los de gelatina o agar, o rígidos, como los de sílice.')
# Clase 9
it(RE, '¿Cuál es la importancia de la reología en farmacotecnia? Definí viscosidad y sus tipos.',
   'La reología estudia la deformación y el flujo de la materia, y en farmacotecnia decide cuestiones muy concretas: que un jarabe se pueda verter, que una suspensión se resuspenda y no sedimente, que una pomada se extienda y salga del pomo, que un inyectable pase por la aguja. También gobierna operaciones de producción como mezclado, bombeo, filtrado y llenado, y es un parámetro de control de calidad y de estabilidad, porque un cambio de viscosidad suele ser la primera señal de que el sistema se está desestabilizando. '
   'La viscosidad es la resistencia de un fluido a fluir, es decir el rozamiento interno entre sus capas. La viscosidad dinámica o absoluta es la relación entre el esfuerzo de corte y la velocidad de corte, y se expresa en poise o pascal·segundo. La viscosidad cinemática es la dinámica dividida por la densidad, en stokes. Y en los no newtonianos se habla de viscosidad aparente, que es la que corresponde a una velocidad de corte determinada y no tiene sentido si no se aclara a qué velocidad se midió.')
it(RE, 'Diferencia entre flujo newtoniano y no newtoniano. Tipos de sistemas reológicos y sus características.',
   'En un fluido newtoniano la viscosidad es constante: el esfuerzo de corte es proporcional a la velocidad de corte y el reograma es una recta que pasa por el origen. Son newtonianos el agua, el jarabe simple, los aceites y la glicerina. En los no newtonianos la viscosidad cambia con el corte, así que un solo valor no describe el sistema. '
   'Tipos de no newtonianos. Plásticos o de Bingham: no fluyen hasta superar un valor de cedencia y recién entonces empiezan a fluir; es el caso de pomadas, pastas y suspensiones floculadas concentradas. Pseudoplásticos: la viscosidad baja al aumentar el corte, sin valor de cedencia; es el comportamiento de las soluciones de polímeros como metilcelulosa y gomas. Dilatantes: al revés, la viscosidad aumenta con el corte, propio de suspensiones muy concentradas de partículas sólidas. '
   'Y los comportamientos dependientes del tiempo: la tixotropía, que es la disminución de viscosidad con el tiempo de agitación y su recuperación lenta en reposo, con un ciclo de histéresis en el reograma. La tixotropía es ideal para suspensiones, porque en reposo el sistema es espeso y no sedimenta, y al agitarlo fluye para poder dosificarlo.')
it(RE, 'Modelos de flujo reológico: ¿cuál es su importancia? ¿Cómo se mide la viscosidad?',
   'Los modelos —newtoniano, plástico de Bingham, ley de la potencia de Ostwald-de Waele, Herschel-Bulkley, Casson— son ecuaciones que describen matemáticamente la relación entre esfuerzo y velocidad de corte. Su importancia es que permiten resumir el comportamiento de un producto en unos pocos parámetros, como el índice de consistencia y el índice de flujo, con los que se puede comparar lotes, fijar especificaciones, predecir cómo se va a comportar el producto a velocidades de corte que no se midieron, y diseñar equipos de bombeo y llenado. '
   'Se mide con viscosímetros capilares tipo Ostwald, útiles solo para newtonianos; de caída de bola o de Höppler; y rotacionales, como el Brookfield y el de cono y placa, que son los únicos que sirven para no newtonianos, porque permiten variar la velocidad de corte y trazar el reograma completo. '
   'En todos los casos hay que controlar la temperatura, porque la viscosidad suele bajar marcadamente al calentar.')
# Clase 10
it(SU, '¿Una suspensión es un sistema disperso? Justificá. Definí suspensión farmacéutica y mencioná sus tipos.',
   'Sí: es un sistema disperso grosero e incoherente, con una fase dispersa sólida, de partículas típicamente de 1 a 50 µm, distribuida en una fase continua líquida en la que el sólido es insoluble. Hay dos fases bien definidas y, por lo tanto, una interfase sólido-líquido que determina su comportamiento. '
   'Una suspensión farmacéutica es la forma en que se administra un activo insoluble en el vehículo, y se usa además para enmascarar sabores desagradables, mejorar la estabilidad química de activos que se degradan en solución y lograr acción prolongada en las suspensiones inyectables. '
   'Tipos: por su preparación, extemporáneas —polvos para reconstituir— o listas para usar; por su vía, orales, tópicas, oftálmicas, óticas, inyectables; por su estructura, floculadas o desfloculadas; y los magmas, que son suspensiones muy concentradas y espesas de sustancias inorgánicas, como la leche de magnesia.')
it(SU, 'Consideraciones para lograr una correcta formulación de una suspensión. ¿Se usan humectantes? Justificá.',
   'Una buena suspensión sedimenta lentamente, se redispersa con agitación suave, se puede verter y dosificar con exactitud y no forma un sedimento compacto. Para lograrlo se actúa sobre la ley de Stokes, según la cual la velocidad de sedimentación es v = 2r²(ρs − ρl)g / 9η: se reduce el tamaño de partícula, se acerca la densidad del vehículo a la del sólido con glicerina, sorbitol o propilenglicol, y se aumenta la viscosidad del vehículo. '
   'Sí se usan humectantes, y son imprescindibles cuando el sólido es hidrófobo: un polvo que no se moja flota en la superficie o forma grumos con aire ocluido, y no se incorpora por más que se agite. La humectación depende del ángulo de contacto: cuanto menor es, mejor se moja el polvo. Se mejora con tensioactivos, que bajan la tensión superficial; con coloides hidrófilos como CMC, alginatos, tragacanto o bentonita; o con solventes miscibles con agua, como alcohol y glicerina, que desplazan el aire de la superficie. '
   'El resto de los componentes: agentes floculantes, viscosantes, modificadores de densidad, buffers, conservadores, antioxidantes, secuestrantes y correctivos de sabor. Se rotulan con «agítese antes de usar». '
   'En la preparación se pulveriza el sólido, se lo humecta formando una pasta con una porción pequeña de humectante o vehículo —el levigado—, se incorpora de a poco el resto del vehículo con los viscosantes y se completa el volumen.')
it(SU, 'Teoría DLVO. Diferencias entre suspensiones floculadas y desfloculadas.',
   'La teoría DLVO explica la estabilidad de un sistema disperso como el balance entre dos fuerzas: la atracción de Van der Waals, siempre presente, y la repulsión electrostática de la doble capa. La curva de energía total en función de la distancia presenta un mínimo primario profundo, correspondiente a la agregación irreversible; una barrera de energía, que es lo que da estabilidad; y un mínimo secundario, poco profundo, donde las partículas quedan unidas en forma laxa y reversible. La floculación es justamente caer en ese mínimo secundario. '
   'Sistema desfloculado: las partículas están individualizadas y se repelen, con potencial zeta alto. Sedimentan lentamente, porque cada partícula cae sola, pero el sedimento se empaqueta y forma una torta compacta difícil o imposible de redispersar: el caking. Y el sobrenadante queda turbio. '
   'Sistema floculado: las partículas forman flóculos laxos que sedimentan rápido, porque son agregados grandes, pero el sedimento es voluminoso y poroso y se redispersa con una agitación suave. El sobrenadante queda claro con una interfase neta. '
   'La estrategia habitual es la floculación controlada: se flocula a propósito, agregando electrolitos, tensioactivos o polímeros, y se compensa la rapidez de sedimentación aumentando la viscosidad del vehículo. Los parámetros de control son el volumen de sedimentación F = Vu/V0, que conviene que esté lo más cerca posible de 1, y el grado de floculación β.')
# Clase 11
it(EM, 'Definí emulsión farmacéutica y sus usos. ¿Cuáles son los tipos de emulsión?',
   'Una emulsión es un sistema disperso en el que un líquido está disperso en otro inmiscible en forma de gotas, estabilizado por un emulgente. '
   'Tipos: aceite en agua (O/W), donde la fase externa es acuosa, se diluye con agua, conduce la electricidad y se colorea con colorantes hidrosolubles; y agua en aceite (W/O), con fase externa oleosa, que se diluye con aceite, no conduce y se tiñe con liposolubles. Existen además las múltiples, como W/O/W. '
   'Usos: administrar aceites por vía oral con mejor sabor, siempre como O/W; nutrición parenteral lipídica; y vehículos tópicos, donde las cremas O/W son lavables y refrescantes y las W/O, emolientes y oclusivas.')
it(EM, '¿El emulgente es obligatorio siempre? ¿Qué componentes se utilizan? Regla de Bancroft e importancia del HLB.',
   'Sí: sin emulgente no hay emulsión estable. Se puede dispersar un líquido en otro por agitación, pero las gotas coalescen de inmediato; el emulgente se ubica en la interfase, baja la tensión interfacial y forma una película que impide la fusión de las gotas. '
   'Los emulgentes pueden ser tensioactivos —aniónicos como los jabones y el laurilsulfato, catiónicos, y no iónicos como los Tween y los Span—; coloides hidrófilos naturales como goma arábiga, tragacanto, gelatina y metilcelulosa, que forman una película alrededor de la gota; o sólidos finamente divididos, como bentonita y Veegum, que se ubican en la interfase. '
   'El HLB o balance hidrófilo-lipófilo ordena a los tensioactivos según el peso relativo de su parte polar y su parte apolar: valores bajos, de 3 a 6, favorecen emulsiones W/O, y valores altos, de 8 a 18, favorecen O/W. Cada aceite tiene un HLB requerido, y mezclando un Span con un Tween se ajusta el HLB de la mezcla como promedio ponderado por la masa de cada uno. Su importancia es que convierte la elección del emulgente en un cálculo en lugar de una prueba y error. '
   'La regla de Bancroft dice que la fase en la que el emulgente es más soluble tiende a ser la fase externa. Es la misma idea vista desde otro lado: un emulgente de HLB alto, más hidrosoluble, da una emulsión de fase externa acuosa.')
it(EM, '¿Cómo se detecta experimentalmente el tipo de emulsión?',
   'Prueba de dilución: la emulsión se diluye con la fase externa. Si se diluye con agua es O/W; si se diluye con aceite, W/O. '
   'Prueba de coloración: un colorante hidrosoluble tiñe toda la emulsión en una O/W y solo las gotas en una W/O; con un colorante liposoluble pasa lo contrario. '
   'Conductividad eléctrica: las O/W conducen porque la fase externa es acuosa; las W/O prácticamente no. '
   'Método de la gota: se coloca una gota de agua y otra de vaselina y se observa cuál se extiende sobre la emulsión. '
   'Plancha caliente: si la gota se evapora, la fase externa es acuosa. '
   'Y la observación por fluorescencia bajo luz ultravioleta.')
it(EM, 'Inestabilidad de las emulsiones: consideraciones y ensayos.',
   'Hay cuatro fenómenos, y conviene distinguir los reversibles de los que no lo son. Cremado: las gotas suben o bajan por diferencia de densidad, según la ley de Stokes; es reversible por agitación y no implica que la emulsión se haya roto. Floculación: las gotas se agregan sin fusionarse, también reversible. Coalescencia: las gotas se fusionan y crecen, y esto ya es irreversible. Ruptura o separación de fases: el final del proceso, con las dos fases separadas. '
   'A eso se suman la inversión de fase, en la que una O/W pasa a W/O, y el deterioro químico o microbiano, que hace necesarios conservadores y antioxidantes. '
   'Ensayos: observación del cremado en el tiempo, tamaño y distribución de gota por microscopía o difracción láser, centrifugación como ensayo acelerado, ciclos de congelamiento y descongelamiento, estabilidad a distintas temperaturas, medición de viscosidad y de pH, y determinación del tipo de emulsión para detectar inversión.')
it(EM, 'Estrategias de formulación y consideraciones para la estabilidad de una emulsión.',
   'Elegir bien el emulgente, ajustando el HLB de la mezcla al HLB requerido del aceite, y usar combinaciones de un tensioactivo hidrosoluble con uno liposoluble, que dan películas interfaciales más resistentes que un solo emulgente. '
   'Reducir el tamaño de gota y hacerlo lo más uniforme posible, con homogeneizador o molino coloidal, porque según Stokes la velocidad de cremado depende del cuadrado del radio. '
   'Acercar las densidades de las dos fases y aumentar la viscosidad de la fase externa con gomas o celulosas, lo que frena el movimiento de las gotas. '
   'Controlar la proporción de fases: por encima de cierto volumen de fase interna el sistema tiende a invertirse. '
   'Y cuidar la estabilidad química y microbiológica: conservador, porque la fase acuosa y muchos emulgentes naturales son buen sustrato, antioxidantes para la fase oleosa y control del pH. '
   'En la preparación clásica con goma arábiga se usan el método continental o de goma seca, con la proporción 4 de aceite : 2 de agua : 1 de goma para el núcleo primario, y el método inglés o de goma húmeda, en el que la goma se disuelve primero en agua y después se agrega el aceite.')

json.dump(d, open(f'site/data/{K}.json', 'w'), ensure_ascii=False)
b = json.load(open('site/bank.json'))
for m in b['materias']:
    if m['key'] == K: m['n'] = len(items); m['nt'] = len(d['teoria'])
json.dump(b, open('site/bank.json', 'w'), ensure_ascii=False)
print(len(items), 'items ·', len(d['teoria']), 'temas')
