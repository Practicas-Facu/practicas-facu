# Análisis Clínicos I (carpeta «AC1(bioqui)» del Drive, subida el 11/12/2026).
# No es materia del plan de Farmacia: va como materia extra.
# Teoría escrita con palabras propias a partir de las clases de la cátedra (ACI HC 1 y 2, Enzimo, Hepato,
# Gastro, Cardio 2025, citometría 2024) y de los papers de la carpeta (errores de laboratorio, intervalos
# de referencia, valor de referencia de cambio, valores críticos, bioseguridad, control de calidad básico).
import json
K = 'aclin1'
T = {
 'pre': 'Fase preanalítica, errores y bioseguridad',
 'cal': 'Control de calidad y validación de métodos',
 'ref': 'Valores de referencia, valores críticos y valor de referencia de cambio',
 'enz': 'Enzimología clínica: fundamentos y medida de actividad',
 'hc': 'Hidratos de carbono: fisiología y diagnóstico de diabetes',
 'mon': 'Monitoreo del paciente diabético y complicaciones agudas',
 'hep': 'Hepatograma y enzimas hepatobiliares',
 'car': 'Marcadores de daño cardíaco',
 'gas': 'Gastroenterología: malabsorción y pruebas funcionales',
 'cit': 'Citometría de flujo',
}
teoria = [
 {'t': T['pre'], 'tit': 'Las tres fases del proceso y dónde se cometen los errores', 'tb': [], 'p': [
  'El trabajo del laboratorio clínico se divide en tres fases: preanalítica (desde que el médico pide el estudio hasta que la muestra está lista para medir: indicación, preparación del paciente, extracción, identificación, transporte, centrifugación y conservación), analítica (la medición propiamente dicha) y posanalítica (validación, informe, interpretación y comunicación del resultado).',
  'La ISO define error de laboratorio como el fracaso de una acción planificada o el uso de un plan equivocado, en cualquier punto del proceso, desde la solicitud hasta la interpretación del resultado. Lo importante es que la mayoría de los errores ocurre en la fase preanalítica, no en la analítica: el control de calidad analítico está muy desarrollado y los equipos son muy estables, mientras que buena parte de la fase preanalítica ocurre fuera del laboratorio y depende de personas.',
  'Errores preanalíticos típicos: pedido incompleto o mal transcripto, paciente mal preparado (ayuno, postura, ejercicio, hora de la toma), identificación equivocada del tubo, tubo con el anticoagulante que no corresponde, relación sangre-anticoagulante incorrecta (tubo mal llenado), hemólisis por mala técnica de extracción, muestra coagulada, demora o temperatura inadecuada en el transporte, y suero no separado a tiempo del coágulo.',
  'Las tres interferencias clásicas de la muestra son hemólisis, ictericia y lipemia. La hemólisis libera a suero el contenido del glóbulo rojo: aumenta falsamente potasio, LDH, ASAT (AST) y fosfatasa ácida, y por color interfiere en muchas lecturas espectrofotométricas. La lipemia dispersa la luz y la bilirrubina alta interfiere con reacciones coloreadas.',
  'Bioseguridad: toda muestra se maneja como potencialmente infecciosa (precauciones universales). Elementos básicos: guantes, guardapolvo cerrado, protección ocular cuando hay riesgo de salpicadura, prohibición de comer, beber y pipetear con la boca, descarte de material punzocortante en descartador rígido sin reencapuchar las agujas, descontaminación de superficies y manejo diferenciado de residuos patogénicos. Los laboratorios se clasifican en niveles de bioseguridad 1 a 4 según el riesgo del agente que manipulan.',
  'En la Argentina el marco legal del laboratorio incluye la Ley 17.132 del ejercicio profesional, la Resolución 404/2008 (Directrices de organización y funcionamiento de laboratorios), el Decreto 282/2009 y la Resolución 2519/2015.']},
 {'t': T['cal'], 'tit': 'Control de calidad interno, externo y verificación de métodos', 'tb': [], 'p': [
  'Exactitud (veracidad) es la cercanía al valor verdadero y se compromete por el error sistemático (sesgo o bias). Precisión es la concordancia entre mediciones repetidas y se compromete por el error aleatorio; se expresa como desvío estándar o coeficiente de variación (CV % = DE/media × 100). El error total combina ambos.',
  'Control de calidad interno: se corren materiales de control de concentración conocida (normalmente dos o tres niveles) junto con las muestras de los pacientes y los resultados se grafican en una carta de Levey-Jennings, con la media y ±1, ±2 y ±3 DE. Sobre esa carta se aplican las reglas de Westgard: 1-3s (un punto fuera de ±3 DE) y R-4s detectan error aleatorio; 2-2s, 4-1s y 10x (diez puntos consecutivos del mismo lado de la media) detectan error sistemático y suelen avisar de una deriva del reactivo, del calibrador o del equipo. La regla 1-2s se usa como alerta, no como rechazo, porque aparece por azar en el 5 % de los casos.',
  'Control de calidad externo (evaluación externa de la calidad): el laboratorio mide muestras enviadas por un programa interlaboratorios y compara su resultado con el del grupo de pares y con el método. Sirve para detectar sesgo, que el control interno por sí solo no muestra.',
  'Verificación y validación: la norma ISO 15189 exige que, antes de informar resultados, el laboratorio verifique el desempeño del método en sus propias condiciones. Lo mínimo es precisión (repetibilidad y reproducibilidad), veracidad (comparación con un método de referencia o con material certificado), linealidad o intervalo de medida y, cuando corresponde, límite de detección y de cuantificación. Validar es necesario cuando el método es propio o se usa fuera de lo declarado por el fabricante; verificar alcanza cuando el método es comercial y se usa tal como viene.']},
 {'t': T['ref'], 'tit': 'Cómo se interpreta un número del laboratorio', 'tb': [], 'p': [
  'Valor de referencia biológico es un valor medido en un individuo de referencia que cumple requisitos definidos sin ambigüedad; cuando esos individuos son sanos se habla de valores de referencia fisiológicos. El intervalo de referencia se construye habitualmente con el 95 % central de la distribución de la población de referencia (percentilos 2,5 y 97,5), lo que implica que por definición un 5 % de personas sanas cae fuera.',
  'Los intervalos de referencia dependen de la población (edad, sexo, etnia, región, hábitos) y del procedimiento de medida, así que los intervalos de los libros no se usan sin más: un valor de paciente debería compararse con los límites del mismo laboratorio que midió. Si el laboratorio adopta intervalos ajenos, debería validarlos con sus propias muestras.',
  'Valor crítico (valor de pánico) es un resultado que indica riesgo vital inmediato y obliga a comunicarlo al médico tratante sin demora, dejando registro de a quién, cuándo y quién avisó. No es lo mismo que «fuera del intervalo de referencia»: es un valor que exige una acción clínica ya. Cada laboratorio define su lista y los tiempos de comunicación.',
  'Valor de referencia de cambio (VRC o RCV): cuánto tiene que cambiar un analito entre dos mediciones sucesivas del mismo paciente para que el cambio sea real y no efecto de la variabilidad biológica intraindividual (CVI) más el error analítico (CVA). Se calcula como VRC = √2 × z × √(CVA² + CVI²), con z = 1,96 para 95 % de confianza (y 2,58 para 99 %). Un cambio menor al VRC no permite afirmar que el paciente cambió.',
  'Delta check: la misma idea llevada al sistema informático. El software compara el resultado actual con el anterior del mismo paciente y dispara una alarma si la diferencia supera el límite fijado. Sirve para dos cosas: alertar al médico de un cambio real y, sobre todo, detectar errores preanalíticos groseros, en particular el intercambio de muestras entre pacientes.']},
 {'t': T['enz'], 'tit': 'Qué se mide cuando se pide una enzima', 'tb': [], 'p': [
  'Las enzimas son proteínas que catalizan reacciones específicas bajando la energía de activación; su estructura terciaria determina la función. En el laboratorio casi nunca se mide la masa de enzima, sino su actividad catalítica, es decir la velocidad con la que transforma el sustrato en producto en condiciones definidas de temperatura, pH y concentración de sustrato.',
  'La constante de Michaelis Km es la concentración de sustrato a la que la velocidad es la mitad de la máxima, y refleja la probabilidad de que el complejo enzima-sustrato se disocie: cuanto mayor es la Km, menor es la afinidad. Para medir actividad se trabaja con exceso de sustrato (saturación), porque ahí la velocidad depende solo de la cantidad de enzima y no de cuánto sustrato haya.',
  'Unidades: la Unidad Internacional (UI) es la cantidad de enzima que convierte 1 µmol de sustrato por minuto; el katal (kat), la que convierte 1 mol por segundo. Equivalencias: 1 UI/L = 16,7 nkat/L y 1 kat = 60 × 10⁶ UI.',
  'Dos formas de medir. Punto final o tiempo fijo: se lee el sustrato o el producto una sola vez, al terminar la reacción o a un tiempo prefijado; es simple (tiras reactivas, glucómetros) pero no avisa si la reacción se desvió. Cinético o de monitoreo continuo: se lee a intervalos fijos y se calcula la pendiente (cambio de absorbancia por minuto); es el que se usa en la rutina porque permite comprobar que la medición se hizo en la zona de orden cero y detectar agotamiento de sustrato o muestras con actividad muy alta.',
  'La mayoría de los ensayos son espectrofotométricos. Cuando la reacción no genera nada medible se acopla a un indicador: el más usado es el par NADH/NAD⁺ (y NADPH/NADP⁺), porque la forma reducida absorbe a 340 nm y la oxidada no; se sigue la aparición o la desaparición de absorbancia a esa longitud de onda. Los ensayos colorimétricos sin NADH usan sustratos cromogénicos, como los derivados de p-nitrofenol para fosfatasa alcalina y para α-amilasa, que liberan p-nitrofenol amarillo en medio alcalino.',
  'Para interpretar una enzima elevada hay que tener en cuenta su ubicación (citoplasma, mitocondria, membrana), en qué órganos está, su vida media en circulación, qué muestra y anticoagulante admite, y sus interferencias. La hemólisis es la interferencia más común y falsea al alza las enzimas que abundan en el glóbulo rojo.']},
 {'t': T['hc'], 'tit': 'Del páncreas a los criterios diagnósticos de diabetes', 'tb': [], 'p': [
  'El páncreas tiene una porción exocrina, que secreta jugo rico en bicarbonato y enzimas (amilasa, lipasa, tripsina, quimiotripsina, carboxipeptidasa), regulada por acetilcolina y colecistoquinina (enzimas) y por secretina (bicarbonato); y una porción endocrina, los islotes de Langerhans. En el islote, las células beta (alrededor del 80 %, centrales) producen insulina, las alfa (alrededor del 20 %, periféricas) glucagón y las delta somatostatina, que inhibe a las dos anteriores.',
  'La glucosa entra a las células por difusión facilitada mediante transportadores GLUT (GLUT-2 en hígado y páncreas, GLUT-4 insulinodependiente en músculo y tejido adiposo) y en el intestino y el riñón por cotransporte con sodio (SGLT). En el estado posprandial predominan glucólisis, glucogenogénesis y vía de las pentosas, favorecidas por la insulina; la hexoquinasa (glucoquinasa en hígado) fosforila la glucosa y la fosfofructoquinasa y la piruvato-quinasa marcan la velocidad de la vía.',
  'La diabetes es un síndrome metabólico caracterizado por hiperglucemia por defecto en la secreción de insulina, en su acción o en ambas; la hiperglucemia crónica daña ojos, riñón, nervios, corazón y vasos. Se clasifica en tipo 1 (destrucción autoinmune de la célula beta, deficiencia absoluta), tipo 2 (pérdida progresiva de secreción en contexto de insulinorresistencia), gestacional (diagnosticada en el 2.º o 3.er trimestre) y tipos específicos (MODY y diabetes neonatal, enfermedades del páncreas exocrino como fibrosis quística, inducida por fármacos como glucocorticoides).',
  'Criterios diagnósticos (ADA): HbA1c ≥ 6,5 % por método estandarizado NGSP; glucemia plasmática en ayunas ≥ 126 mg/dL con al menos 8 horas sin ingesta calórica; glucemia ≥ 200 mg/dL a las 2 horas de una prueba de tolerancia oral con 75 g de glucosa anhidra; o glucemia al azar > 200 mg/dL en un paciente con síntomas clásicos (poliuria, polidipsia, descenso de peso). Salvo el último caso, el criterio debe confirmarse con una segunda determinación. Los puntos de corte de 126 y 200 mg/dL se eligieron porque es a partir de ahí que aparece la retinopatía diabética.',
  'Prediabetes: glucemia en ayunas alterada, tolerancia a la glucosa alterada o HbA1c entre 5,7 y 6,4 %. Una HbA1c de 6,0 a 6,4 % conviene acompañarla con glucemia posprandial o prueba de tolerancia oral. Factores de riesgo para pesquisar: IMC ≥ 25, familiar de primer grado con diabetes, HDL bajo (< 40 mg/dL) o triglicéridos altos (> 150 mg/dL), poliquistosis ovárica, antecedente de macrosomía fetal, acantosis nigricans. En adultos asintomáticos sin factores de riesgo la pesquisa arranca a los 45 años y se repite cada 3 años; en niños con sobrepeso y dos o más factores de riesgo, desde los 10 años o la pubertad, también cada 3 años.',
  'La diabetes tipo 1 se da sobre todo en niños y jóvenes (una de cada veinte personas con diabetes), con destrucción de la célula beta por linfocitos T CD4+ Th1 y CD8+ citotóxicos. El 90-95 % de los pacientes porta HLA-DR3 o DR4, y más del 90 % tiene anticuerpos contra componentes del islote al debutar. Se asocia con frecuencia a otras enfermedades autoinmunes: tiroiditis de Hashimoto, enfermedad de Graves y celiaquía.']},
 {'t': T['mon'], 'tit': 'Cómo se mide y se sigue la glucemia', 'tb': [], 'p': [
  'Métodos de glucemia: hexoquinasa (el de referencia) y glucosa-oxidasa/peroxidasa (Trinder). El valor en sangre entera es alrededor de un 15 % menor que en plasma, así que los criterios diagnósticos se aplican a plasma venoso.',
  'La muestra es crítica: la glucólisis de leucocitos y eritrocitos consume entre 5 y 10 mg/dL por hora a temperatura ambiente. Por eso el suero debe separarse del coágulo dentro de la hora, o bien usarse tubo con fluoruro de sodio, que inhibe la enolasa y frena la glucólisis. El LCR se procesa sin demora porque suele tener células o bacterias.',
  'Glucosuria: aparece cuando la glucemia supera el umbral renal, alrededor de 180 mg/dL (varía entre 160 y 200 según la persona). Una glucosuria negativa no descarta diabetes y no distingue entre hipoglucemia, normoglucemia e hiperglucemia leve, así que no sirve para diagnosticar. Las tiras usan glucosa-oxidasa y su interferencia principal es el ácido ascórbico.',
  'Prueba de tolerancia oral (PTOG): 75 g de glucosa anhidra en solución al 20 %, con medición a los 0 y 120 minutos. En niños de menos de 30 kg se usan 1,75 g por kilo. Si se agrega insulinemia en cada tiempo se evalúa la reserva pancreática. El HOMA estima insulinorresistencia a partir de glucemia e insulinemia en ayunas; una insulinemia en ayunas mayor de 12-14 mU/mL se considera elevada, pero no es criterio diagnóstico de nada.',
  'Marcadores de control metabólico. HbA1c: refleja el promedio de glucemia de los últimos 2 a 3 meses (la vida del glóbulo rojo), no requiere ayuno y es el mejor predictor de complicaciones; se mide por HPLC de intercambio iónico, inmunoensayo o electroforesis capilar, y se altera en anemias, hemoglobinopatías y en todo lo que cambie la vida media del eritrocito. Fructosamina (albúmina glicada): refleja 1 a 3 semanas, es más barata, no la afectan las hemoglobinopatías, pero depende de la concentración de proteínas y albúmina. Péptido C: se cosecreta con la insulina en forma equimolar y casi no tiene metabolismo hepático de primer paso, así que mide la secreción endógena real, incluso en pacientes tratados con insulina exógena.',
  'Nefropatía: la excreción normal de albúmina es menor a 30 mg/día. Entre 30 y 300 mg/día se habla de microalbuminuria (hoy, albuminuria moderadamente aumentada) y por encima de 300 mg/día de albuminuria franca. La microalbuminuria es marcador temprano de injuria renal y, en diabetes tipo 2 e hipertensión, predictor de riesgo cardiovascular; se recomienda pesquisarla una vez por año.',
  'Complicaciones agudas. Cetoacidosis diabética: típica de la tipo 1, con poliuria, polidipsia, vómitos, dolor abdominal, respiración de Kussmaul y aliento cetónico; en el laboratorio hay hiperglucemia, acidosis metabólica (pH y bicarbonato bajos, anión gap aumentado) y cuerpos cetónicos en sangre y orina, de los cuales alrededor del 79 % es beta-hidroxibutirato, que el nitroprusiato de las tiras no detecta. Estado hiperosmolar: más propio de la tipo 2, con glucemias muy altas, osmolaridad elevada y deshidratación severa, sin cetosis importante.']},
 {'t': T['hep'], 'tit': 'Transaminasas, enzimas de colestasis y función de síntesis', 'tb': [], 'p': [
  'ASAT (AST, GOT): está en citoplasma y mitocondria, y en corazón, hígado, riñón, bazo, pulmón, cerebro y músculo; vida media de unas 17 horas la citoplasmática y 87 horas la mitocondrial. ALAT (ALT, GPT): es citoplasmática y mucho más hepatoespecífica, con vida media de 2 a 3 días. Ambas se miden por reacciones acopladas con NADH y el método IFCC incluye piridoxal fosfato. La hemólisis eleva las dos, más la ASAT, porque el glóbulo rojo tiene más actividad que el suero.',
  'Lectura del patrón: una elevación de transaminasas de diez veces o más orienta a daño hepatocelular agudo (hepatitis viral, isquémica o tóxica). Un cociente ASAT/ALAT mayor a 2 orienta a hepatopatía alcohólica, y menor a 1 a hepatitis viral o esteatohepatitis. Hasta los 15 años la ALAT suele ser mayor que la ASAT y después se invierte. Ojo con las elevaciones sin daño hepático: hemólisis, enfermedad muscular y ejercicio intenso (por eso conviene mirar CK en paralelo). En la insuficiencia renal avanzada las transaminasas suelen estar falsamente bajas.',
  'Enzimas de colestasis. Fosfatasa alcalina (FAL): no es específica, porque tiene isoenzimas hepática, ósea, intestinal y placentaria; sube en colestasis y en enfermedad ósea, en el crecimiento y en el embarazo. Gamma-glutamil transpeptidasa (GGT): microsomal, está en riñón, páncreas, hígado y vesícula seminal; sube en colestasis y en consumo crónico de alcohol, y es inducible por fármacos (fenitoína, carbamazepina, fenobarbital, AINEs, antifúngicos). 5-nucleotidasa (5´N): también colestásica. La utilidad de GGT y 5´N es definir si una FAL elevada es de origen hepático: si la FAL sube y la GGT acompaña, el origen es hepatobiliar; si la GGT es normal, hay que pensar en hueso.',
  'Función de síntesis, que es lo que realmente mide la reserva hepática: albúmina (vida media larga, de unos 20 días, así que baja en hepatopatía crónica y no en la aguda), tiempo de protrombina o RIN (vida media corta de los factores, se altera rápido en el daño agudo) y pseudocolinesterasa o butirilcolinesterasa, de síntesis hepática, que baja en hepatitis y cirrosis y también en la intoxicación por organofosforados.',
  'Bilirrubina: la no conjugada (indirecta) aumenta en la hemólisis y en los defectos de conjugación como el síndrome de Gilbert; la conjugada (directa) aumenta en la colestasis y en el daño hepatocelular, y al ser hidrosoluble aparece en orina (coluria). En la colestasis completa no llega bilirrubina al intestino y la materia fecal se decolora (acolia).']},
 {'t': T['car'], 'tit': 'Biomarcadores del síndrome coronario agudo', 'tb': [], 'p': [
  'Un biomarcador es una característica que se mide objetivamente y sirve como indicador de un proceso normal o patológico, o de la respuesta a un tratamiento. El marcador ideal sería sensible (que suba siempre que hay daño) y específico (que suba solo por esa causa); en la práctica se eligen combinaciones según el tiempo transcurrido.',
  'El infarto agudo de miocardio es la necrosis del músculo cardíaco por obstrucción aguda de una coronaria. El diagnóstico se apoya en la clínica, el electrocardiograma y los biomarcadores, y vale recordar que entre el 20 y el 30 % de los infartos puede no mostrar alteraciones típicas en el ECG: ahí el laboratorio es decisivo.',
  'Troponinas cardíacas I y T: son las de elección por su especificidad de músculo cardíaco. Suben a las 3-6 horas (las de alta sensibilidad, antes), hacen pico alrededor de las 24 horas y permanecen elevadas entre 7 y 14 días. La definición universal de infarto exige un valor por encima del percentilo 99 de la población de referencia con una curva de ascenso o descenso en mediciones seriadas: una troponina aislada elevada no es infarto, porque también sube en insuficiencia cardíaca, miocarditis, embolia de pulmón, sepsis e insuficiencia renal.',
  'CK total: está en corazón, músculo esquelético y cerebro, con vida media de unas 12 horas; es sensible pero poco específica. Sus isoenzimas son dímeros: CK-BB (CK-1, cerebro, normalmente no detectable en circulación), CK-MB (CK-2, predomina en miocardio) y CK-MM (CK-3, músculo estriado). Se informa el índice o porcentaje de CK-MB respecto de la CK total: entre 6 y 20 % orienta a origen cardíaco; por debajo de 6 % sugiere músculo esquelético y por encima de 20 % hace sospechar interferencia por macroenzimas o CK-BB. La CK-MB vuelve a lo normal en 48 a 72 horas, lo que la hace útil para detectar un reinfarto, cuando la troponina todavía sigue alta.',
  'Mioglobina: es el marcador más precoz (sube a las 1-3 horas) pero el menos específico, porque está también en el músculo esquelético; sirve sobre todo por su valor predictivo negativo temprano. La LDH, con su patrón invertido LDH1 > LDH2, era el marcador tardío clásico y hoy está en desuso. Para insuficiencia cardíaca, en cambio, el marcador es el péptido natriurético BNP o NT-proBNP, no la troponina.']},
 {'t': T['gas'], 'tit': 'Malabsorción y pruebas de funcionalidad digestiva', 'tb': [], 'p': [
  'El síndrome de malabsorción es el conjunto de signos y síntomas por déficit nutricional debido a absorción intestinal inadecuada de nutrientes. Conviene separar dos mecanismos: la mala digestión, por falta de enzimas o de sales biliares (insuficiencia pancreática exocrina, pancreatitis crónica, fibrosis quística, colestasis), y la mala absorción propiamente dicha, por daño de la mucosa (celiaquía, enfermedad de Crohn, intestino corto, giardiasis, intolerancia a la lactosa).',
  'Grasas. El esteatocrito es un método rápido y semicuantitativo: se homogeneiza materia fecal, se acidifica con ácido perclórico, se centrifuga en capilar y se mide la fracción grasa: esteatocrito % = FG/(FG+FS) × 100. Resultados entre 2 y 4 % son fronterizos y se repiten, y por encima de 4 % son patológicos. El método cuantitativo de referencia es la determinación de grasa en materia fecal de 72 horas (van de Kamer): con una dieta de carga de grasa controlada durante 5 días, se recolecta todo lo de los días 4 y 5, se saponifican los lípidos con hidróxido de potasio alcohólico, se hidrolizan los jabones con ácido clorhídrico y se titulan los ácidos grasos con hidróxido de sodio 0,1 N. Se considera esteatorrea severa por encima de 25 g por día.',
  'Hidratos de carbono: la prueba de la D-xilosa evalúa la absorción de la mucosa del intestino delgado proximal sin necesidad de digestión previa, así que una xilosa baja orienta a daño de mucosa y una xilosa normal con esteatorrea orienta a insuficiencia pancreática. La intolerancia a la lactosa se estudia con curva de lactosa o con test de hidrógeno espirado.',
  'Proteínas: el clearance de alfa-1-antitripsina en materia fecal detecta enteropatía perdedora de proteínas, porque es una proteína que no se absorbe ni se digiere y aparece en heces solo si hay pérdida intestinal.',
  'Otras pruebas de la carpeta: sangre oculta en materia fecal (hoy preferentemente inmunoquímica, que detecta hemoglobina humana y no requiere dieta previa), y en pancreatitis aguda la amilasa y la lipasa séricas, con la lipasa más específica y de elevación más prolongada.']},
 {'t': T['cit'], 'tit': 'Cómo funciona y para qué se usa un citómetro', 'tb': [], 'p': [
  'La citometría de flujo hace pasar una suspensión de células alineadas de a una frente a un haz de luz. De cada célula se recogen señales de dispersión y de fluorescencia. El instrumento tiene tres sistemas: fluídica (lleva las células al punto de interrogación en fila india), óptica e iluminación (láser, filtros y espejos) y electrónica (convierte la luz en señales digitales).',
  'Parámetros de dispersión: la dispersión frontal (FSC) es proporcional al tamaño celular y la dispersión lateral (SSC) a la complejidad o granularidad interna. Con esos dos parámetros solos ya se separan linfocitos, monocitos y granulocitos en sangre entera lisada. La fluorescencia proviene de anticuerpos monoclonales marcados con fluorocromos que se leen en canales distintos (FL-1, FL-2, FL-3, FL-4).',
  'Los antígenos de superficie se nombran con el sistema CD (cluster of differentiation). El conjunto de marcadores que expresa una célula es su inmunofenotipo, y en eso se basan el recuento de subpoblaciones linfocitarias (por ejemplo CD4 en seguimiento de VIH), el diagnóstico y la clasificación de leucemias y linfomas, y el estudio de las gammapatías monoclonales.',
  'En el dot plot cada punto es una célula y su posición depende de las intensidades de los dos parámetros graficados. Gatillar o hacer gating es seleccionar una población por sus características para analizarla aparte.',
  'Ejemplo de la clase, las gammapatías monoclonales: la célula plasmática normal es CD38+, CD138+, CD19+, CD45+, CD27 fuerte, con expresión policlonal de cadenas livianas kappa y lambda; la célula plasmática mielomatosa es CD38+, CD138+, CD19−, CD56+, CD27 débil o negativa, con restricción de cadena liviana (clonalidad). La relación entre células plasmáticas normales y patológicas distingue mieloma de gammapatía monoclonal de significado incierto y de mieloma quiescente, y el inmunofenotipo se usa además como marcador pronóstico y para medir enfermedad mínima residual después del tratamiento.']},
]
SR = {
 'pre': 'Pregunta de práctica armada con los papers de errores de laboratorio y bioseguridad de la carpeta AC1 del Drive',
 'cal': 'Pregunta de práctica armada con el material de control de calidad de la carpeta AC1 del Drive',
 'ref': 'Pregunta de práctica armada con «Intervalos de referencia biológicos», «Valor de referencia de cambio» y «Valor crítico» (carpeta AC1)',
 'enz': 'Pregunta de práctica armada con la clase «ACI Clase Enzimo 2025»',
 'hc': 'Pregunta de práctica armada con las clases «ACI HC 1» y «Análisis Clínicos I hidratos de carbono parte 1»',
 'mon': 'Pregunta de práctica armada con las clases «ACI HC II» y «hidratos de carbono parte 2»',
 'hep': 'Pregunta de práctica armada con la clase «ACI Clase Hepato 2025»',
 'car': 'Pregunta de práctica armada con la clase «ACI Clase 7 Cardio 2025» y «Biomarcadores de síndromes coronarios»',
 'gas': 'Pregunta de práctica armada con la clase «ACI Clase Gastro 2025»',
 'cit': 'Pregunta de práctica armada con la clase «clase citometria 1 2024»',
}
OJ = 'No salió de un examen: es una pregunta de práctica que armó Claude con el material de la cátedra (en la carpeta no hay parciales ni finales).'
items = []
def it(k, t, q, **kw):
    x = {'id': f'ac1-{len(items)+1:03d}', 'm': K, 'k': k, 't': T[t], 'q': q, 'src': SR[t], 'ojo': OJ}
    x.update(kw); x['t0'] = x['t']; items.append(x)

