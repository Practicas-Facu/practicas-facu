# -*- coding: utf-8 -*-
# Homeopatía (materia extra, no está en el plan de Farmacia)
# Fuente: carpeta «Homeopatia» del Drive: «CARPETA HOMEOPATIA – ARACAMA JAVIER.pdf» (8 pág.),
# «RESUMEN SEGUNDO PARCIAL.doc», «FARMACOPEAs.doc», «PARCIAL.doc» (enunciados de dos parciales, sin respuestas),
# más las clases en .ppt de 2013 y las fotos de diapositivas.
import json
K = 'homeo'
T = {
 'pri': 'Principios y leyes de la homeopatía',
 'lab': 'Habilitación del laboratorio homeopático',
 'mp': 'Materias primas: sarcodes, nosodes, organoterápicos y bioterápicos',
 'tm': 'Tinturas madres y fuerza medicamentosa',
 'din': 'Dinamizaciones: escalas y métodos',
 'fcop': 'Farmacopeas homeopáticas comparadas',
 'ffi': 'Formas farmacéuticas de uso interno',
 'ffe': 'Fórmulas de uso externo',
 'af': 'Atención farmacéutica en homeopatía',
}
teoria = [
 {'t': T['pri'], 'tit': 'Definición y las cuatro leyes', 'tb': [], 'p': [
  'La homeopatía es el arte y la ciencia de tratar las enfermedades con una sustancia diluida y dinamizada que, administrada al hombre sano, produce los mismos síntomas que la enfermedad a tratar. Se basa en leyes y principios naturales con coherencia doctrinaria, recogidos en el Organon de Hahnemann. Para Hahnemann la enfermedad es el resultado de la alteración de la fuerza vital.',
  'Primer principio, similitud: todo medicamento capaz de despertar en el hombre sano determinados síntomas es capaz, diluido y dinamizado, de curar los síntomas semejantes que se presentan espontáneamente en el individuo enfermo.',
  'Segundo principio, experimentación en el hombre sano o patogenesia: con la experimentación en el hombre sano se determina si existe una modificación del equilibrio funcional, cuáles son los órganos afectados y qué cambios se ponen de manifiesto. La metodología incluye el tipo de ensayo, el soporte laboratorial, la ficha de observación, la posología y vía de administración, el acompañamiento de los efectos y la duración de la experimentación; los resultados exigen evaluación y tabulación, un plan de evaluación estadística y confidencialidad de los datos.',
  'Tercer principio, dosis mínima: para estudiar el efecto puro, es decir el efecto dinámico y no el tóxico del medicamento, había que diluirlo para restarle toxicidad, y para eso Hahnemann creó su método de dilución y dinamización.',
  'Cuarto principio, unidad de remedio o medicamento único: en cada caso particular debe emplearse un solo medicamento por vez, aquel que es el más semejante por sus síntomas a las manifestaciones del enfermo.']},
 {'t': T['lab'], 'tit': 'Qué exige la reglamentación nacional', 'tb': [], 'p': [
  'El marco normativo es la Ley Nacional 17.565 y su decreto reglamentario 7.123. El texto dice que las farmacias que preparen recetas homeopáticas deberán poseer un laboratorio separado del resto de los ambientes, adecuadamente iluminado, con piso de mosaico, superficie mínima de 8 m², mesadas recubiertas de mármol, vidrio, azulejo o cualquier otra superficie lisa, impermeable y de fácil limpieza, y una pileta con su correspondiente friso de azulejos. Hace falta además un ejemplar de la farmacopea utilizada, y el instrumental y el petitorio correspondientes.',
  'Cuatro puntos para tener claros sobre la legislación: se refiere exclusivamente a la habilitación del laboratorio homeopático; reconoce a la farmacia como único lugar habilitado para preparar recetas homeopáticas y al farmacéutico como único profesional habilitado para elaborarlas; no contempla la elaboración de medicamentos homeopáticos a nivel industrial; y no existe legislación sobre la prescripción, aunque se entiende que los profesionales habilitados son médicos, veterinarios y odontólogos, previa capacitación en entidades privadas, porque esos conocimientos no se adquieren en las universidades.',
  'Las condiciones del ambiente: seco, ventilado e iluminado y libre de polvo. La ventilación puede ser natural, con ventanas con telas protectoras, o artificial por aire acondicionado. La iluminación natural no debe incidir directamente sobre las mesadas, el lugar de manipulación ni el stock de medicamentos; la artificial puede ser incandescente o fluorescente. El mobiliario debe ser liso, resistente, impermeable y de fácil limpieza, y para la limpieza de pisos y paredes se usan productos que no dejen residuos ni olores fuertes.',
  'El instrumental es variado y depende de las necesidades del laboratorio, pero no debe ceder partículas ni material de su composición al medicamento y debe resistir altas temperaturas, es decir 180 °C durante 30 minutos por calor seco o 120 °C durante 30 minutos por calor húmedo. Se incluyen embudos de vidrio o porcelana, probetas y pipetas de vidrio, cuchillos y tablas de madera dura, lisa y sin olores para cortar y picar hierbas, tamices de crin o de seda, morteros de porcelana o vidrio, estufa de secado y esterilización, destilador o purificador de agua y dinamizador de fluxión continua.',
  'Para los envases se usa vidrio incoloro con protección de la luz o vidrio color ámbar. El Manual de Normas Técnicas para la farmacia homeopática de Brasil permite envases de polietileno de alta densidad y polipropileno, pero en Argentina eso no está permitido.',
  'El farmacéutico es el responsable de la supervisión de las tareas y debe estar especializado en homeopatía, acreditando sus conocimientos con cursos de universidades o entidades de prestigio. El personal recibe entrenamiento previo y actualizaciones continuas, cumple las buenas prácticas de elaboración y las normas de higiene, viste chaqueta o guardapolvo con el cabello recogido, usa cofia, guantes y barbijo, no puede usar perfumes ni desodorantes fuertes y tiene prohibido comer, beber o fumar en el laboratorio.']},
 {'t': T['mp'], 'tit': 'De dónde salen las drogas homeopáticas', 'tb': [], 'p': [
  'Las drogas pueden ser vegetales, animales, minerales o sintéticas. El Organon es exigente con su estado: el parágrafo 266 dice que las sustancias del reino animal y vegetal gozan de todas sus propiedades farmacodinámicas solamente al estado crudo, y el parágrafo 268 que, en cuanto a las plantas, cortezas, granos y raíces exóticas que no se puedan obtener frescas, un médico sabio y prudente no las aceptará jamás en forma pulverizada: es esencial verlas al estado bruto, y no en polvo, para convencerse de su autenticidad.',
  'En las drogas vegetales la farmacopea indica la parte de la planta a utilizar, los productos deben estar taxonómicamente bien determinados y la recolección es clave, porque en toda planta la composición química y la acción medicamentosa no son uniformes. Los vegetales frescos, plantas completas, flores recién cortadas y raíces, se emplean de inmediato para evitar el deterioro; los vegetales secos aromáticos se mantienen aislados, en cajas cerradas.',
  'Las drogas animales pueden ser animales completos o partes, suministrados por empresas especializadas y sometidos a todos los controles, seleccionando animales sanos y bien desarrollados; o cepas orgánicas, preparaciones de órganos frescos de animales sanos, en general cerdo.',
  'En las drogas minerales y químicas se trabaja con sustancias naturales y con productos químicos simples o complejos, clasificados por su grado de disolución en solubles e insolubles; conviene usar sales cristalizadas y hay que hacer controles analíticos cualitativos y ensayos de pureza y valoración. Dos ejemplos clásicos: la calcárea carbónica proviene del raspado de la cara interior de la valva de la ostra, y el natrum muriaticum es el obtenido del mar.',
  'Los sarcodes son los medicamentos que provienen de secreciones normales o fisiológicas. Los nosodes son los que provienen de secreciones patológicas, bacterias o sus toxinas y partes de órganos enfermos, tanto animales como vegetales.',
  'La organoterapia es un sistema terapéutico que trata al órgano enfermo administrando su homólogo sano, diluido y dinamizado, para estimular o regular un funcionamiento debilitado; el ejemplo típico es el páncreas en la diabetes. Usa el principio del órgano idéntico, no el de la similitud, y emplea órganos de animales sanos. Administrados en dosis infinitesimales provocan una reacción de activación del órgano específico y no actúan sobre otros órganos. La regla de potencias es que la dilución baja, 4 o 5 CH, estimula, y la más alta, 9 CH, disminuye la actividad.',
  'Los bioterápicos se obtienen de productos de origen microbiano no químicamente definidos, secreciones o excreciones patológicas y productos microbianos alergénicos de tejidos animales o vegetales. Aunque su preparación responde a los principios hahnemannianos de dilución y potenciación, su utilización no obedece al principio de la similitud. Son un recurso terapéutico para incentivar la acción biológica del medicamento y activar las defensas inmunológicas. Se clasifican en bioterápicos del Codex, obtenidos de sueros, vacunas, toxinas, anatoxinas y virus inscriptos en la Farmacopea Francesa y preparados en laboratorios especializados, que se conservan al abrigo de la luz; bioterápicos simples, preparados a partir de cultivos microbianos puros, atenuados en condiciones determinadas y liofilizados tras aislar e identificar los gérmenes; y bioterápicos complejos, definidos por su método de obtención o su modo de preparación.']},
 {'t': T['tm'], 'tit': 'Tintura madre, fuerza medicamentosa y métodos de obtención', 'tb': [], 'p': [
  'Una tintura es una forma farmacéutica líquida constituida por una solución extractiva preparada con drogas vegetales o animales y alcohol solo o asociado con agua y/o glicerina. Hahnemann lo dijo así: para extraer las sustancias activas de las plantas indígenas que se pueden obtener frescas, el procedimiento más perfecto y seguro consiste en exprimir el jugo de la planta fresca y mezclarlo inmediatamente en partes iguales con alcohol de 95°.',
  'La fuerza medicamentosa es la cantidad de jugo que se puede extraer de una planta fresca, y es la que determina la relación droga-vehículo de la tintura. En la regla 1 de Schwabe, por ejemplo, la tintura es mitad jugo y mitad alcohol, así que la fuerza medicamentosa es 1/2 o 50 %.',
  'Los métodos operativos para preparar la tintura madre son la maceración de plantas frescas, teniendo en cuenta el vehículo y las condiciones; la maceración de plantas secas, que es la que más se hace en farmacia; la expresión más maceración, donde el jugo se guarda 24 horas con 20 % de alcohol; la maceración más lixiviación; y el empleo de plantas estabilizadas, tratadas con alcohol a altas temperaturas. Las dos últimas no se usan en farmacia.']},
 {'t': T['din'], 'tit': 'Dilución, atenuación y dinamización', 'tb': [], 'p': [
  'Conviene separar tres términos que se confunden. Dilución implica disolver una sustancia sólida o líquida en un vehículo, dando una solución de concentración determinada. Atenuación es el pasaje de una dilución a otra en la que el soluto disminuye en progresión geométrica respecto del vehículo, según una escala determinada. Dinamización, según Sandoval, es el desarrollo de fuerza medicamentosa por medio de la sucusión en los líquidos y del frote en las trituraciones para sólidos. El número de atenuaciones es el grado de dinamización.',
  'La sucusión son golpes secos al frasco, siempre con la misma fuerza, sobre una superficie elástica. Así, la dinamización líquida es atenuación más sucusión y la dinamización sólida es atenuación más frote. En el Organon, Hahnemann habla de dilución hasta la 5.ª edición y de dinamización a partir de la 6.ª, en el parágrafo 128.',
  'Las escalas son tres. Centesimal, con factor medicamentoso 1/100: cada dinamización contiene 100 veces menos droga que la inmediata anterior. Decimal, 1/10, difundida por Hering en América y después en Europa. Y cincuentamilesimal o LM, 1/50.000, que Hahnemann introduce a partir de la 6.ª edición del Organon.',
  'Un detalle que suele preguntarse: la 2C y la 4D dan la misma dilución matemática, 1/10.000, pero no son equivalentes energéticamente, porque el número de atenuaciones y de sucusiones es distinto.',
  'Hay tres métodos de preparación. El de Hahnemann o pluralidad de frascos es exacto, se hace manualmente con un frasco por cada potencia y llega hasta la 30 CH. El de Korsakov o frasco único es inexacto, se hace manualmente hasta la 200 partiendo de la 30 CH y todo en un solo frasco: 1 parte de la 30 CH, hasta la primera marca del frasco, más 99 de vehículo hasta la segunda marca; se vacía hasta la marca, se vuelve a llenar con vehículo y así se obtiene la potencia siguiente. El método mecánico o de fluxión continua se usa a partir de la potencia 200 y trabaja a flujo constante.',
  'Los vehículos son alcohol y agua destilada en distintas proporciones, y varían según la solubilidad de la droga, evitando precipitaciones en las bajas potencias: la droga insoluble en alcohol va en agua destilada y la insoluble en agua, en alcohol puro; la graduación alcohólica habitual es de 70 a 80 %. Para la tintura madre se usa la misma graduación alcohólica en las primeras dinamizaciones.',
  'Las dinamizaciones se conservan en envases de cierre hermético, protegidas de la luz, del calor y del polvo atmosférico, y así no pierden sus propiedades dinámicas. Sus alteraciones son cuatro: evaporación del alcohol, que vuelve acuosa la solución sin que pierda su acción, aunque las bajas potencias pueden precipitar; fermentación de esa solución acuosa una vez evaporado el alcohol; humedad, que favorece la formación de hongos entre la tapa y la boca del frasco y da olor a humedad a las trituraciones; y calor seco a altas temperaturas, que destruye las dinamizaciones. En cualquiera de estos casos se descarta la dinamización afectada.',
  'Las trituraciones se usan para sustancias sólidas secas y pulverizadas de origen animal, vegetal o mineral, y para sustancias líquidas que no pueden tratarse con agua y alcohol. Se trabaja en escala centesimal o decimal, con lactosa como vehículo.']},
 {'t': T['fcop'], 'tit': 'Las farmacopeas homeopáticas comparadas', 'tb': [], 'p': [
  'La farmacopea alemana de Willmar Schwabe es la que más sigue a Hahnemann y hace 10 sucusiones. Considera unidad medicamentosa al jugo contenido en las plantas frescas, igual que Hahnemann cuando trabaja con plantas verdes, así que su primera misión es obtener la mayor cantidad posible de jugo para preparar los extractos siempre con una cantidad determinada e idéntica.',
  'Schwabe organiza el trabajo en nueve reglas. Las reglas 1, 2 y 3 son para plantas frescas y la 4 para plantas secas y drogas animales. Si al exprimir se obtiene 60 % de jugo o más y la planta no tiene resinas, aceites etéreos ni sustancias alcanforadas, se usa la regla 1. Si tiene esas sustancias o si no se llega al 60 %, hay que hacer la determinación cuantitativa del jugo con la fórmula X = (A × 100) / (100 − B), donde A es la humedad y B el porcentaje de residuo seco del jugo: si X es mayor al 70 % y no hay resinas, aceites ni alcanforados se usa la regla 2, y si no llega al 70 % o los contiene, la regla 3.',
  'Las relaciones son: regla 1, partes iguales de jugo exprimido y alcohol de 90 %, fuerza medicamentosa 1/2; regla 2, partes iguales de jugo resultante y alcohol de 90 %, también 1/2; regla 3, una parte en peso de jugo resultante y dos de alcohol de 90 %, fuerza medicamentosa 1/3; regla 4, tinturas con 10 partes en peso de alcohol, fuerza medicamentosa 1/10. Las reglas 5 y 6 son soluciones acuosas y alcohólicas (1 en 10 o 1 en 100) y las reglas 7, 8 y 9 son trituraciones: de sustancias secas, de sustancias líquidas y preparadas con tinturas madres.',
  'La primera dinamización depende de la fuerza medicamentosa de la tintura. Con la regla 1 la 1C se hace con 2 partes más 98 de vehículo y 10 diluciones, y recién la 2C vuelve a lo normal, 1 parte de la 1C más 99 de vehículo; la 1D es 2 partes más 8 de vehículo y la 2D, 1 parte más 9. Con la regla 3, la 1C es 3 partes más 97 de vehículo y la 1D, 3 partes más 7. Para uso externo, la regla 1 usa 1 parte de tintura madre más 1,5 de alcohol al 45 %, y la regla 3, 1,5 partes de tintura madre más 1 parte de alcohol al 60 %.',
  'La farmacopea de Estados Unidos prepara todo igual, sin distinguir planta seca de fresca, considera la tintura madre como primera decimal, trabaja al 10 % de residuo seco calculado en planta fresca (equivalente al cuarto grupo de Schwabe) y realiza 100 sucusiones. Hay que tener en cuenta la humedad, la cantidad de droga seca en relación con la fresca y la composición del vehículo de maceración.',
  'La farmacopea brasileña considera la tintura madre como unidad de sustancia y punto de partida de las dinamizaciones siguientes, trabaja también al 10 % de residuo seco calculado en planta fresca y realiza 100 sucusiones entre pasajes en su 2.ª edición.',
  'La Farmacopea Homeopática Argentina toma como punto de partida una tintura madre de origen vegetal al 10 % de residuo seco calculado como planta seca; las tinturas de origen animal son al 5 %, es decir 1/20. Hace 10 sucusiones en las escalas decimal y centesimal y 100 en la cincuentamilesimal.',
  'La división clave para los parciales: consideran la tintura madre como primera decimal la farmacopea de Estados Unidos y la de Schwabe en su cuarto grupo; consideran la tintura madre como unidad de sustancia y punto de partida la brasileña y la Farmacopea Homeopática Argentina.']},
 {'t': T['ffi'], 'tit': 'Formas farmacéuticas de uso interno', 'tb': [], 'p': [
  'Gotas: se dispensan con pipeta y el vehículo es agua alcoholizada al 20 %, o lo que indique el médico. La dinamización es al 1 % en centesimal, una gota en 5 mL, o al 10 % en decimal, diez gotas en 5 mL, según la escala. Si hay tintura madre el vehículo pasa a alcohol al 45 %, para que no precipite.',
  'Hasta la 30 CH y con monodroga se trabaja con la potencia anterior, formando in situ la potencia indicada, y después se hacen las 10 sucusiones. Si hay dos drogas se trabaja con la misma potencia indicada y no se hacen sucusiones, para evitar la contaminación energética. De la 30 CH en adelante se usa Korsakov: se parte de la dinamización indicada y no se hacen sucusiones.',
  'En la escala LM o plus se usa siempre un glóbulo hahnemanniano, o lo que indique el médico, con alcohol al 5 % como vehículo, y se usa un frasco más grande que el indicado.',
  'Bebidas: igual que las gotas pero con agua alcoholizada al 5 % como vehículo. Ampollas bebibles: la más común es de 5 mL y se preparan igual que las bebidas, una por una. Por ejemplo, para árnica 6 en diez ampollas bebibles se toma, para cada ampolla, una gota de la 5 CH, se lleva a 5 mL con alcohol al 5 %, se hacen las 10 sucusiones y se envasa. En el caso de la LM hay que hacer ampolla por ampolla, con un glóbulo en el volumen de alcohol al 5 % y sin sucusiones.',
  'Papeles: son polvos monodosis de administración sublingual, con lactosa 0,50 g como vehículo, embebida con una gota de dinamización por papel o con trituración pura. Si la sustancia es insoluble se toman directamente 0,5 g del insoluble por papel, una cucharita al ras, sin contar los 0,5 g de lactosa.',
  'Polvos: son multidosis, con lactosa como vehículo, embebida a razón de una gota por gramo de lactosa, o con trituración pura. Por ejemplo, Lycopodium 30 en polvo por 50 g: 50 gotas de la 30 CH sobre 50 g de lactosa, se mezcla y se pasa por pilón.',
  'Glóbulos: el vehículo son glóbulos inertes de sacarosa y se embeben con dinamización al 1 %, una gota cada 5 mL, sin importar la escala, porque en los sólidos siempre es al 1 %. En monodosis va una gota por tubo, sobre una bandeja de papel; en multidosis se usan frascos de 15 o 30 g.',
  'Tabletas: si la potencia es baja e insoluble se hace por trituración, con una granulación, lubricante y azúcar impalpable para mejorar el gusto. Si la potencia ya es soluble se hacen embebidas, humectando con la dinamización: en tabletas de 0,10 g, una gota por gramo; en tabletas de 0,25 o 0,50 g, una gota por tableta.']},
 {'t': T['ffe'], 'tit': 'Fórmulas de uso externo', 'tb': [], 'p': [
  'En las fórmulas de uso externo no se tienen en cuenta las escalas en las mezclas: las dinamizaciones al 1 % se calculan sobre la cantidad total y no con la regla de una gota cada 5 mL.',
  'Lociones: vehículo alcohol al 60 %, dinamización al 1 % y tintura madre al 5 %. Por ejemplo, caléndula 30 en loción de 100 cc: 1 cc de la 30, que es el 1 %, llevado a 100 cc con alcohol al 60 %.',
  'Aceites: el vehículo es aceite vegetal, de girasol o de oliva, y el principio activo es material vegetal seco. Es una forma líquida oleosa obtenida por la acción de un aceite vegetal sobre una droga seca. Por ejemplo, árnica al 5 %: 5 g de flores de árnica humectadas con alcoholes y aceites, cocimiento a 70 °C durante una hora, enfriado, filtrado y prensado.',
  'Gotas nasales: vehículo solución fisiológica, dinamización al 1 % a partir de la 2C o la 3X, preparando esas potencias con agua destilada en el último paso. Gotas óticas: vehículo solución hidrogliceroalcohólica, dinamización al 1 %.',
  'Colirios: vehículo solución fisiológica estéril, dinamización al 1 % a partir de la 2C o la 3X, con agua destilada en el último paso. Acá todo se trabaja en forma estéril: filtro estéril, vehículo estéril y trabajo estéril con mechero.',
  'Pomadas: vehículo vaselina y lanolina en partes iguales, dinamización al 1 % y tintura madre al 5 %. Cremas: vehículo emulsión de aceite en agua, dinamización 1 % (1 mL) y tintura madre 5 mL. Geles: dispersiones de polímeros en agua, dinamización 1 % y tintura madre 5 %. Óvulos: glicerina solidificada de la Farmacopea Argentina 6.ª edición, es decir 70 % de glicerina, 10 % de gelatina y 20 % de agua. Supositorios: manteca de cacao, que funde a 35-37 °C, o masa para supositorio, con dinamización al 1 % y tintura madre al 5 %.']},
 {'t': T['af'], 'tit': 'Atención farmacéutica: las preguntas del mostrador', 'tb': [], 'p': [
  '¿El medicamento es un placebo? El permanente no es un placebo que no tenga nada: es la dosis de mantenimiento del medicamento de fondo.',
  'No hay equivalencias entre gotas y glóbulos. Sí se pueden considerar equivalentes el papel y la dosis, porque en cada papel va una gota.',
  'Si el paciente quiere cambiar la forma farmacéutica, el farmacéutico se la puede preparar siempre que sea soluble, pero el paciente tiene que consultarle al médico cómo tomarla.',
  'La homeopatía no es para adelgazar. Las tabletas con color no son homeopáticas.',
  'El vencimiento es de aproximadamente dos años, siempre que se haya conservado adecuadamente; en homeopatía se puede tomar hasta ahí, pero no debe pasar de los dos años.',
  'En las recetas siempre se debe especificar el vehículo, la potencia y cuánto se va a tomar de la dinamización.',
  'En pediatría y en uso veterinario se usa agua en lugar de alcohol como vehículo, pero entonces la vida útil es de una semana a quince días en la heladera.',
  'Una potencia más alta no es más fuerte: está más dinamizada y es más energética, tiene un nivel de energía diferente.']},
]
SR = 'Carpeta de Homeopatía (Javier Aracama), «RESUMEN SEGUNDO PARCIAL» y «FARMACOPEAs» de la carpeta «Homeopatia» del Drive'
SP = 'Enunciado del archivo «PARCIAL.doc» de la carpeta «Homeopatia» del Drive'
OJ = 'No salió de un parcial: es una pregunta de práctica que armó Claude con el material de la cátedra.'
OP = 'El archivo trae los enunciados de los dos parciales pero no las respuestas: esta resolución la armó Claude con la carpeta de la materia.'
items = []
def it(k, tk, q, ex=None, **kw):
    x = {'id': f'ho-{len(items)+1:03d}', 'm': K, 'k': k, 't': T[tk], 'q': q,
         'src': SP if ex else SR, 'ojo': OP if ex else OJ}
    x.update(kw); x['t0'] = x['t']; items.append(x)

