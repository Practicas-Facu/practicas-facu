# -*- coding: utf-8 -*-
# Agrega a Farmacotecnia II los cuestionarios orientativos de la cátedra
# (clases 1 a 3 y el de inyectables) de la carpeta «30.Farmacotecnia II» del Drive.
# Los archivos traen solo las consignas, sin respuestas: se resolvieron con la teoría
# que ya está cargada en la materia, que sale de las clases de la misma carpeta.
import json
K = 'ftec2'
d = json.load(open(f'site/data/{K}.json'))
TE, TI, TN, TO = 'Esterilización', 'Inyectables', 'Soluciones nasales y bucales', 'Soluciones oftálmicas y óticas'
SR = 'Cuestionarios orientativos de la cátedra («ESTERILIZACIÓN CUESTIONARIO», «SOLUCIONES PARENTERALES CUESTIONARIO», «CUESTIONARIO SOLUCIONES NASALES BUCALES» y «SOLUCIONES OCULARES Y OTICAS CUESTIONARIO»), carpeta «30.Farmacotecnia II» del Drive'
OJ = 'Consigna textual del cuestionario orientativo de la cátedra. El archivo no trae respuestas: esta resolución la armó Claude con las clases de la misma carpeta.'
items = d['items']
def it(t, q, a, x=None):
    o = {'id': f'f2-{len(items)+1:03d}', 'm': K, 'k': 'open', 't': t, 'q': q, 'a': a, 'src': SR, 'ojo': OJ}
    if x: o['x'] = x
    o['t0'] = t; items.append(o)

# --- Clase 1: esterilización ---
it(TE, 'Diferencia entre antiséptico y desinfectante.',
   'Los dos eliminan microorganismos, pero se diferencian por dónde se aplican: el antiséptico se usa sobre tejidos vivos y el desinfectante sobre objetos y superficies inertes. '
   'Conviene además distinguirlos de esterilizar, que es eliminar toda forma de vida microbiana incluidas las esporas, mientras que desinfectar elimina los patógenos pero no necesariamente las esporas. '
   'Y asepsia es otra cosa: el conjunto de condiciones que evitan la contaminación.')
it(TE, '¿Qué significa esterilizar y qué significan las siglas SAL?',
   'Esterilizar es eliminar o destruir toda forma de vida microbiana, incluidas las esporas. '
   'SAL es el nivel de seguridad de esterilidad (sterility assurance level). Como la muerte microbiana es exponencial, nunca se puede demostrar la ausencia absoluta de microorganismos: lo que se fija es una probabilidad. '
   'El criterio aceptado es un SAL de 10⁻⁶, es decir una probabilidad de una unidad no estéril en un millón.')
it(TE, '¿Por qué es importante esterilizar desde el punto de vista del farmacéutico y bajo qué incumbencia está delegada la práctica?',
   'Porque hay formas farmacéuticas que por su vía de administración salteán las barreras naturales del organismo y tienen que ser estériles: inyectables, oftálmicos, soluciones para hemodiálisis y diálisis, soluciones de irrigación y productos médicos invasivos. '
   'En los inyectables, además, no alcanza con matar las bacterias: no debe haber restos bacterianos, porque las endotoxinas producen fiebre aunque la bacteria esté muerta. '
   'La preparación de estos productos y la garantía del proceso son incumbencia profesional del farmacéutico, que es quien responde por la calidad del preparado.')
it(TE, 'Mencioná tipos, mecanismo de acción y tiempo de al menos tres sistemas de esterilización.',
   'Calor húmedo (autoclave, vapor saturado a presión): mata por desnaturalización y coagulación de proteínas y fusión de los lípidos de membrana; el ciclo de referencia es 121 °C durante 15 a 20 minutos. Es más eficaz que el calor seco a igual temperatura, porque el agua transmite mejor el calor y facilita la desnaturalización. '
   'Calor seco (estufa): actúa por oxidación, necesita más temperatura y más tiempo —del orden de 180 °C durante 2 horas o 160 °C durante 3 horas— y sirve para vidrio, metales, polvos y aceites; a temperaturas altas además despirogeniza. '
   'Óxido de etileno: agente alquilante que necesita humedad y temperatura moderada, con ciclos de varias horas más una aireación posterior obligatoria para eliminar residuos, porque es tóxico e inflamable. '
   'Y como cuarto, la filtración esterilizante con membrana de 0,22 µm, que no mata sino que retiene físicamente los microorganismos, y por eso sirve para soluciones termolábiles y para gases.')