# --- preanalítica ---
it('mc', 'pre', '¿En qué fase del proceso del laboratorio clínico se produce la mayor parte de los errores?',
   o=['Preanalítica', 'Analítica', 'Posanalítica', 'Se reparten por igual entre las tres'], c=0, a='Preanalítica',
   w='La fase analítica está muy controlada (equipos estables, control de calidad interno y externo). La preanalítica, en cambio, ocurre en buena parte fuera del laboratorio y depende de muchas personas: pedido, preparación, extracción, identificación y transporte.')
it('ms', 'pre', 'Señalá cuáles de los siguientes son errores de la fase preanalítica:',
   o=['Tubo mal identificado', 'Tubo con anticoagulante que no corresponde', 'Calibración vencida del autoanalizador',
      'Suero no separado del coágulo a tiempo', 'Transcripción equivocada del resultado en el informe', 'Muestra hemolizada por mala técnica de extracción'],
   c=[0, 1, 3, 5], a='Identificación, anticoagulante, suero sin separar y hemólisis',
   w='La calibración vencida es un error analítico y la transcripción del informe es posanalítica.')
it('mc', 'pre', 'Una muestra llega francamente hemolizada y el pedido incluye potasio. ¿Qué corresponde hacer?',
   o=['Informar el potasio aclarando que hay hemólisis', 'Rechazar la muestra y pedir una nueva extracción',
      'Restar un factor de corrección al resultado', 'Centrifugar de nuevo y medir'], c=1, a='Rechazar la muestra y pedir nueva extracción',
   w='El glóbulo rojo tiene una concentración de potasio muchísimo mayor que el plasma, así que la hemólisis lo falsea al alza de forma impredecible. No existe un factor de corrección válido: la conducta es rechazar y repetir la extracción.')