# --- enunciados del PARCIAL.doc ---
it('open', 'pri', 'Describir medicamento único.', ex=1,
   a='Es el cuarto principio de la homeopatía, también llamado unidad de remedio: en cada caso particular debe emplearse un solo medicamento por vez, '
     'aquel que resulte el más semejante por sus síntomas al conjunto de manifestaciones del enfermo. '
     'La razón es doctrinaria y práctica a la vez: la similitud se establece entre la totalidad sintomática del paciente y la patogenesia de un medicamento, '
     'y si se administran varios a la vez deja de poder atribuirse la respuesta a uno de ellos, con lo que la experiencia clínica pierde valor y la prescripción deja de ser homeopática.')
it('open', 'lab', 'Habilitación de laboratorio homeopático.', ex=1,
   a='Marco legal: Ley Nacional 17.565 y decreto reglamentario 7.123. Exigen que la farmacia que prepare recetas homeopáticas tenga un laboratorio separado del resto de los ambientes, '
     'adecuadamente iluminado, con piso de mosaico, superficie mínima de 8 m², mesadas recubiertas de mármol, vidrio, azulejo u otra superficie lisa, impermeable y de fácil limpieza, '
     'y una pileta con su friso de azulejos. Además hace falta el instrumental y el petitorio correspondientes y un ejemplar de la farmacopea utilizada. '
     'Cuatro aclaraciones: la legislación se refiere exclusivamente a la habilitación del laboratorio; la farmacia es el único lugar habilitado para preparar recetas homeopáticas y el farmacéutico el único profesional habilitado; '
     'no se contempla la elaboración industrial; y no hay legislación sobre la prescripción, aunque se entiende que pueden prescribir médicos, veterinarios y odontólogos con capacitación previa en entidades privadas.')