it(TE, '¿A qué se llama estado de plasma?',
   'Es el cuarto estado de la materia: un gas parcialmente ionizado, con iones, electrones libres y radicales. '
   'En esterilización se usa el plasma de peróxido de hidrógeno: el H₂O₂ se vaporiza y se somete a un campo electromagnético que lo lleva a estado de plasma, generando radicales libres que destruyen los componentes celulares del microorganismo. '
   'La ventaja es que trabaja a baja temperatura, lo que lo hace apto para material termolábil, y que al final del ciclo los radicales se recombinan dando agua y oxígeno, así que no deja residuos tóxicos.')
it(TE, '¿Cómo verifico la esterilización?',
   'Con tres niveles de control. Indicadores físicos: los registros de temperatura, presión y tiempo del propio equipo. '
   'Indicadores químicos: cintas y tiras que cambian de color al alcanzar ciertas condiciones; sirven para distinguir lo procesado de lo no procesado, pero no prueban esterilidad. '
   'Indicadores biológicos: esporas de resistencia conocida, que son la prueba más exigente. Se usa Geobacillus stearothermophilus para vapor, Bacillus atrophaeus o subtilis para calor seco y óxido de etileno, y Bacillus pumilus para radiación. '
   'El ensayo de esterilidad del producto terminado, por su parte, no garantiza por sí solo la esterilidad del lote, porque se hace sobre una muestra: la esterilidad se asegura validando el proceso.')
it(TE, '¿Qué implica esterilizar por radiación? Tipos y mecanismos de acción, con ejemplos.',
   'Implica usar energía radiante en lugar de calor, lo que permite tratar material termolábil y además hacerlo en el envase final ya cerrado. '
   'Radiaciones ionizantes: rayos gamma de cobalto-60 y haces de electrones acelerados. Rompen enlaces químicos y generan radicales libres que dañan el ADN y las proteínas del microorganismo. Se usan para descartables plásticos, jeringas, guantes, material quirúrgico y productos médicos. '
   'Radiación no ionizante: la ultravioleta, de alrededor de 254 nm, que actúa formando dímeros de timina en el ADN. Tiene muy poca penetración, así que no esteriliza en profundidad: sirve para superficies y aire, por ejemplo en cabinas de flujo laminar y áreas de llenado.')
it(TE, '¿Por qué es importante la cinética de destrucción bacteriana?',
   'Porque la muerte microbiana sigue una cinética de primer orden: el gráfico del logaritmo de los sobrevivientes contra el tiempo es una recta. '
   'Eso tiene una consecuencia práctica decisiva: la curva nunca corta el eje, así que la población nunca llega matemáticamente a cero y no se puede hablar de esterilidad absoluta, solo de probabilidad. '
   'De ahí sale el concepto de SAL y de ahí sale también que el número de ciclos necesarios dependa de la carga inicial: con 10⁶ microorganismos hacen falta 6 D para llegar a 1 y otros 6 D para llegar a 10⁻⁶. '
   'Por eso controlar la carga biológica previa, el bioburden, es parte del proceso de esterilización y no un trámite aparte.')
it(TE, 'Definí valor D y valor Z.',
   'Valor D o tiempo de reducción decimal: el tiempo necesario, a una temperatura dada, para reducir la población microbiana al 10 %, es decir un ciclo logarítmico. Depende del microorganismo, del medio y de la temperatura. '
   'Valor Z: cuántos grados hay que elevar la temperatura para que el valor D se reduzca a la décima parte. Mide la resistencia térmica del microorganismo, es decir cuán sensible es el proceso a los cambios de temperatura; para el vapor se toma un Z de 10 °C. '
   'Con los dos se construye el F₀, que expresa la letalidad total del proceso en minutos equivalentes a 121 °C.')