it('ms', 'pre', '¿Qué determinaciones se ven falsamente aumentadas por hemólisis?',
   o=['Potasio', 'LDH', 'ASAT (GOT)', 'Sodio', 'Albúmina'], c=[0, 1, 2], a='Potasio, LDH y ASAT',
   w='Son componentes abundantes en el glóbulo rojo. El sodio, en cambio, tiende a bajar levemente por dilución, porque es mayor en el plasma que dentro del eritrocito.')
it('mc', 'pre', '¿Para qué sirve el fluoruro de sodio en el tubo de glucemia?',
   o=['Para inhibir la glucólisis de leucocitos y eritrocitos', 'Para evitar la coagulación quelando el calcio',
      'Para estabilizar las enzimas del suero', 'Para evitar la hemólisis'], c=0, a='Inhibe la glucólisis',
   w='El fluoruro inhibe la enolasa. Sin él, la glucosa de la muestra cae entre 5 y 10 mg/dL por hora a temperatura ambiente, y el paciente puede quedar mal clasificado.')
it('ms', 'pre', 'Sobre bioseguridad en el laboratorio clínico, señalá lo correcto:',
   o=['Toda muestra se maneja como potencialmente infecciosa', 'Las agujas se reencapuchan antes de descartarlas',
      'El material punzocortante va a descartador rígido', 'Se puede pipetear con la boca si la muestra es de un paciente sano',
      'Los laboratorios se clasifican en cuatro niveles de bioseguridad según el agente que manipulan'],
   c=[0, 2, 4], a='Precauciones universales, descartador rígido y cuatro niveles',
   w='Reencapuchar la aguja es la causa más frecuente de pinchazo accidental, y el pipeteo con la boca está prohibido sin excepción.')