it('vf', 'din', 'La escala LM data del Organon, 6.ª edición.', ex=1, c=True, a='Verdadero',
   w='La escala cincuentamilesimal (1/50.000) la introduce Hahnemann a partir de la 6.ª edición del Organon, que es también donde pasa a hablar de dinamización y no solo de dilución (parágrafo 128).')
it('vf', 'din', 'Las dinamizaciones hahnemannianas son exactas y llegan hasta la 200 C.', ex=1, c=False, a='Falso',
   w='Son exactas, sí, pero el método de Hahnemann o pluralidad de frascos se hace manualmente hasta la 30 CH. De ahí a la 200 se trabaja por el método de Korsakov o frasco único, que es inexacto, y a partir de la 200 por el método mecánico de fluxión continua.')
it('vf', 'mp', 'La patogenesia del natrum muriaticum se hizo con cloruro de sodio.', ex=1, c=False, a='Falso',
   w='El natrum muriaticum homeopático es el obtenido del mar, no el cloruro de sodio puro de droguería. Es el mismo criterio que con la calcárea carbónica: la homeopatía trabaja con la sustancia tal como la da la naturaleza, no con el reactivo purificado.')
it('prob', 'din', 'Hacer el pasaje de trituración de la 3 C a la primera forma líquida.', ex=1,
   pi='La 3 C es el límite de la trituración: es la potencia a partir de la cual la sustancia ya se considera soluble y se puede pasar a líquido.',
   d=['Punto de partida: trituración 3 C en lactosa', 'Vehículo: agua destilada y alcohol'],
   s=[{'t': 'Por qué en la 3 C', 'e': 'Las sustancias insolubles se trituran con lactosa hasta la 3 C; a esa altura la subdivisión es tal que la sustancia se considera soluble y puede seguirse en forma líquida.',
       'r': 'La primera forma líquida es la 4 C'},
      {'t': 'Tomar la parte', 'e': 'Se toma 1 parte de la trituración 3 C para llevarla a 100 partes finales.', 'r': '1 parte de trituración 3 C'},
      {'t': 'Disolver', 'e': 'Primero se disuelve en la fracción acuosa, porque la lactosa es soluble en agua y no en alcohol.', 'r': '+ 20 partes de agua destilada'},
      {'t': 'Completar', 'e': 'Recién después se completa con la fracción alcohólica hasta las 100 partes.', 'r': '+ 80 partes de alcohol = 100 partes'},
      {'t': 'Dinamizar', 'e': 'Se cierra el frasco y se hacen las sucusiones de la farmacopea.', 'r': '10 sucusiones → 4 C líquida'}],
   a='De 1 parte de la trituración 3 C se pasa a la 4 C líquida: se disuelve esa parte en 20 partes de agua destilada, se completa con 80 partes de alcohol hasta 100 partes y se hacen las 10 sucusiones. '
     'De ahí en adelante se sigue en líquido con la relación normal, 1 parte más 99 de vehículo.',
   x='El orden importa: primero el agua y después el alcohol, porque la lactosa de la trituración no se disuelve en alcohol.')