it(TE, 'El área de esterilización es un área común. ¿Qué precauciones hay que tomar?',
   'La precaución central es separar los flujos: lo que entra sucio no puede cruzarse con lo que sale estéril. Eso se resuelve con circulación en un solo sentido, zonas diferenciadas de carga y descarga —idealmente con autoclave de doble puerta entre el área sucia y el área limpia— y rotulado que permita distinguir en todo momento el material procesado del no procesado. '
   'Se suma el control del ambiente: limpieza y desinfección con procedimientos escritos, control de personal y vestimenta, registro de cada ciclo con sus indicadores físicos, químicos y biológicos, y almacenamiento del material estéril en condiciones que preserven el envase, porque la esterilidad se pierde si el envase se daña o se moja.')
# --- Clase 2: inyectables ---
it(TI, '¿Qué es un inyectable y qué condiciones debe reunir?',
   'Un inyectable es una preparación estéril destinada a administrarse atravesando la piel o las mucosas. Puede ser solución, emulsión o suspensión lista para usar, un sólido —polvo o liofilizado— que se reconstituye antes de aplicar, o un concentrado que se diluye. '
   'Condiciones: esterilidad; ausencia de pirógenos; ausencia de partículas visibles y control de las subvisibles; isotonía, estricta en grandes volúmenes y en la vía intratecal; pH lo más cercano al fisiológico que permita la estabilidad; dosificación exacta; estabilidad física, química y microbiológica; y que no irrite el sitio de aplicación.')
it(TI, 'Vías de administración de los inyectables: cuidados y consideraciones.',
   'Intravenosa: efecto inmediato, admite grandes volúmenes, pero solo soluciones acuosas o emulsiones muy finas; hay riesgo de extravasación y de embolia, y por eso no se inyectan suspensiones ni vehículos oleosos. '
   'Intramuscular: admite soluciones o suspensiones, acuosas u oleosas, en volúmenes chicos; si un vehículo oleoso entra accidentalmente en un vaso puede provocar embolia, así que se aspira antes de inyectar. '
   'Subcutánea: volúmenes pequeños y absorción más lenta; es la vía de vacunas e insulina. '
   'Intradérmica: volúmenes mínimos, para diagnóstico y pruebas alérgicas. '
   'Y las vías especiales, como la intratecal, donde las exigencias son máximas: isotonía estricta, sin conservadores y sin partículas.')
it(TI, '¿Cómo aseguro la apirogeneidad de un inyectable?',
   'No se puede asegurar al final del proceso, porque los pirógenos —lipopolisacáridos de la pared de las bacterias gram negativas— son termoestables y atraviesan los filtros esterilizantes. Es decir que un producto puede quedar estéril y seguir siendo pirogénico. '
   'Entonces se trabaja desde el origen: agua para inyectables obtenida por destilación u ósmosis inversa y usada recién preparada o conservada a más de 80 °C, materias primas controladas, limpieza del equipamiento y despirogenización del vidrio por calor seco a alta temperatura. '
   'El control final se hace con el ensayo LAL, lisado de amebocitos de Limulus, o con el ensayo de pirógenos en conejos.')
it(TI, '¿Qué importancia tienen el vidrio, los tapones y el lavado de los envases?',
   'El vidrio importa por su composición: el tipo I, borosilicato, es el más resistente al ataque químico y sirve para cualquier inyectable; el tipo II es sódico-cálcico tratado en superficie y se usa para soluciones ácidas o neutras; el tipo III es para polvos y líquidos no acuosos. Un vidrio inadecuado cede alcalinidad a la solución y le cambia el pH. '
   'Los tapones de los viales son de elastómeros, neopreno o butilo, y tienen que ser inertes, no ceder componentes, resistir la esterilización y volver a sellar tras el pinchazo de la aguja. '
   'Los envases se lavan para eliminar partículas, restos de vidrio y, sobre todo, pirógenos, que no se destruyen con el lavado común sino que requieren además la despirogenización por calor seco. '
   'Hay dos fenómenos de interacción a vigilar: el leaching, cesión de componentes del envase al producto, y la sorción, adsorción o absorción del fármaco por el envase.')