# --- calidad ---
it('mc', 'cal', 'Un método da siempre resultados 8 mg/dL por encima del valor verdadero, con muy poca dispersión. ¿Qué problema tiene?',
   o=['Error sistemático (sesgo): es preciso pero no exacto', 'Error aleatorio: es exacto pero no preciso',
      'Los dos errores a la vez', 'Ninguno: lo que importa es la precisión'], c=0, a='Error sistemático: preciso pero inexacto',
   w='La poca dispersión habla de buena precisión; el corrimiento constante respecto del valor verdadero es sesgo, y se corrige recalibrando o cambiando el calibrador o el lote de reactivo.')
it('mc', 'cal', 'En una carta de Levey-Jennings aparecen diez puntos consecutivos por encima de la media, todos dentro de ±2 DE. ¿Qué indica?',
   o=['Nada: están dentro de ±2 DE', 'Regla 10x: error sistemático, hay que investigar y corregir',
      'Regla 1-3s: error aleatorio', 'Que hay que ampliar los límites del control'], c=1, a='Regla 10x: error sistemático',
   w='Aunque cada punto esté dentro de límites, la probabilidad de que diez caigan del mismo lado por azar es mínima: es la firma de una deriva (reactivo, calibrador, lámpara, temperatura).')
it('ms', 'cal', 'Señalá las afirmaciones correctas sobre el control de calidad:',
   o=['El control interno usa materiales de concentración conocida corridos junto con los pacientes',
      'El control externo compara el resultado del laboratorio con el de un grupo de pares',
      'El control interno por sí solo detecta bien el sesgo frente a otros laboratorios',
      'La regla 1-2s se usa como alerta y no como criterio de rechazo',
      'El CV % se calcula como desvío estándar dividido la media por cien'],
   c=[0, 1, 3, 4], a='Todas menos la del sesgo',
   w='El control interno vigila la estabilidad del propio sistema, pero si el método está corrido de entrada el control interno no lo ve: para eso está la evaluación externa de la calidad.')