it('open', 'pri', 'Describir patogenesia.', ex=1,
   a='Es el segundo principio de la homeopatía: la experimentación en el hombre sano. Consiste en administrar la sustancia a personas sanas para determinar si se produce una modificación del equilibrio funcional, '
     'cuáles son los órganos afectados y qué cambios se ponen de manifiesto; el conjunto de síntomas que así se obtiene es la patogenesia del medicamento, y es la que después se compara con los síntomas del enfermo para aplicar la ley de similitud. '
     'La metodología comprende el tipo de ensayo, el soporte laboratorial, la ficha de observación, la posología y la vía de administración, el acompañamiento de los efectos de la experimentación y la duración del ensayo. '
     'En los resultados se contempla la evaluación y la tabulación, un plan de evaluación estadística y la confidencialidad de los datos.')
it('prob', 'din', 'Hacer el pasaje de la 2 LM a la 3 LM, y el de la 6 X a la 8 X en trituración.', ex=1,
   pi='Son dos pasajes de escalas distintas: la LM trabaja con glóbulos y 100 sucusiones; la decimal en trituración, con lactosa y frote.',
   d=['Escala LM (cincuentamilesimal): 1/50.000', 'Escala decimal en trituración: 1/10 por paso'],
   s=[{'t': 'De 2 LM a 3 LM', 'e': 'Se toma 1 glóbulo impregnado con la 2 LM y se lo disuelve en 1 gota de agua destilada.', 'r': '1 glóbulo de la 2 LM disuelto'},
      {'t': 'Dinamizar', 'e': 'Se agregan 100 gotas de alcohol y se hacen las 100 sucusiones que pide la escala cincuentamilesimal.', 'r': '+ 100 gotas de alcohol, 100 sucusiones'},
      {'t': 'Impregnar', 'e': 'Con 1 gota de ese líquido se impregnan 500 glóbulos inertes, que se dejan secar.', 'r': '1 gota → 500 glóbulos = 3 LM'},
      {'t': 'De 6 X a 7 X', 'e': 'En la escala decimal cada paso es 1 parte de la potencia anterior más 9 partes de lactosa, con frote.', 'r': '1 g de 6 X + 9 g de lactosa = 7 X'},
      {'t': 'De 7 X a 8 X', 'e': 'Se repite el mismo pasaje con la potencia recién obtenida.', 'r': '1 g de 7 X + 9 g de lactosa = 8 X'}],
   a='LM: 1 glóbulo de la 2 LM en 1 gota de agua, más 100 gotas de alcohol, 100 sucusiones, y con 1 gota se impregnan 500 glóbulos → 3 LM. '
     'Decimal en trituración: 1 g de la 6 X + 9 g de lactosa, triturando, da la 7 X; 1 g de esa 7 X + 9 g de lactosa da la 8 X. Son dos pasajes, no uno.',
   x='En la trituración la dinamización es atenuación más frote, mientras que en los líquidos es atenuación más sucusión.')