it(TI, '¿Cómo se debe formular un inyectable y qué componentes pueden agregarse?',
   'El vehículo de elección es agua para inyectables; para la vía intramuscular pueden usarse aceites vegetales neutros, y como cosolventes propilenglicol o etanol. '
   'Componentes que pueden agregarse: isotonizantes como cloruro de sodio o glucosa; buffers para fijar el pH; antioxidantes y gas inerte en el espacio de cabeza para activos oxidables; secuestrantes como EDTA; y conservadores, pero solo en envases multidosis. '
   'Los conservadores están prohibidos en grandes volúmenes y en la vía intratecal. El criterio general es agregar lo mínimo indispensable: todo lo que se agrega entra directamente al organismo.')
it(TI, '¿A qué llamamos procedimiento aséptico y cuándo se usa?',
   'Es el proceso en el que los componentes se esterilizan por separado —el líquido por filtración de 0,22 µm, los envases y tapones por calor— y el llenado y cierre se hacen en un ambiente estéril clasificado, con flujo laminar, personal entrenado y vestimenta adecuada. '
   'Se usa cuando el producto no tolera la esterilización terminal en el envase final, que es siempre la opción preferida. '
   'La diferencia de fondo es la garantía: en la esterilización terminal el proceso se valida sobre el producto final, mientras que en el aséptico la garantía depende de la validación del conjunto, incluidos los llenados de simulación con medio de cultivo (media fill).')
it(TI, '¿Qué controles de calidad se pueden realizar sobre un inyectable?',
   'Esterilidad, por filtración por membrana o siembra directa. Pirógenos o endotoxinas, por ensayo LAL o en conejos. Partículas: inspección visual al 100 % contra fondo blanco y negro para las visibles, y recuento instrumental para las subvisibles. '
   'Volumen extraíble, que verifica que se pueda sacar la dosis declarada —por eso los envases se llenan con un sobrellenado fijado por farmacopea—. '
   'Y los controles fisicoquímicos habituales: pH, aspecto y transparencia, valoración del principio activo, uniformidad de contenido, y hermeticidad o integridad del cierre.')
# --- Clase 3: nasales y bucales ---
it(TN, '¿Qué mecanismo de absorción tienen las mucosas y con qué tipo de solución resulta eficaz?',
   'Las mucosas son membranas sin la barrera córnea de la piel, permanentemente húmedas y muy vascularizadas, de modo que la absorción es rápida y se produce principalmente por difusión pasiva. '
   'Resultan eficaces las soluciones acuosas, que se absorben mucho mejor que las oleosas. Justamente por eso hay que cuidar la dosis: lo que se aplica para un efecto local puede dar efectos sistémicos. '
   'La sensibilidad no es igual en todas: tomando la nasal como referencia, la ocular y la uretral son dos a cuatro veces más sensibles, y la bucal y la vaginal, la mitad.')
it(TN, 'Características de la mucosa nasal y definición de gota nasal. ¿Qué tipo de vehículo no debe usarse?',
   'La mucosa nasal está muy vascularizada y tapizada por un epitelio ciliado cubierto de moco, que barre las partículas hacia la faringe: es el aclaramiento mucociliar. Los cilios funcionan bien aproximadamente entre 18 y 33 °C y con humedad adecuada. '
   'Una gota nasal es una preparación líquida destinada a instilarse en la fosa nasal, de acción local o sistémica. Debe ser acuosa, isotónica, con pH en torno a 5,5-6,5 y viscosidad compatible con el moco. '
   'No deben usarse vehículos oleosos: frenan el movimiento ciliar y, si se aspiran, pueden llegar a los bronquios y provocar neumonía lipoidea.')