it('mc', 'cal', 'El laboratorio incorpora un método comercial y lo usa exactamente como indica el fabricante. Según ISO 15189, ¿qué corresponde?',
   o=['Verificar el desempeño en las propias condiciones antes de informar', 'Validarlo completo como si fuera un método propio',
      'Nada, porque el fabricante ya lo validó', 'Solo comparar con el método anterior una vez por año'], c=0, a='Verificar el desempeño',
   w='Validar es demostrar que el método sirve para un uso nuevo (método propio o modificado). Cuando se usa un método comercial tal cual, alcanza con verificar en el laboratorio precisión, veracidad e intervalo de medida.')

# --- referencia ---
it('mc', 'ref', 'El intervalo de referencia se construye habitualmente con:',
   o=['El 95 % central de los valores de la población de referencia (percentilos 2,5 y 97,5)',
      'El 100 % de los valores observados', 'La media ± 1 desvío estándar', 'El rango entre el mínimo y el máximo observados'],
   c=0, a='El 95 % central',
   w='De ahí se desprende algo importante: por definición, un 5 % de personas sanas queda fuera del intervalo. Un valor apenas afuera no es sinónimo de enfermedad.')
it('ms', 'ref', '¿De qué dependen los intervalos de referencia biológicos?',
   o=['De la población de referencia (edad, sexo, región, hábitos)', 'Del procedimiento de medida usado',
      'Son universales y se pueden tomar de cualquier libro', 'Deberían informarse junto con el resultado del paciente'],
   c=[0, 1, 3], a='De la población y del método; se informan junto al resultado',
   w='Los intervalos publicados solo son utilizables si describen sin ambigüedad la población y el método, y coinciden con los del paciente. Lo correcto es comparar contra los límites del laboratorio que midió.')
it('mc', 'ref', '¿Qué es un valor crítico o valor de pánico?',
   o=['Cualquier resultado fuera del intervalo de referencia', 'Un resultado que implica riesgo vital y obliga a comunicarlo de inmediato al médico',
      'Un resultado que supera el límite de linealidad del método', 'El valor que dispara una alarma de control de calidad'],
   c=1, a='Riesgo vital: comunicación inmediata',
   w='No alcanza con informarlo: hay que avisar al médico tratante sin demora y registrar a quién se avisó, cuándo y quién hizo la comunicación.')
it('prob', 'ref', 'Para la creatinina sérica se conocen un CVA = 3,0 % y un CVI = 6,0 %. Calculá el valor de referencia de cambio al 95 % de confianza '
   'y decidí si pasar de 1,00 a 1,15 mg/dL en un paciente representa un cambio real.',
   pi='El VRC combina la variación del método y la variación propia del paciente; el √2 aparece porque son dos mediciones.',
   d=['CVA = 3,0 % · CVI = 6,0 %', 'z = 1,96 para 95 % de confianza', 'Resultado anterior 1,00 mg/dL · actual 1,15 mg/dL'],
   s=[{'t': 'Variación total', 'f': 'CVT = √(CVA² + CVI²)', 'c': 'CVT = √(3,0² + 6,0²) = √45 = 6,7 %', 'r': 'CVT ≈ 6,7 %'},
      {'t': 'Valor de referencia de cambio', 'f': 'VRC = √2 × z × CVT', 'c': 'VRC = 1,414 × 1,96 × 6,7 % = 18,6 %', 'r': 'VRC ≈ 18,6 %'},
      {'t': 'Cambio observado', 'f': '% cambio = (actual − anterior)/anterior × 100', 'c': '(1,15 − 1,00)/1,00 × 100 = 15 %',
       'r': '15 % < 18,6 %: no supera el VRC'}],
   a='VRC ≈ 18,6 %. El cambio observado es de 15 %, menor que el VRC, así que no se puede afirmar que el paciente haya cambiado: entra dentro de la variabilidad biológica y analítica.',
   x='Es el cálculo que justifica no alarmarse (ni alarmar al médico) por diferencias chicas entre dos controles.')
it('mc', 'ref', 'El delta check de sodio salta en un paciente internado estable: el valor pasó de 140 a 118 mmol/L en seis horas. ¿Cuál es la primera sospecha?',
   o=['Un error preanalítico, típicamente intercambio o mala identificación de la muestra', 'Una hiponatremia verdadera, hay que informar sin más',
      'Un error de calibración del equipo', 'Que el VRC del sodio es muy amplio'], c=0, a='Error preanalítico (muestra cambiada)',
   w='El sodio tiene una variabilidad biológica muy baja: un salto así en un paciente estable es, antes que nada, sospecha de muestra equivocada. Por eso el delta check es, en la práctica, un detector de errores preanalíticos. Se verifica la identificación y se repite antes de informar.')

# --- enzimología ---
it('mc', 'enz', 'En el laboratorio clínico, cuando se pide una enzima lo que habitualmente se mide es:',
   o=['Su actividad catalítica', 'Su concentración de masa', 'Su peso molecular', 'Su punto isoeléctrico'],
   c=0, a='La actividad catalítica',
   w='Se mide la velocidad con la que transforma el sustrato, en condiciones definidas. Medir la masa (inmunoensayo) es posible y se usa en algunos casos puntuales, pero no es lo habitual.')