it('vf', 'mp', 'La calcárea carbónica se puede realizar con carbonato de calcio impuro.', ex=1, c=True, a='Verdadero',
   w='Precisamente: la calcárea carbónica homeopática proviene del raspado de la cara interior de la valva de la ostra, que es carbonato de calcio impuro. Si se usara carbonato de calcio puro de droguería no sería la misma droga ni tendría la misma patogenesia.')
it('vf', 'din', 'La LM siempre se realiza por trituración.', ex=1, c=False, a='Falso',
   w='La escala cincuentamilesimal trabaja con glóbulos impregnados y sucusiones, no por trituración. La trituración se reserva para las sustancias insolubles en las escalas decimal y centesimal, hasta la 3 C.')
it('vf', 'mp', 'Los organoterápicos cumplen con las leyes de la homeopatía.', ex=1, c=False, a='Falso',
   w='La organoterapia usa el principio del órgano idéntico, no el de la similitud: trata al órgano enfermo con su homólogo sano, diluido y dinamizado. Toma de la homeopatía la dilución y la dinamización, pero no la ley de los semejantes. Lo mismo pasa con los bioterápicos.')

# --- preguntas de práctica ---
it('mc', 'pri', 'Para Hahnemann, ¿qué es la enfermedad?',
   o=['El resultado de la alteración de la fuerza vital', 'Un desequilibrio de los cuatro humores',
      'Un desequilibrio de los tres principios hipostáticos', 'La invasión de un germen'],
   c=0, a='La alteración de la fuerza vital')
it('ms', 'pri', '¿Cuáles son los cuatro principios de la homeopatía?',
   o=['Similitud', 'Experimentación en el hombre sano (patogenesia)', 'Dosis mínima',
      'Unidad de remedio o medicamento único', 'Órgano idéntico'], c=[0, 1, 2, 3], a='Los cuatro primeros',
   w='El principio del órgano idéntico es el de la organoterapia, que justamente no es homeopatía en sentido estricto.')
it('mc', 'pri', '¿Por qué Hahnemann diluía los medicamentos?',
   o=['Para estudiar el efecto puro, dinámico y no tóxico, restándole toxicidad a la sustancia',
      'Para abaratar el tratamiento', 'Para mejorar el sabor', 'Para poder conservarlos más tiempo'],
   c=0, a='Para el principio de dosis mínima')
it('mc', 'lab', '¿Cuál es la superficie mínima que exige la legislación para el laboratorio homeopático?',
   o=['8 m²', '4 m²', '12 m²', '20 m²'], c=0, a='8 m²',
   w='Y debe estar separado del resto de los ambientes, con piso de mosaico, mesadas de superficie lisa, impermeable y de fácil limpieza y una pileta con su friso de azulejos.')
it('ms', 'lab', 'Sobre la legislación de la farmacia homeopática en Argentina, señalá lo correcto:',
   o=['Se refiere exclusivamente a la habilitación del laboratorio homeopático',
      'La farmacia es el único lugar habilitado para preparar recetas homeopáticas',
      'El farmacéutico es el único profesional habilitado para elaborarlas',
      'No contempla la elaboración a nivel industrial',
      'Regula en detalle quién puede prescribir'], c=[0, 1, 2, 3], a='Todas menos la última',
   w='No existe ningún tipo de legislación sobre la prescripción, aunque se entiende que están habilitados médicos, veterinarios y odontólogos con capacitación previa en entidades privadas, porque esos conocimientos no se dan en la universidad.')
it('mc', 'lab', 'El instrumental del laboratorio homeopático debe resistir:',
   o=['180 °C durante 30 minutos por calor seco, o 120 °C durante 30 minutos por calor húmedo',
      '100 °C durante una hora', 'Solo la temperatura ambiente', '250 °C durante 3 horas'],
   c=0, a='180 °C/30 min seco o 120 °C/30 min húmedo',
   w='Y no debe ceder partículas ni material de su composición al medicamento.')