it(TN, 'Mencioná tipos de medicación inhalatoria, sus ventajas y los factores que condicionan el tránsito del medicamento.',
   'Tipos: vahos o nebulizaciones con vapor de agua, para activos volátiles; inhalaciones secas, con mentol o alcanfor; inhalaciones húmedas, con vehículo hidroalcohólico; y aerosoles. '
   'Ventajas: la vía pulmonar evita el primer paso hepático y la degradación gástrica, da acción rápida y permite dosis menores con menos efectos sistémicos cuando la acción buscada es local. '
   'El factor que condiciona el tránsito es el tamaño de partícula: las de alrededor de 1 a 5 µm llegan a las vías respiratorias profundas, las más grandes se depositan en la orofaringe y las más chicas se exhalan. '
   'Influyen además la velocidad y el patrón respiratorio, la humedad, el estado del moco y la higroscopicidad de las partículas.')
it(TN, 'Características de la mucosa bucal. Definí dentífrico líquido, colutorio y elixir dentífrico, y diferenciá buche de gargarismo.',
   'La mucosa bucal está muy vascularizada y la saliva tiene pH cercano a la neutralidad. La zona sublingual es la más permeable: absorbe rápido fármacos liposolubles y evita el primer paso hepático, como la nitroglicerina, la nicotina o los estrógenos. '
   'Dentífrico líquido o elixir dentífrico: solución alcohólica o hidroalcohólica con mentol, timol, esencias y glicerina, que se diluye en agua antes de usar. '
   'Colutorio o enjuague: solución hidroalcohólica antiséptica y aromática de uso directo, contra el mal aliento, con flúor anticaries, clorhexidina o cloruro de cetilpiridinio. '
   'Buche y gargarismo se diferencian por la zona que tratan: el buche actúa en la cavidad bucal y se agita con la boca cerrada, mientras que el gargarismo se lleva a la faringe con la cabeza hacia atrás y aire espirado, sin tragarlo. '
   'Eso se traduce en la formulación: al gargarismo se le da mayor viscosidad para que permanezca más tiempo en contacto con la faringe.')
it(TN, '¿A qué se llama fortalecimiento dentario y qué son las topicaciones? Dé ejemplos.',
   'Fortalecimiento dentario es la acción de reforzar el esmalte, básicamente por aporte de flúor: el ion fluoruro reemplaza al hidroxilo de la hidroxiapatita formando fluorapatita, que es más resistente al ataque ácido de las bacterias de la placa. Se hace con dentífricos fluorados, colutorios con flúor y aplicaciones profesionales. '
   'Las topicaciones son aplicaciones locales de un preparado concentrado sobre un punto determinado de la mucosa, con pincel, hisopo o torunda, para una acción intensa y limitada a esa zona: por ejemplo, violeta de genciana o nistatina en muguet, flúor en gel sobre el esmalte, o antisépticos sobre una lesión bucal.')
# --- Clase 3 bis: oculares y óticas ---
it(TO, 'Características de la mucosa ocular y de la mucosa ótica.',
   'La mucosa ocular es la más sensible de todas: cualquier irritación aumenta el lagrimeo, que arrastra el fármaco y acorta el contacto, y una contaminación —sobre todo con Pseudomonas aeruginosa— puede provocar pérdida de la visión en uno o dos días. Está protegida por la lágrima, que equivale a NaCl 0,9 % y tiene pH cercano a 7,4 con poca capacidad buffer. '
   'El oído externo, en cambio, está revestido por piel con glándulas ceruminosas, no es una mucosa en sentido estricto, y su pH es ácido. Eso cambia por completo los requisitos: el conducto auditivo externo tolera vehículos viscosos y no exige esterilidad mientras el tímpano esté íntegro.')
it(TO, 'Diferenciá isotonía de isoionía. ¿Cuáles son las condiciones generales de los preparados para mucosas?',
   'Isotonía es igualdad de presión osmótica con el líquido fisiológico, independientemente de qué solutos la produzcan. Isoionía es igualdad de composición iónica, es decir que estén los mismos iones y en proporciones fisiológicas, como en la solución de Ringer. Una solución de glucosa puede ser isotónica sin ser isoiónica. '
   'Las condiciones generales de los preparados para mucosas son seis: isotonía, isohidria —pH compatible con la secreción—, isoionía, isotermia, eucoloidalidad —viscosidad y estado coloidal compatibles con el moco— y baja irritación, a lo que se suman estabilidad y, según el caso, esterilidad.')