it('mc', 'enz', '¿Por qué los ensayos enzimáticos trabajan con exceso de sustrato?',
   o=['Para que la velocidad dependa solo de la cantidad de enzima', 'Para que la reacción sea más lenta y fácil de leer',
      'Para bajar el costo del reactivo', 'Para evitar la interferencia de la hemólisis'], c=0, a='Para que la velocidad dependa solo de la enzima',
   w='Con la enzima saturada se trabaja en cinética de orden cero: la velocidad es máxima y proporcional a la cantidad de enzima presente, que es justo lo que se quiere cuantificar.')
it('mc', 'enz', 'La Km de una enzima:',
   o=['Es la concentración de sustrato a la que la velocidad es la mitad de la máxima; a mayor Km, menor afinidad',
      'Es la velocidad máxima de la reacción', 'Es la cantidad de enzima que transforma 1 µmol por minuto',
      'Aumenta cuando aumenta la cantidad de enzima'], c=0, a='Sustrato al 50 % de la Vmax; mayor Km, menor afinidad',
   w='La Km refleja la probabilidad de que el complejo enzima-sustrato se disocie frente a la de que se forme, y no depende de la cantidad de enzima.')
it('mc', 'enz', 'Una Unidad Internacional (UI) de actividad enzimática es la cantidad de enzima que:',
   o=['Transforma 1 µmol de sustrato por minuto', 'Transforma 1 mol de sustrato por segundo',
      'Transforma 1 mmol de sustrato por hora', 'Produce un cambio de absorbancia de 1,000'], c=0, a='1 µmol de sustrato por minuto',
   w='La que transforma 1 mol por segundo es el katal. Equivalencias: 1 UI/L = 16,7 nkat/L y 1 kat = 60 × 10⁶ UI.')
it('mc', 'enz', '¿Por qué el NADH se usa tanto como indicador en los ensayos enzimáticos?',
   o=['Porque absorbe a 340 nm y su forma oxidada NAD⁺ no', 'Porque es coloreado a simple vista',
      'Porque precipita al terminar la reacción', 'Porque fluoresce en el visible'], c=0, a='Absorbe a 340 nm y el NAD⁺ no',
   w='Eso permite seguir la reacción como aparición o desaparición de absorbancia a 340 nm, aun cuando ni el sustrato ni el producto de la enzima que interesa sean medibles.')
it('ms', 'enz', 'Compará los ensayos de punto final y los cinéticos:',
   o=['El cinético lee en varios puntos y calcula la pendiente', 'El de punto final lee una sola vez, al terminar o a tiempo fijo',
      'El cinético permite detectar agotamiento de sustrato o muestras con actividad muy alta', 'El de punto final es el que se usa en la rutina de enzimas',
      'El de punto final es el de las tiras reactivas y los glucómetros'],
   c=[0, 1, 2, 4], a='Todas menos que el punto final sea el de rutina',
   w='En la rutina de enzimas se usa el monitoreo continuo, justamente porque permite comprobar que se midió en la zona lineal.')

# --- hidratos de carbono ---
it('mc', 'hc', '¿Qué células del islote de Langerhans producen insulina y qué proporción representan?',
   o=['Las beta, alrededor del 80 %', 'Las alfa, alrededor del 20 %', 'Las delta, en muy baja proporción', 'Las PP, alrededor del 50 %'],
   c=0, a='Las beta, cerca del 80 %',
   w='Las alfa (unas 20 %, periféricas) producen glucagón y las delta, en poca proporción, somatostatina, que inhibe la secreción de insulina y de glucagón.')
it('ms', 'hc', 'Señalá los criterios diagnósticos de diabetes:',
   o=['HbA1c ≥ 6,5 %', 'Glucemia plasmática en ayunas ≥ 126 mg/dL', 'Glucemia ≥ 200 mg/dL a las 2 h de una PTOG con 75 g',
      'Glucemia al azar > 200 mg/dL con síntomas clásicos', 'Glucemia en ayunas ≥ 100 mg/dL', 'Glucosuria positiva'],
   c=[0, 1, 2, 3], a='HbA1c ≥ 6,5 %, ayunas ≥ 126, PTOG ≥ 200 y al azar > 200 con síntomas',
   w='Entre 100 y 125 mg/dL en ayunas se habla de glucemia en ayunas alterada (prediabetes). La glucosuria no es criterio diagnóstico: aparece recién por encima del umbral renal, alrededor de 180 mg/dL, y su ausencia no descarta nada.')
it('mc', 'hc', 'Un paciente asintomático tiene una glucemia en ayunas de 131 mg/dL. ¿Qué corresponde?',
   o=['Repetir la determinación para confirmar antes de diagnosticar', 'Diagnosticar diabetes con ese solo valor',
      'Informarlo como prediabetes', 'Pedir glucosuria para confirmar'], c=0, a='Repetir para confirmar',
   w='Salvo en el paciente sintomático con glucemia al azar mayor a 200, el criterio debe confirmarse con una segunda determinación, que puede ser el mismo test u otro de los criterios.')
it('mc', 'hc', '¿Por qué se eligieron 126 mg/dL en ayunas y 200 mg/dL posprandiales como puntos de corte?',
   o=['Porque es a partir de esos valores que aparece la retinopatía diabética', 'Porque son los percentilos 97,5 de la población sana',
      'Porque es el umbral renal de la glucosa', 'Porque son los límites de linealidad del método de hexoquinasa'],
   c=0, a='Por la aparición de retinopatía diabética',
   w='Los cortes no son estadísticos sino clínicos: se alinearon con el riesgo de la complicación microvascular característica.')
it('ms', 'hc', 'Sobre la diabetes tipo 1, señalá lo correcto:',
   o=['Hay destrucción autoinmune de la célula beta por linfocitos T', 'El 90-95 % de los pacientes porta HLA-DR3 o DR4',
      'Más del 90 % tiene anticuerpos anti-islote al debutar', 'Se asocia a tiroiditis de Hashimoto y celiaquía',
      'Es la forma más frecuente de diabetes'], c=[0, 1, 2, 3], a='Todas menos que sea la más frecuente',
   w='Solo una de cada veinte personas con diabetes tiene tipo 1; la gran mayoría es tipo 2.')
it('mc', 'hc', 'GLUT-4, el transportador insulinodependiente, está principalmente en:',
   o=['Músculo y tejido adiposo', 'Hígado y páncreas', 'Intestino y riñón', 'Cerebro y glóbulo rojo'],
   c=0, a='Músculo y tejido adiposo',
   w='GLUT-2 está en hígado y páncreas (no depende de insulina y tiene alta Km, lo que le permite funcionar como sensor de glucemia), y los SGLT son los cotransportadores con sodio del intestino y el riñón.')

# --- monitoreo ---
it('mc', 'mon', 'Una muestra de sangre para glucemia queda 3 horas a temperatura ambiente en tubo sin fluoruro y sin separar. ¿Qué pasa con el resultado?',
   o=['Baja entre 15 y 30 mg/dL respecto del valor real', 'Sube por hemoconcentración', 'No cambia si está tapada', 'Se vuelve indetectable'],
   c=0, a='Baja entre 15 y 30 mg/dL',
   w='La glucólisis de leucocitos y eritrocitos consume entre 5 y 10 mg/dL por hora. Con tres horas la pérdida es suficiente para reclasificar a un paciente de diabético a normal.')
it('mc', 'mon', '¿Qué período de control metabólico refleja la HbA1c?',
   o=['Los últimos 2 a 3 meses', 'Las últimas 24 horas', 'Las últimas 1 a 3 semanas', 'Los últimos 6 meses'],
   c=0, a='2 a 3 meses',
   w='Refleja la vida media del glóbulo rojo. La que refleja 1 a 3 semanas es la fructosamina, porque sigue el recambio de las proteínas séricas.')