it('vf', 'lab', 'En Argentina están permitidos los envases de polietileno de alta densidad y polipropileno para medicamentos homeopáticos.',
   c=False, a='Falso',
   w='Los permite el Manual de Normas Técnicas para la farmacia homeopática de Brasil, pero en Argentina no está permitido: se usa vidrio incoloro con protección de la luz o vidrio color ámbar.')
it('mc', 'mp', '¿Cuál es la diferencia entre sarcodes y nosodes?',
   o=['Los sarcodes provienen de secreciones normales o fisiológicas y los nosodes, de secreciones patológicas, bacterias o sus toxinas y partes de órganos enfermos',
      'Al revés', 'Los sarcodes son vegetales y los nosodes, animales',
      'Los sarcodes son diluidos y los nosodes no'], c=0, a='Fisiológicas versus patológicas')
it('mc', 'mp', 'Según el parágrafo 268 del Organon, ¿por qué no deben aceptarse pulverizadas las plantas, cortezas, granos y raíces exóticas?',
   o=['Porque hay que verlas al estado bruto para poder convencerse de su autenticidad',
      'Porque el polvo se humedece', 'Porque pierden principios activos al molerse',
      'Porque la farmacopea lo prohíbe'], c=0, a='Para poder verificar su autenticidad',
   w='El parágrafo 266 agrega que las sustancias del reino animal y vegetal gozan de todas sus propiedades farmacodinámicas solamente al estado crudo.')
it('mc', 'mp', 'En organoterapia, ¿qué efecto se busca con una dilución de 4 o 5 CH y cuál con una de 9 CH?',
   o=['4 o 5 CH estimula; 9 CH disminuye la actividad', '4 o 5 CH disminuye; 9 CH estimula',
      'Las dos estimulan', 'Las dos inhiben'], c=0, a='Baja estimula, alta frena',
   w='La organoterapia trata al órgano enfermo administrando su homólogo sano diluido y dinamizado, buscando estimular o regular un funcionamiento debilitado: el ejemplo típico es el páncreas en la diabetes.')
it('ms', 'mp', '¿Cuáles son los tres tipos de bioterápicos?',
   o=['Del Codex: de sueros, vacunas, toxinas, anatoxinas y virus de la Farmacopea Francesa',
      'Simples: de cultivos microbianos puros, atenuados y liofilizados',
      'Complejos: definidos por su método de obtención o su modo de preparación',
      'Vegetales: de tinturas madres de plantas frescas'], c=[0, 1, 2], a='Los tres primeros')
it('mc', 'tm', '¿Qué es la fuerza medicamentosa?',
   o=['La cantidad de jugo que se puede extraer de una planta fresca', 'La potencia final de la dinamización',
      'El número de sucusiones', 'El grado alcohólico del vehículo'], c=0, a='La cantidad de jugo extraíble',
   w='Es lo que fija la relación droga-vehículo de la tintura: en la regla 1 de Schwabe, mitad jugo y mitad alcohol, la fuerza medicamentosa es 1/2 o 50 %.')
it('mc', 'tm', '¿Cuál de los métodos de obtención de tintura madre es el que más se hace en farmacia?',
   o=['La maceración de plantas secas', 'La maceración más lixiviación',
      'El empleo de plantas estabilizadas', 'La expresión más maceración'],
   c=0, a='Maceración de plantas secas',
   w='La maceración más lixiviación y el empleo de plantas estabilizadas no se usan en farmacia.')
it('mc', 'din', 'Dilución, atenuación y dinamización no son lo mismo. ¿Qué es la atenuación?',
   o=['El pasaje de una dilución a otra en la que el soluto disminuye en progresión geométrica respecto del vehículo, según una escala',
      'Disolver una sustancia en un vehículo', 'El desarrollo de fuerza medicamentosa por sucusión o frote',
      'El número de golpes que se le dan al frasco'], c=0, a='El pasaje entre diluciones según una escala',
   w='El número de atenuaciones es el grado de dinamización. La dinamización líquida es atenuación más sucusión y la sólida, atenuación más frote.')
it('mc', 'din', '¿Qué es una sucusión?',
   o=['Golpes secos al frasco, siempre con la misma fuerza, sobre una superficie elástica',
      'Agitar el frasco en círculos', 'Frotar la trituración con el pilón', 'Calentar suavemente la dilución'],
   c=0, a='Golpes secos sobre superficie elástica')
it('mc', 'din', 'La 2 C y la 4 D dan la misma dilución matemática (1/10.000). ¿Qué dice la cátedra al respecto?',
   o=['Que son matemáticamente iguales pero energéticamente no', 'Que son intercambiables',
      'Que la 4 D es más potente', 'Que la 2 C no existe'], c=0, a='Iguales en dilución, distintas en energía')
it('mc', 'din', '¿Hasta qué potencia llega el método de Hahnemann o pluralidad de frascos?',
   o=['Hasta la 30 CH', 'Hasta la 200 CH', 'Hasta la 6 CH', 'No tiene límite'], c=0, a='30 CH',
   w='Es exacto y usa un frasco por cada potencia. De la 30 a la 200 se usa Korsakov, frasco único e inexacto, y a partir de la 200 el método mecánico de fluxión continua.')
it('prob', 'din', 'Describí el método de Korsakov: de dónde parte, cómo se opera y hasta dónde llega.',
   pi='La clave del método es que se usa un solo frasco con dos marcas.',
   d=['Punto de partida: la 30 CH', 'Un único frasco'],
   s=[{'t': 'Cargar', 'e': 'Se pone 1 parte de la 30 CH, hasta la primera marca del frasco.', 'r': '1 parte de la 30 CH'},
      {'t': 'Completar', 'e': 'Se agregan 99 partes de vehículo, hasta la segunda marca.', 'r': '+ 99 de vehículo = 31 CH'},
      {'t': 'Repetir', 'e': 'Se vacía el frasco hasta la primera marca, aprovechando lo que queda adherido a las paredes, y se vuelve a llenar con vehículo hasta la segunda.',
       'r': 'Así se obtiene la 32, y así sucesivamente'}],
   a='Es el método de frasco único: parte de la 30 CH, usa un solo frasco con dos marcas y en cada paso se vacía hasta la primera marca y se completa con vehículo hasta la segunda. '
     'Es inexacto, justamente porque la cantidad que queda adherida a las paredes no es reproducible, y se hace en forma manual hasta la 200. De ahí en adelante se usa el método mecánico de fluxión continua.')
it('ms', 'din', '¿Cuáles son las alteraciones posibles de una dinamización?',
   o=['Evaporación del alcohol, que vuelve acuosa la solución', 'Fermentación de la solución acuosa',
      'Humedad, que favorece hongos entre tapa y boca del frasco',
      'Calor seco a altas temperaturas, que destruye la dinamización',
      'Oxidación por contacto con el vidrio'], c=[0, 1, 2, 3], a='Las cuatro primeras',
   w='En cualquiera de esos casos se descarta la dinamización afectada. Ojo con un matiz: por evaporación del alcohol la solución se vuelve acuosa pero no pierde su acción, aunque las bajas potencias pueden precipitar.')
it('mc', 'din', 'Si una droga es insoluble en alcohol, el vehículo que corresponde es:',
   o=['Agua destilada', 'Alcohol puro', 'Glicerina', 'Aceite vegetal'], c=0, a='Agua destilada',
   w='Y al revés: la droga insoluble en agua va en alcohol puro. La graduación alcohólica habitual es de 70 a 80 %, cuidando de evitar precipitaciones en las bajas potencias.')