it(TO, 'Definí colirio. ¿Qué condiciones deben reunir los preparados oftálmicos y qué ventajas y desventajas tienen?',
   'Un colirio es una preparación estéril destinada a instilarse en el saco conjuntival; puede ser solución, suspensión, pomada o inserto. Se rotula como «colirio» o «gotas oftálmicas». '
   'Condiciones: esterilidad, ausencia de partículas, isotonía aproximada, pH tolerable y estable, conservador en los multidosis, viscosidad adecuada y envase que preserve la esterilidad. Una vez abierto se usa como máximo unos 30 días. '
   'Ventajas: aplicación directa en el sitio de acción, efecto rápido, dosis bajas y pocos efectos sistémicos, fácil administración por el propio paciente. '
   'Desventajas: el tiempo de contacto es muy corto porque la lágrima arrastra el preparado, la biodisponibilidad es baja, la técnica de instilación suele ser incorrecta y el riesgo de contaminación del frasco en uso es alto.')
it(TO, '¿Cómo formulo un preparado oftálmico? ¿Qué tipo de agua uso y por qué? ¿Cuáles son sus componentes?',
   'Se disuelven los componentes en agua para inyectables, en el orden adecuado, se filtra por membrana de 0,22 µm en flujo laminar y se llena en envases estériles; si el producto lo tolera, se esteriliza en autoclave en el envase final. Los derivados de celulosa se dispersan y esterilizan por separado y se incorporan después. '
   'El agua debe ser agua para inyectables porque el preparado tiene que ser estéril y apirógeno: el ojo lesionado o intervenido quirúrgicamente se comporta como una vía parenteral. '
   'Componentes: principio activo, vehículo acuoso, isotonizante, buffer, conservador en multidosis, agente de viscosidad, antioxidantes y secuestrantes cuando el activo lo requiere.')
it(TO, 'Mencioná métodos para regular el pH y la isotonía de un colirio.',
   'Para el pH se usan sistemas buffer: ácido bórico, de pH cercano a 5; Sørensen de fosfatos, que cubre de 5,9 a 8,0; Gifford, de ácido bórico y carbonato; Palitzsch y Atkins-Pantin, de bórico y borato; y mezclas de acetato y borato. '
   'La elección es siempre un compromiso: la lágrima tiene pH 7,4 y poca capacidad buffer, pero muchos activos, como las sales de alcaloides y la pilocarpina, son más estables en medio ácido, cerca de pH 5. '
   'Para la isotonía hay tres métodos. Por descenso crioscópico: la lágrima da −0,52 °C y el agregado debe completar esa diferencia; por ejemplo, el ácido bórico al 1 % aporta −0,29 °C y faltan −0,23 °C, que se cubren con unos 0,4 % de NaCl. '
   'Por equivalente de NaCl: E es la cantidad de cloruro de sodio osmóticamente equivalente a 1 g de la droga, y se le resta al 0,9 % lo que aporta la droga. '
   'Y por el método de Sprowls o White-Vincent, que calcula el volumen de agua necesario para que la droga forme por sí sola una solución isotónica, y después se completa con solución isotónica.',
   'El ojo tolera aproximadamente de NaCl 0,6 % a 2 %, y tolera mejor lo hipertónico que lo hipotónico. Los colirios para ojo lesionado o cirugía deben ser estrictamente isotónicos.')