it('ms', 'mon', 'En un paciente con anemia hemolítica y diabetes, ¿qué conviene tener en cuenta para el seguimiento?',
   o=['La HbA1c puede estar falsamente baja porque el glóbulo rojo vive menos', 'La fructosamina no se afecta por anemias ni hemoglobinopatías',
      'La HbA1c no se altera nunca', 'Conviene apoyarse en la fructosamina o en el perfil de glucemias'],
   c=[0, 1, 3], a='HbA1c falsamente baja; usar fructosamina o perfil glucémico',
   w='Todo lo que acorte la vida del eritrocito baja la HbA1c sin que mejore el control real, y las hemoglobinopatías además interfieren en varios métodos de medición.')
it('mc', 'mon', '¿Por qué el péptido C mide mejor la secreción endógena de insulina que la insulinemia?',
   o=['Porque se cosecreta en forma equimolar y casi no tiene primer paso hepático', 'Porque tiene vida media más corta',
      'Porque se mide en orina', 'Porque no lo afecta la glucemia'], c=0, a='Cosecreción equimolar y sin primer paso hepático',
   w='La insulina sufre un primer paso hepático importante y, además, en un paciente tratado con insulina exógena la insulinemia medida incluye la que se inyectó. El péptido C solo refleja lo que produce el páncreas.')
it('mc', 'mon', 'La excreción urinaria de albúmina de un paciente diabético es de 120 mg/día en tres muestras. ¿Cómo se informa?',
   o=['Microalbuminuria (albuminuria moderadamente aumentada)', 'Normoalbuminuria', 'Albuminuria franca (macroalbuminuria)', 'Proteinuria nefrótica'],
   c=0, a='Microalbuminuria',
   w='Normal es menos de 30 mg/día, microalbuminuria entre 30 y 300 y albuminuria franca por encima de 300. Es marcador temprano de injuria renal y, en la tipo 2, predictor de riesgo cardiovascular; se pesquisa una vez al año.')
it('ms', 'mon', 'En una cetoacidosis diabética se espera encontrar:',
   o=['Hiperglucemia', 'Acidosis metabólica con anión gap aumentado', 'Cuerpos cetónicos en sangre y orina',
      'Aumento del pH sanguíneo', 'Respiración de Kussmaul y aliento cetónico'],
   c=[0, 1, 2, 4], a='Todas menos el aumento del pH',
   w='Es una acidosis: el pH baja. Ojo también con las tiras de cetonuria, que detectan acetoacetato por reacción con nitroprusiato pero no el beta-hidroxibutirato, que es cerca del 79 % de los cuerpos cetónicos de la cetoacidosis.')

# --- hepato ---
it('mc', 'hep', '¿Cuál de las dos transaminasas es más hepatoespecífica?',
   o=['ALAT (ALT, GPT)', 'ASAT (AST, GOT)', 'Las dos por igual', 'Ninguna, son de uso muscular'],
   c=0, a='ALAT',
   w='La ASAT está además en corazón, músculo, riñón, bazo, pulmón y cerebro, y tiene una fracción mitocondrial. La ALAT es citoplasmática y mucho más concentrada en el hígado.')
it('mc', 'hep', 'Un paciente tiene ASAT/ALAT = 2,5 con GGT muy elevada. ¿Qué orienta ese patrón?',
   o=['Hepatopatía alcohólica', 'Hepatitis viral aguda', 'Colestasis obstructiva pura', 'Daño muscular'],
   c=0, a='Hepatopatía alcohólica',
   w='Un cociente mayor a 2 con GGT alta es el patrón clásico del alcohol. En la hepatitis viral aguda el cociente suele ser menor a 1 y las transaminasas suben diez veces o más.')
it('mc', 'hep', 'La FAL está elevada y hay que decidir si el origen es hepático u óseo. ¿Qué se pide?',
   o=['GGT o 5-nucleotidasa', 'ALAT', 'LDH', 'Amilasa'], c=0, a='GGT o 5´N',
   w='Las dos son colestásicas y no se elevan en la patología ósea: si acompañan a la FAL, el origen es hepatobiliar; si están normales, hay que pensar en hueso, crecimiento o embarazo.')
it('ms', 'hep', '¿Qué parámetros evalúan la función de síntesis del hígado?',
   o=['Albúmina', 'Tiempo de protrombina o RIN', 'Pseudocolinesterasa', 'Transaminasas', 'Fosfatasa alcalina'],
   c=[0, 1, 2], a='Albúmina, tiempo de protrombina y pseudocolinesterasa',
   w='Las transaminasas marcan citólisis y la FAL colestasis: ninguna mide reserva funcional. En el daño agudo se altera primero el tiempo de protrombina (los factores tienen vida media corta) y la albúmina recién cae en la hepatopatía crónica, porque vive unos 20 días.')
it('mc', 'hep', 'Un paciente tiene bilirrubina total alta a expensas de la indirecta, con transaminasas y FAL normales y sin coluria. ¿Qué es lo más probable?',
   o=['Hemólisis o síndrome de Gilbert', 'Obstrucción de la vía biliar', 'Hepatitis aguda', 'Cirrosis descompensada'],
   c=0, a='Hemólisis o Gilbert',
   w='La bilirrubina no conjugada no es hidrosoluble y por eso no aparece en orina (sin coluria). Con enzimas normales, las causas típicas son el aumento de producción (hemólisis) o el defecto de conjugación (Gilbert).')
it('mc', 'hep', 'La pseudocolinesterasa (butirilcolinesterasa) sérica disminuye en:',
   o=['Hepatitis, cirrosis e intoxicación por organofosforados', 'Colestasis extrahepática', 'Infarto de miocardio', 'Enfermedad ósea de Paget'],
   c=0, a='Hepatopatía e intoxicación por organofosforados',
   w='La sintetiza el hígado, así que baja cuando cae la función de síntesis, y los organofosforados la inhiben; por eso se usa como marcador de exposición.')

# --- cardio ---
it('mc', 'car', '¿Cuál es hoy el marcador de elección para el diagnóstico de infarto agudo de miocardio?',
   o=['Troponina cardíaca I o T', 'CK total', 'Mioglobina', 'LDH con patrón invertido'],
   c=0, a='Troponina cardíaca I o T',
   w='Es la más específica de músculo cardíaco. La CK total es sensible pero inespecífica, la mioglobina es precoz pero inespecífica y la LDH quedó en desuso.')
it('mc', 'car', 'Según la definición universal de infarto, una troponina elevada alcanza para diagnosticarlo:',
   o=['No: hace falta un valor por encima del percentilo 99 más curva de ascenso o descenso en mediciones seriadas',
      'Sí, cualquier troponina por encima del valor de referencia es infarto',
      'Solo si además hay elevación del ST en el electrocardiograma', 'Solo si la CK-MB también está elevada'],
   c=0, a='Hace falta el percentilo 99 más una curva dinámica',
   w='La troponina también sube en insuficiencia cardíaca, miocarditis, embolia de pulmón, sepsis e insuficiencia renal. Lo que distingue al evento agudo es el patrón dinámico entre dos muestras seriadas.')
it('mc', 'car', 'Un paciente tiene CK total alta y un índice CK-MB del 3 %. ¿Qué sugiere?',
   o=['Origen en músculo esquelético', 'Infarto agudo de miocardio', 'Presencia de macroenzimas', 'Daño cerebral'],
   c=0, a='Músculo esquelético',
   w='El índice de origen cardíaco está entre 6 y 20 %. Por debajo de 6 % con CK total alta, lo esperable es ejercicio intenso, traumatismo, inyección intramuscular o miopatía. Por encima del 20 % hay que sospechar CK-BB o macroenzimas.')