it('mc', 'fcop', '¿Cuál es la farmacopea que más sigue a Hahnemann?',
   o=['La alemana de Willmar Schwabe', 'La de Estados Unidos', 'La brasileña', 'La Farmacopea Homeopática Argentina'],
   c=0, a='La de Schwabe',
   w='Considera unidad medicamentosa al jugo contenido en las plantas frescas, igual que Hahnemann cuando trabaja con plantas verdes, y hace 10 sucusiones.')
it('prob', 'fcop', 'Una planta fresca, exprimida, rinde menos del 60 % de jugo. Se determina su humedad A = 80 % y el residuo seco del jugo B = 6 %. ¿Qué regla de Schwabe corresponde?',
   pi='Cuando no se llega al 60 % de jugo hay que hacer la determinación cuantitativa con la fórmula de Schwabe.',
   d=['A (humedad) = 80 %', 'B (residuo seco del jugo) = 6 %', 'X = (A × 100) / (100 − B)'],
   s=[{'t': 'Aplicar la fórmula', 'c': 'X = (80 × 100) / (100 − 6) = 8000 / 94', 'r': 'X ≈ 85,1 %'},
      {'t': 'Comparar con el 70 %', 'e': 'X es mayor al 70 % y el enunciado no indica resinas, aceites etéreos ni sustancias alcanforadas.',
       'r': 'Corresponde la regla 2'}],
   a='X ≈ 85 %, superior al 70 %, y sin resinas, aceites etéreos ni alcanforados: se prepara por la regla 2, es decir partes iguales de jugo resultante y alcohol de 90 %, con fuerza medicamentosa 1/2.',
   x='Si X hubiera dado menos del 70 %, o si la planta tuviera resinas, aceites etéreos o sustancias alcanforadas, habría correspondido la regla 3: 1 parte en peso de jugo y 2 de alcohol de 90 %, fuerza medicamentosa 1/3.')
it('mc', 'fcop', 'Según la regla 4 de Schwabe, para plantas secas y drogas animales, la fuerza medicamentosa es:',
   o=['1/10', '1/2', '1/3', '1/20'], c=0, a='1/10',
   w='Son tinturas preparadas con 10 partes en peso de alcohol. Los vegetales secos se reducen a polvo grosero y los animales frescos se machacan bien en mortero de porcelana.')
it('ms', 'fcop', '¿Qué farmacopeas consideran la tintura madre como primera decimal?',
   o=['La de Estados Unidos', 'La de Schwabe, en su cuarto grupo', 'La brasileña',
      'La Farmacopea Homeopática Argentina'], c=[0, 1], a='EE.UU. y Schwabe (4.º grupo)',
   w='La brasileña y la argentina, en cambio, consideran la tintura madre como unidad de sustancia y punto de partida de las dinamizaciones siguientes.')
it('mc', 'fcop', 'En la Farmacopea Homeopática Argentina, la tintura madre de origen animal es:',
   o=['Al 5 %, es decir 1/20', 'Al 10 %, es decir 1/10', 'Al 20 %', 'Al 50 %'], c=0, a='Al 5 % (1/20)',
   w='La de origen vegetal es al 10 % de residuo seco calculado como planta seca. Y hace 10 sucusiones en decimal y centesimal, y 100 en la cincuentamilesimal.')
it('mc', 'fcop', '¿Cuántas sucusiones hacen las farmacopeas de Estados Unidos y de Brasil?',
   o=['100', '10', '50', 'Ninguna'], c=0, a='100',
   w='Schwabe y la argentina hacen 10 en las escalas decimal y centesimal; la argentina hace 100 solo en la cincuentamilesimal.')
it('prob', 'fcop', 'Con la regla 1 de Schwabe, ¿cómo se prepara la 1 C y en qué se diferencia de la 2 C?',
   pi='La primera dinamización depende de la fuerza medicamentosa de la tintura, que en la regla 1 es 1/2.',
   d=['Regla 1: tintura = partes iguales de jugo y alcohol de 90 %', 'Fuerza medicamentosa = 1/2'],
   s=[{'t': 'Primer paso', 'e': 'Como la tintura ya viene diluida a la mitad, hace falta el doble de tintura para alcanzar la concentración centesimal.',
       'r': '1 C = 2 partes de tintura + 98 de vehículo, con 10 diluciones'},
      {'t': 'Segundo paso', 'e': 'Una vez obtenida la 1 C, la relación vuelve a ser la normal de la escala.',
       'r': '2 C = 1 parte de la 1 C + 99 de vehículo'}],
   a='La 1 C se hace con 2 partes de tintura más 98 de vehículo, porque la fuerza medicamentosa es 1/2 y hay que compensar esa dilución previa; de la 2 C en adelante se trabaja normal, 1 parte más 99 de vehículo. '
     'En decimal, la 1 D es 2 partes más 8 de vehículo y la 2 D, 1 parte más 9.',
   x='Con la regla 3, cuya fuerza medicamentosa es 1/3, el ajuste es análogo: la 1 C es 3 partes más 97 de vehículo y la 1 D, 3 partes más 7.')
it('mc', 'ffi', 'El vehículo de las gotas homeopáticas es:',
   o=['Agua alcoholizada al 20 %, o lo que indique el médico', 'Agua alcoholizada al 5 %',
      'Alcohol al 60 %', 'Solución fisiológica'], c=0, a='Agua alcoholizada al 20 %',
   w='Si hay tintura madre se pasa a alcohol al 45 %, para que no precipite. Las bebidas, en cambio, usan agua alcoholizada al 5 %.')
it('mc', 'ffi', 'Con dos drogas en la misma fórmula, hasta la 30 CH:',
   o=['Se trabaja con la misma potencia indicada y no se hacen sucusiones, para evitar la contaminación energética',
      'Se trabaja con la potencia anterior y se hacen 10 sucusiones', 'Se duplican las sucusiones',
      'No se pueden combinar dos drogas'], c=0, a='Misma potencia y sin sucusiones',
   w='Con monodroga, en cambio, se parte de la potencia anterior formando in situ la indicada y después se hacen las 10 sucusiones. De la 30 CH en adelante se usa Korsakov, sin sucusiones.')
it('prob', 'ffi', 'Preparar Lycopodium 30, polvo por 50 g. ¿Cómo se hace?',
   pi='Los polvos son multidosis y el vehículo es lactosa; la regla de embebido es una gota por gramo.',
   d=['Potencia indicada: 30 CH', 'Forma: polvo multidosis', 'Cantidad: 50 g'],
   s=[{'t': 'Vehículo', 'e': 'Los polvos multidosis van en lactosa.', 'r': '50 g de lactosa'},
      {'t': 'Embebido', 'e': 'La regla de los polvos es 1 gota de dinamización por gramo de lactosa.', 'r': '50 gotas de la 30 CH'},
      {'t': 'Elaboración', 'e': 'Se mezcla y después se pasa por pilón.', 'r': 'Mezclado y pilón'}],
   a='50 gotas de la 30 CH sobre 50 g de lactosa, se mezcla y se pasa por pilón.',
   x='Ojo con no confundirlo con los papeles, que son monodosis: ahí va 0,50 g de lactosa por papel y una sola gota por papel, o trituración pura.')