it(TO, '¿Por qué es importante evaluar la viscosidad en un preparado oftálmico?',
   'Porque la viscosidad decide cuánto tiempo el fármaco permanece en contacto con la córnea, que es el factor limitante de la biodisponibilidad ocular: la lágrima arrastra el colirio en pocos minutos. '
   'Aumentarla mejora la distribución sobre la superficie, reduce el arrastre y prolonga el contacto. El rango útil va de 15 a 40 cP, con un valor de referencia cercano a 25: por debajo no se gana contacto y por encima molesta, produce visión borrosa y puede estimular el lagrimeo, que es contraproducente. '
   'Los agentes que se usan son HPMC, la más empleada porque da soluciones transparentes; metilcelulosa, que tiene el inconveniente de precipitar al calentar; alcohol polivinílico; PVP; PEG; y carbómeros bioadhesivos.')
it(TO, '¿Qué condiciones deben reunir los conservadores de un colirio y cuáles se usan?',
   'Deben ser eficaces a baja concentración y de espectro amplio, con actividad asegurada frente a Pseudomonas aeruginosa, que es el germen crítico en oftalmología; no irritantes ni sensibilizantes; estables y compatibles con el resto de la fórmula y con el envase; y de acción rápida, para proteger el contenido entre una aplicación y otra. '
   'Los más usados: cloruro de benzalconio al 0,01-0,02 %, solo o con EDTA, que es el de elección aunque es incompatible con aniónicos y con algunos tensioactivos; clorobutanol; mercuriales como timerosal y nitrato de fenilmercurio; clorhexidina; y parabenos. '
   'No se usan conservadores en preparados para ojo lesionado, en cirugía ni en los de uso intraocular: ahí la presentación es monodosis.')
it(TO, '¿Qué tipos de envases se usan para colirios y qué consideraciones tienen?',
   'Frascos goteros de polietileno de baja densidad: son los más comunes, pero son permeables a los gases y pueden ceder componentes al preparado o absorber componentes de él. '
   'Frascos de vidrio neutro, en ámbar si el activo es fotosensible. '
   'Y envases monodosis, que son la alternativa cuando no se pueden usar conservadores. '
   'La consideración general es que el envase tiene que preservar la esterilidad durante todo el uso, y que el gotero debe entregar un volumen de gota razonable, porque el saco conjuntival retiene mucho menos que lo que entrega una gota común.')
it(TO, '¿Se pueden formular tópicamente preparados para el oído medio? Justificá. ¿Qué vehículo se usa para el oído externo?',
   'No por vía tópica mientras el tímpano esté íntegro, porque la membrana timpánica separa el conducto auditivo externo del oído medio y el preparado instilado no la atraviesa: lo que se aplica en el conducto actúa solo sobre el oído externo. '
   'Si el tímpano está perforado la situación cambia, pero entonces el preparado alcanza el oído medio y debe ser estéril, sin conservadores potencialmente ototóxicos y sin vehículos viscosos; por eso las gotas óticas comunes están contraindicadas con tímpano perforado, salvo indicación expresa. '
   'Para el oído externo se usan vehículos viscosos como la glicerina y el propilenglicol, que aumentan el tiempo de contacto con el conducto, tienen cierta acción higroscópica y son bien tolerados por la piel del conducto.')
it(TO, 'Definí medicación ótica y mencioná los controles de calidad del preparado.',
   'Medicación ótica es toda preparación destinada a aplicarse en el oído, en general en el conducto auditivo externo, con fines de limpieza del cerumen, antisepsia, analgesia o tratamiento antiinflamatorio y antiinfeccioso local. '
   'Controles de calidad: aspecto y transparencia, pH, viscosidad, valoración del principio activo, uniformidad de contenido y volumen, hermeticidad del envase, estabilidad y ensayo de eficacia del conservador. '
   'La esterilidad se exige cuando el preparado puede alcanzar el oído medio, es decir con tímpano perforado o en el posoperatorio; en los colirios, en cambio, la esterilidad y la ausencia de partículas son exigencia en todos los casos.')

json.dump(d, open(f'site/data/{K}.json', 'w'), ensure_ascii=False)
b = json.load(open('site/bank.json'))
for m in b['materias']:
    if m['key'] == K: m['n'] = len(items); m['nt'] = len(d['teoria'])
json.dump(b, open('site/bank.json', 'w'), ensure_ascii=False)
print(len(items), 'items ·', len(d['teoria']), 'temas')