it('mc', 'car', 'A un paciente que cursa el tercer día de un infarto se le sospecha reinfarto. ¿Qué marcador es más útil?',
   o=['CK-MB, porque ya volvió a valores normales a las 48-72 horas', 'Troponina, porque sigue elevada',
      'LDH, porque es tardía', 'Mioglobina, porque es muy específica'], c=0, a='CK-MB',
   w='La troponina permanece alta entre 7 y 14 días, así que no distingue el evento nuevo. La CK-MB, que normaliza en 2 o 3 días, vuelve a subir si hay un nuevo episodio de necrosis.')
it('mc', 'car', '¿Cuál es el marcador más precoz de daño miocárdico y cuál es su limitación?',
   o=['La mioglobina: sube en 1 a 3 horas pero es muy poco específica', 'La troponina: sube en 1 hora y es específica',
      'La CK-MB: sube en 30 minutos', 'La LDH: sube en 2 horas'], c=0, a='Mioglobina: precoz pero inespecífica',
   w='Al estar también en músculo esquelético, su mayor utilidad es el valor predictivo negativo: si a las pocas horas está normal, el daño miocárdico es poco probable.')
it('mc', 'car', 'Para evaluar insuficiencia cardíaca y no isquemia, el marcador es:',
   o=['BNP o NT-proBNP', 'Troponina T', 'CK-MB', 'Mioglobina'], c=0, a='BNP o NT-proBNP',
   w='Los péptidos natriuréticos se liberan por estiramiento de la pared ventricular y se usan sobre todo para descartar insuficiencia cardíaca en el paciente con disnea.')

# --- gastro ---
it('mc', 'gas', 'Un paciente tiene esteatorrea con prueba de D-xilosa normal. ¿Dónde está el problema?',
   o=['En la digestión: insuficiencia pancreática exocrina', 'En la mucosa del intestino delgado',
      'En el estómago', 'En el colon'], c=0, a='Insuficiencia pancreática exocrina',
   w='La xilosa se absorbe directamente, sin necesidad de digestión previa: si está normal, la mucosa funciona. La grasa en materia fecal con mucosa sana apunta a falta de lipasa (o de sales biliares).')
it('prob', 'gas', 'En un esteatocrito, la fracción grasa del capilar mide 6 mm y la fracción sólida 94 mm. Calculá el resultado e interpretalo.',
   pi='Es una relación entre la columna grasa y la columna total del capilar.',
   d=['FG = 6 mm · FS = 94 mm', 'Fronterizo: 2 a 4 % · Patológico: más de 4 %'],
   s=[{'t': 'Fórmula', 'f': 'Esteatocrito % = FG/(FG + FS) × 100', 'c': '6/(6 + 94) × 100 = 6/100 × 100', 'r': '6 %'},
      {'t': 'Interpretación', 'e': 'El punto de corte de patológico es 4 %.', 'r': '6 % > 4 %: patológico, compatible con esteatorrea'}],
   a='Esteatocrito = 6 %, patológico (compatible con esteatorrea). Corresponde seguir con un estudio cuantitativo de grasa en materia fecal de 72 horas y buscar la causa.')
it('mc', 'gas', 'El método de referencia cuantitativo para esteatorrea es:',
   o=['Grasa en materia fecal de 72 horas (van de Kamer) con dieta de carga controlada', 'Esteatocrito',
      'Sudán III en fresco', 'Elastasa fecal'], c=0, a='Grasa fecal de 72 horas',
   w='Se saponifican los lípidos con hidróxido de potasio alcohólico, se hidrolizan los jabones con ácido clorhídrico y se titulan los ácidos grasos con hidróxido de sodio 0,1 N. Es engorroso (dieta de 5 días y recolección de 48 horas) pero sigue siendo el patrón; el esteatocrito y el Sudán son de tamizaje.')
it('mc', 'gas', '¿Para qué sirve el clearance de alfa-1-antitripsina en materia fecal?',
   o=['Para detectar enteropatía perdedora de proteínas', 'Para evaluar insuficiencia pancreática',
      'Para diagnosticar celiaquía', 'Para medir absorción de grasas'], c=0, a='Enteropatía perdedora de proteínas',
   w='La alfa-1-antitripsina no se absorbe ni se digiere en el intestino, así que si aparece en materia fecal es porque hubo pérdida de proteínas plasmáticas hacia la luz intestinal.')
it('mc', 'gas', 'En la sospecha de pancreatitis aguda, ¿qué enzima es más específica y se mantiene elevada más tiempo?',
   o=['Lipasa', 'Amilasa', 'Fosfatasa alcalina', 'GGT'], c=0, a='Lipasa',
   w='La amilasa sube antes pero también lo hace en patología de glándula salival, perforación y embarazo ectópico, y normaliza en 2 o 3 días. La lipasa es más específica de páncreas y permanece elevada más días.')

# --- citometría ---
it('mc', 'cit', 'En citometría de flujo, la dispersión frontal (FSC) y la lateral (SSC) informan, respectivamente:',
   o=['Tamaño celular y complejidad o granularidad interna', 'Granularidad y tamaño',
      'Fluorescencia y tamaño', 'Viabilidad y tamaño'], c=0, a='Tamaño y granularidad',
   w='Con solo esos dos parámetros, en sangre entera lisada ya se separan linfocitos (chicos y poco granulares), monocitos y granulocitos (los más granulares).')
it('ms', 'cit', 'Señalá lo correcto sobre el citómetro de flujo:',
   o=['Las células pasan de a una frente al haz de luz', 'Tiene un sistema fluídico, uno óptico y uno electrónico',
      'En el dot plot cada punto representa una célula', 'Mide células en un corte histológico', 'Gatillar (gating) es seleccionar una población para analizarla aparte'],
   c=[0, 1, 2, 4], a='Todas menos la del corte histológico',
   w='Trabaja con suspensión celular: sangre, médula ósea, líquidos o tejido disgregado, nunca con un corte.')
it('mc', 'cit', 'El inmunofenotipo de una célula plasmática mielomatosa, a diferencia de la normal, típicamente es:',
   o=['CD19 negativa, CD56 positiva y con restricción de cadena liviana', 'CD19 positiva, CD56 negativa y cadenas livianas policlonales',
      'CD38 y CD138 negativas', 'CD45 muy fuerte y CD27 fuerte'], c=0, a='CD19−, CD56+ y restricción de cadena liviana',
   w='Las dos son CD38+ y CD138+ (son células plasmáticas). Lo que marca la clonalidad patológica es la pérdida de CD19, la ganancia de CD56, el CD27 débil o negativo y, sobre todo, la restricción kappa o lambda: una población normal es policlonal.')
it('mc', 'cit', '¿Qué significa que los antígenos de superficie se nombren con el sistema CD?',
   o=['Cluster of differentiation: grupos de anticuerpos que reconocen una misma molécula de superficie',
      'Cell death: marcadores de apoptosis', 'Cytometric detector: el canal del equipo donde se leen',
      'Chain domain: el dominio de la cadena pesada'], c=0, a='Cluster of differentiation',
   w='Es la nomenclatura internacional que agrupa los anticuerpos monoclonales que reconocen una misma molécula; el conjunto de CD que expresa una célula define su inmunofenotipo.')

data = {'key': K, 'items': items, 'teoria': teoria, 'exams': [], 'lessons': {}}
json.dump(data, open(f'site/data/{K}.json', 'w'), ensure_ascii=False)
b = json.load(open('site/bank.json'))
b['materias'] = [m for m in b['materias'] if m['key'] != K]
b['materias'].append({'key': K, 'nombre': 'Análisis Clínicos I (Bioquímica)', 'corto': 'Análisis Clínicos I',
                      'color': '#7b1fa2', 'n': len(items), 'nt': len(teoria)})
json.dump(b, open('site/bank.json', 'w'), ensure_ascii=False)
p = json.load(open('site/pref.json')); p['ac1'] = K; json.dump(p, open('site/pref.json', 'w'), ensure_ascii=False)
print(len(items), 'items ·', len(teoria), 'temas')