it('mc', 'ffi', 'Los glóbulos se embeben con dinamización:',
   o=['Al 1 % (una gota cada 5 mL), sin importar la escala, porque en sólidos siempre es al 1 %',
      'Al 10 % si la escala es decimal', 'Al 20 %', 'Con trituración pura siempre'],
   c=0, a='Siempre al 1 %',
   w='El vehículo son glóbulos inertes de sacarosa. En monodosis va una gota por tubo y en multidosis se usan frascos de 15 o 30 g.')
it('mc', 'ffi', 'En los papeles, si la sustancia es insoluble:',
   o=['Se toman directamente 0,5 g del insoluble por papel, sin contar los 0,5 g de lactosa',
      'Se usa igual una gota de dinamización', 'Se duplica la lactosa', 'No se pueden hacer papeles'],
   c=0, a='0,5 g del insoluble, una cucharita al ras')
it('mc', 'ffi', 'En las tabletas de 0,25 o 0,50 g, el embebido es:',
   o=['Una gota por tableta', 'Una gota por gramo', 'Una gota cada 5 tabletas', 'Al 1 % del peso total'],
   c=0, a='Una gota por tableta',
   w='En las de 0,10 g, en cambio, es una gota por gramo. Y si la potencia es baja e insoluble se hacen por trituración, con granulación, lubricante y azúcar impalpable para mejorar el gusto.')
it('prob', 'ffe', 'Preparar caléndula 30 en loción de 100 cc.',
   pi='En las fórmulas de uso externo no se aplican las escalas: la dinamización al 1 % se calcula sobre la cantidad total.',
   d=['Potencia: 30 CH', 'Forma: loción', 'Volumen: 100 cc'],
   s=[{'t': 'Vehículo', 'e': 'Las lociones van en alcohol al 60 %.', 'r': 'Alcohol al 60 %'},
      {'t': 'Dinamización', 'e': 'Al 1 % sobre el total, es decir 1 cc por cada 100 cc.', 'r': '1 cc de la 30 CH'},
      {'t': 'Completar', 'e': 'Se lleva a volumen final con el vehículo.', 'r': 'Llevar a 100 cc con alcohol al 60 %'}],
   a='1 cc de la 30 CH llevado a 100 cc con alcohol al 60 %. Si en lugar de una dinamización fuera tintura madre, sería al 5 %.',
   x='La diferencia con el uso interno es importante: ahí la dinamización al 1 % se interpreta como una gota cada 5 mL; en externo es el 1 % de la cantidad total.')
it('ms', 'ffe', 'Relacioná forma de uso externo con su vehículo:',
   o=['Lociones: alcohol al 60 %', 'Pomadas: vaselina y lanolina en partes iguales',
      'Cremas: emulsión de aceite en agua', 'Supositorios: manteca de cacao, que funde a 35-37 °C',
      'Colirios: alcohol al 45 %'], c=[0, 1, 2, 3], a='Todas menos los colirios',
   w='Los colirios van en solución fisiológica estéril, con dinamización al 1 % a partir de la 2 C o la 3 X, preparadas con agua destilada en el último paso, y todo el trabajo se hace en forma estéril, con filtro y vehículo estériles y mechero.')
it('mc', 'ffe', 'Los óvulos usan como vehículo glicerina solidificada de la Farmacopea Argentina 6.ª edición. ¿Cuál es su composición?',
   o=['70 % de glicerina, 10 % de gelatina y 20 % de agua', '50 % glicerina, 50 % gelatina',
      '90 % glicerina y 10 % agua', 'Vaselina y lanolina'], c=0, a='70/10/20')
it('mc', 'ffe', 'Un aceite homeopático se define como:',
   o=['Una forma líquida oleosa obtenida por la acción de un aceite vegetal sobre una droga seca',
      'Una emulsión de aceite en agua', 'Una solución de tintura madre en aceite mineral',
      'Una dispersión de polímeros en aceite'], c=0, a='Acción de aceite vegetal sobre droga seca',
   w='Por ejemplo, árnica al 5 %: 5 g de flores humectadas con alcoholes y aceites, cocimiento a 70 °C durante una hora, enfriado, filtrado y prensado.')
it('mc', 'af', 'Un paciente pregunta si el medicamento permanente es un placebo. ¿Qué corresponde responder?',
   o=['Que no es un placebo vacío: es la dosis de mantenimiento del medicamento de fondo',
      'Que sí, es un placebo', 'Que hay que preguntarle al médico y no responder nada',
      'Que depende de la potencia'], c=0, a='Es la dosis de mantenimiento del medicamento de fondo')
it('ms', 'af', 'Sobre la atención farmacéutica en homeopatía, señalá lo correcto:',
   o=['No hay equivalencias entre gotas y glóbulos',
      'De papel a una dosis sí se pueden considerar equivalentes, porque en cada papel va una gota',
      'La homeopatía no es para adelgazar', 'Las tabletas con color no son homeopáticas',
      'Una potencia más alta es un medicamento más fuerte'], c=[0, 1, 2, 3], a='Todas menos la última',
   w='Una potencia más alta no es más fuerte: está más dinamizada y es más energética, tiene un nivel de energía diferente.')
it('mc', 'af', 'En pediatría y en uso veterinario se reemplaza el alcohol por agua como vehículo. ¿Qué consecuencia tiene?',
   o=['La vida útil baja a una semana o quince días, conservado en la heladera',
      'Pierde toda su acción', 'Hay que duplicar la potencia', 'No tiene ninguna consecuencia'],
   c=0, a='Vida útil de 1 a 2 semanas en heladera')
it('mc', 'af', '¿Qué debe especificar siempre una receta homeopática?',
   o=['El vehículo, la potencia y cuánto se va a tomar de la dinamización',
      'Solo el nombre del medicamento', 'La escala y el laboratorio', 'El diagnóstico'],
   c=0, a='Vehículo, potencia y cantidad a tomar')
it('mc', 'af', 'Si el paciente quiere cambiar la forma farmacéutica, el farmacéutico:',
   o=['Se la puede preparar siempre que sea soluble, pero el paciente debe consultar al médico cómo tomarla',
      'No puede hacerlo bajo ninguna circunstancia', 'Puede hacerlo y además indicar la posología',
      'Debe derivarlo a otra farmacia'], c=0, a='Sí, si es soluble, con consulta al médico por la posología')

data = {'key': K, 'items': items, 'teoria': teoria, 'exams': [], 'lessons': {}}
json.dump(data, open(f'site/data/{K}.json', 'w'), ensure_ascii=False)
b = json.load(open('site/bank.json'))
b['materias'] = [m for m in b['materias'] if m['key'] != K]
b['materias'].append({'key': K, 'nombre': 'Homeopatía', 'corto': 'Homeopatía',
                      'color': '#00838f', 'n': len(items), 'nt': len(teoria)})
for x in b.get('otras', []):
    if x['nombre'].startswith('Homeo'): x['key'] = K
json.dump(b, open('site/bank.json', 'w'), ensure_ascii=False)
p = json.load(open('site/pref.json')); p['ho-'] = K; json.dump(p, open('site/pref.json', 'w'), ensure_ascii=False)
print(len(items), 'items ·', len(teoria), 'temas ·', sum(1 for i in items if i['src'] == SP), 'de parcial')
