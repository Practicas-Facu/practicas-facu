# -*- coding: utf-8 -*-
# Materia nueva: Biotecnología Farmacéutica (plan 42, 5.º año).
# Fuente: carpeta «42. Biotecnologia Farmaceutica» del Drive, leída desde el disco:
# apuntes de clase (carpeta LUCHO), resúmenes de 2.º parcial y final, ejercitación pre parcial y los PPT de cátedra.
import json
K = 'biotec'
INT, VEC, CLO, EXP, MIC, CEL, BIOR, INM, VEG, ANI, DOWN, BIOR2 = (
 'Introducción y conceptos generales', 'Vectores y enzimas de restricción', 'Clonado y métodos de screening',
 'Expresión de proteínas en sistemas heterólogos', 'Microbiología industrial y cinética de crecimiento',
 'Cultivo de células animales', 'Biorreactores y sistemas de cultivo', 'Inmovilización de biocatalizadores',
 'Biotecnología vegetal', 'Biotecnología animal', 'Operaciones downstream', 'Biorremediación')
SRE = 'Ejercitación pre parcial de Biotecnología (resuelta), carpeta «42. Biotecnologia Farmaceutica»'
SRC = 'Apuntes de clase y PPT de cátedra de Biotecnología, carpeta «42. Biotecnologia Farmaceutica»'
OJE = 'Consigna de la ejercitación pre parcial con la respuesta que trae el propio archivo, revisada por Claude.'
OJC = 'Pregunta de práctica armada con los apuntes de clase: no es una consigna de la cátedra.'
items = []
def add(k, t, q, a, src=SRC, ojo=OJC, **kw):
    o = {'id': f'bt-{len(items)+1:03d}', 'm': K, 'k': k, 't': t, 'q': q, 'a': a, 'src': src, 'ojo': ojo}
    o.update(kw); o['t0'] = t; items.append(o)
def mc(t, q, ops, c, x, **kw): add('mc', t, q, ops[c], o=ops, c=c, x=x, **kw)
def ms(t, q, ops, c, a, x, **kw): add('ms', t, q, a, o=ops, c=c, x=x, **kw)
def vf(t, q, c, x, **kw): add('vf', t, q, ('Verdadero. ' if c else 'Falso. ') + x, c=c, **kw)

# ---- Ejercitación pre parcial ----
add('open', INT, 'Definí biotecnología.', 'Cualquier técnica que utilice organismos, o partes de organismos, para obtener o modificar productos, mejorar plantas o animales, o desarrollar microorganismos para usos específicos. '
    'Se apoya en que la información contenida en el ADN de un organismo puede ser leída por otro completamente distinto, y que las proteínas resultantes son equivalentes a las del organismo original.', src=SRE, ojo=OJE)
mc(VEC, 'La tecnología de ADN recombinante se utiliza para:', ['Juntar dos fragmentos de ADN de especies diferentes', 'Mover genes de función conocida de un organismo a otro',
    'Producir nuevos medicamentos y vacunas más seguras', 'Todas son correctas'], 3,
    'También se usa en enfermedades genéticas, agentes de biocontrol, mejora del valor nutricional de alimentos, plásticos biodegradables y control de enfermedades virales.', src=SRE, ojo=OJE)
mc(VEC, '¿Cuál de las siguientes afirmaciones sobre los plásmidos NO es correcta?', ['Son moléculas de ADN de doble cadena', 'Son extracromosomales',
    'Se replican en forma autónoma en células eucariontes', 'Poseen entre 1,6 y 200 kb'], 2,
    'Se replican autónomamente dentro de una bacteria, es decir en procariotas.', src=SRE, ojo=OJE)
ms(VEC, '¿Qué funciones codifican los plásmidos?', ['Resistencia a antibióticos y a metales pesados', 'Degradación de compuestos orgánicos (Pseudomonas)',
    'Producción de toxinas (enterotoxinas de E. coli)', 'Producción de bacteriocinas', 'Inducción de tumores en plantas'], [0, 1, 2, 3, 4],
    'Todas.', 'También sistemas de restricción-modificación y producción de antibióticos, como en Streptomyces.', src=SRE, ojo=OJE)
mc(VEC, 'Señalá la afirmación incorrecta sobre las características de los vectores.', ['Se construyen a partir de plásmidos, bacteriófagos, virus, cósmidos y cromosomas artificiales',
    'Poseen secuencias que permiten su replicación', 'Tienen capacidad de autorreplicarse el material foráneo que transportan',
    'Poseen marcadores de selección que confieren propiedades fenotípicas a la célula huésped'], 2,
    'El vector se replica, pero transfiere material genético foráneo que por sí solo no tiene capacidad de autorreplicarse. Sus tres elementos comunes son el ORI, el sitio de clonado múltiple y los marcadores de selección.', src=SRE, ojo=OJE)
mc(CLO, 'En el screening por α-complementación, las células que poseen el fragmento de interés:', ['Dan colonias azules', 'Dan colonias incoloras (blancas)', 'No dan colonias', 'Dan colonias azules y blancas'], 1,
    'E. coli sintetiza una β-galactosidasa que hidroliza el sustrato cromogénico X-gal y da un compuesto azul insoluble. Si se inserta ADN exógeno en la zona de policlonado, la subunidad α resultante no complementa la actividad enzimática: esas colonias no metabolizan el X-gal y se ven blancas.', src=SRE, ojo=OJE)
add('open', CLO, '¿Qué es la α-complementación y por qué funciona?',
    'La β-galactosidasa (gen lacZ) tiene dos dominios unidos por enlace peptídico, α y β. Si se rompe ese enlace, los dos dominios quedan sueltos pero pueden volver a asociarse dentro de la célula sin enlace peptídico, como si fueran dos dímeros, y recuperan la actividad. '
    'Como el fragmento α es corto, se coloca su secuencia en el vector de clonado como marcador de screening, y la parte β queda en la bacteria. Cuando el vector está vacío, los dos fragmentos se complementan y la colonia es azul; cuando el inserto interrumpe la secuencia α, no hay complementación y la colonia es blanca. '
    'La alternativa es la PCR en colonia, pero la α-complementación es la más usada porque da la respuesta directamente como un color.')
add('open', MIC, 'Diferenciá metabolito primario de metabolito secundario.',
    'Primarios: estructuras sencillas que participan de vías metabólicas esenciales, prácticamente idénticos en todos los organismos y baratos de producir. Son componentes esenciales (proteínas, ácidos nucleicos, polisacáridos, ácidos grasos) y derivados del metabolismo intermedio (azúcares, ácidos orgánicos, alcoholes, vitaminas, aminoácidos). Se producen en la fase exponencial; la propia biomasa se considera un metabolito primario. '
    'Secundarios: moléculas más complejas, de vías no esenciales, muy variados y dependientes de la especie. Pueden ser productos de desecho que sirven de sustrato a otros microorganismos. Su formación depende de las condiciones de crecimiento, la composición del medio y el estado metabólico de la célula, y aparecen al final de la fase de crecimiento. Son los de mayor interés biotecnológico, como los antibióticos.', src=SRE, ojo=OJE)
add('open', CLO, 'Diferenciá screening primario de screening secundario.',
    'Primario: métodos muy selectivos, simples y baratos, rápidos, sensibles y precisos, efectivos para un amplio espectro de compuestos o microorganismos y aptos para evaluar un gran número de muestras. Permiten identificar y aislar solo lo de interés dentro de una población. '
    'Secundario: selecciona el microorganismo de real interés para el proceso, con identificación, requerimientos nutricionales, patogenicidad, cultivo líquido y caracterización del compuesto.', src=SRE, ojo=OJE)
mc(CLO, 'El vector de clonado se utiliza para:', ['Amplificar el ADN de interés', 'Expresar el gen de interés', 'Obtener información del promotor', 'Todas son correctas'], 0,
    'Expresar el gen corresponde a los vectores de expresión, y estudiar promotores y secuencias regulatorias, a los vectores especiales.', src=SRE, ojo=OJE)
add('open', MIC, 'Mencioná al menos cuatro métodos para cuantificar el crecimiento microbiano.',
    'Directos: recuento directo al microscopio, cámara de conteo, peso seco de células, turbidimetría, siembra en placa por extensión y vaciado en placa. '
    'Indirectos: consumo de nutrientes, formación de productos, viscosidad del cultivo, volumen celular y calor liberado durante el cultivo.', src=SRE, ojo=OJE)
ms(MIC, '¿Cuáles son ventajas de usar microorganismos como unidades productoras?', ['Relación área/volumen favorable', 'Diversidad metabólica',
    'Amplias condiciones de crecimiento y distintos tipos de ambientes', 'Facilidad de manipulación genética', 'Habilidad de producir enantiómeros específicos'], [0, 1, 2, 3, 4],
    'Todas.', 'La producción de enantiómeros es decisiva: sintetizar L-aminoácidos por vía química es carísimo e incierto, y solo las enzimas, que están en las células, generan la conformación tridimensional biológicamente activa. La diversidad metabólica es tal que prácticamente no hay compuesto orgánico que alguna bacteria no degrade, salvo el plástico.', src=SRE, ojo=OJE)
add('open', EXP, 'Enumerá las acciones necesarias para expresar una proteína en un sistema heterólogo, partiendo de un fragmento de ADN ya aislado y multiplicado en un vector de clonación.',
    'Clonado direccionado con dos enzimas de restricción que cortan el vector de expresión y el inserto de modo que el gen quede orientado correctamente. Ligación del inserto con el vector, con ADN ligasa. '
    'Transformación: se hace competente a la bacteria, por ejemplo por electroporación, para introducir el vector. Selección: se siembra en un medio con ampicilina, de modo que solo crecen las bacterias que incorporaron el vector, que lleva el gen de resistencia. Screening: se detectan las que además tienen el inserto, por α-complementación. '
    'Y finalmente scale up, purificación y análisis funcional.', src=SRE, ojo=OJE)
add('open', EXP, 'Compará los sistemas de expresión (E. coli, levaduras, células de insecto y de mamífero) en velocidad de crecimiento, costo, nivel de expresión y modificaciones postraduccionales.',
    'E. coli: se divide cada 30 minutos, costo bajo, nivel de expresión alto, sin modificaciones postraduccionales. '
    'Levaduras: 90 minutos, costo bajo, expresión media, con glicosilación distinta de la humana. '
    'Células de insecto: 18 a 24 horas, costo alto, expresión media, glicosilación distinta de la humana. '
    'Células de mamífero: 24 horas, costo alto, expresión baja, pero con las modificaciones postraduccionales correctas. '
    'El compromiso es claro: cuanto más fiel la modificación postraduccional, más lento y caro el sistema y menor el rendimiento.', src=SRE, ojo=OJE)
add('open', EXP, '¿Qué es una proteína de fusión y qué ventajas tiene?',
    'Es el producto de fusionar, en el mismo marco de lectura, la región que codifica una etiqueta o «tag» con la que codifica la proteína de interés. Al transcribirse y traducirse se obtiene una sola proteína que lleva ambas partes. '
    'Ventajas: facilita la purificación, protege de la proteólisis a la proteína de interés, mejora su solubilidad y la estabiliza.', src=SRE, ojo=OJE)
add('open', MIC, 'Describí las cuatro fases de la curva de crecimiento de un cultivo bacteriano en batch.',
    'Fase lag o de latencia: período de adaptación antes de empezar a crecer. Su duración depende del inóculo (estado fisiológico, fase de crecimiento, tamaño y tipo de microorganismo) y del medio en que se inocula. Se puede acortar usando más inóculo. '
    'Fase exponencial o logarítmica: consecuencia directa de la fisión binaria. La velocidad específica de crecimiento µ varía de un organismo a otro y depende de las condiciones ambientales. Es donde se producen los metabolitos primarios. '
    'Fase estacionaria: el crecimiento neto es cero pero la célula sigue metabólicamente activa. Se produce la esporulación y la biosíntesis de metabolitos secundarios, y la lisis de algunas células libera nutrientes para las vecinas. Cambia la composición macromolecular de la célula. '
    'Fase de muerte: el número de microorganismos viables disminuye; quistes y esporas se mantienen mucho más tiempo.', src=SRE, ojo=OJE)
add('open', BIOR, '¿Qué es un cultivo continuo y qué es un quimiostato? ¿Qué pasa en los extremos de la tasa de dilución?',
    'El cultivo continuo es un sistema abierto, de volumen constante, al que se agrega medio continuamente y del cual se elimina el exceso. Al alcanzar el equilibrio, el número de células y la concentración de nutrientes permanecen constantes: es el estado estacionario, con las células creciendo exponencialmente. '
    'El quimiostato permite controlar a la vez la densidad de población y la velocidad de crecimiento ajustando la tasa de dilución y la concentración del nutriente. En un margen amplio de diluciones la densidad del cultivo es similar mientras el tiempo de generación varía mucho, que es lo que lo hace tan útil. '
    'En los extremos se rompe el equilibrio. A tasas de dilución muy altas, el cultivo se «lava», porque la velocidad de crecimiento es menor que la de dilución: es la dilución crítica. A diluciones muy bajas, si el nutriente limitante es la fuente de energía, esta solo alcanza para el mantenimiento celular (potencial de membrana, transporte de solutos, recambio de proteínas) y no queda para crecer.', src=SRE, ojo=OJE)
add('open', CEL, '¿Por qué son indispensables las modificaciones postraduccionales de una proteína?',
    'Le dan actividad biológica y estabilidad, y condicionan su distribución y su tasa de degradación. '
    'Ejemplos: la glicosilación de los anticuerpos es esencial para la citotoxicidad mediada por el receptor Fc; la eritropoyetina solo es activa en su forma glicosilada. En cambio, el activador del plasminógeno no cambia su actividad biológica al perder los azúcares, aunque la glicosilación le prolonga la vida media en sangre y así aumenta su eficacia.', src=SRE, ojo=OJE)
add('open', CEL, 'Enumerá cuatro desventajas y cuatro ventajas del cultivo de células animales.',
    'Desventajas: rendimiento bajo (picogramos por célula y día), proceso altamente ineficiente; fermentadores costosos y complicados; fragilidad de las células; control de procesamiento difícil; y no todos los tipos celulares son aceptados por las autoridades regulatorias. '
    'Ventajas: un solo tipo celular bien definido en cada cultivo; líneas celulares internacionales de fácil acceso; se pueden mantener congeladas mucho tiempo con mínima pérdida de viabilidad; permiten trabajar en pequeña, mediana y gran escala; y hacen las modificaciones postraduccionales que las bacterias no hacen.', src=SRE, ojo=OJE)
ms(CEL, 'Mencioná modificaciones postraduccionales.', ['Glicosilación', 'γ-carboxilación del ácido glutámico', 'Amidación', 'Fosforilación', 'Procesos proteolíticos'], [0, 1, 2, 3, 4],
   'Todas.', '', src=SRE, ojo=OJE)
add('open', CEL, 'Diferenciá cultivo primario, cultivo de células, línea celular y cultivo continuo.',
    'Cultivo primario: células, tejidos u órganos tomados directamente de un animal. '
    'Cultivo de células: el mantenimiento de células dispersas. '
    'Línea celular: células mantenidas por subcultivos sucesivos a partir de un cultivo primario. '
    'Cultivo continuo: células que sobrevivieron a muchos subcultivos y tienen expectativa de vida «infinita».', src=SRE, ojo=OJE)
mc(VEG, 'Los dos sistemas de transformación genética en plantas por excelencia son:', ['Agrobacterium tumefaciens y biobalística', 'Electroporación y biobalística',
    'Agrobacterium tumefaciens y transformación por cloruro de calcio', 'Agrobacterium rhizogenes y electroporación'], 0, '', src=SRE, ojo=OJE)
add('open', VEG, 'Describí el sistema de transformación de plantas basado en Agrobacterium tumefaciens.',
    'Agrobacterium tumefaciens causa en plantas dicotiledóneas tumores en forma de agallas, en el cuello, formados por conglomerados de células indiferenciadas. '
    'El responsable es el plásmido Ti (tumor-inducing): durante la infección se transfiere una porción definida, el T-DNA, que se integra al genoma vegetal. La expresión de sus oncogenes hace que las células se dividan sin control, porque codifican la síntesis de fitohormonas (auxinas y citoquininas) y de opinas, que son fuente de carbono y nitrógeno para la bacteria. '
    'Etapas: reconocimiento y unión a receptores de la célula vegetal (genes chv); expresión de VirA; activación de los demás genes vir por VirG; VirD1 y VirD2, que son endonucleasas, liberan la cadena simple y forman el complejo T; el complejo pasa por el canal de VirB; entra al núcleo; y el T-DNA se integra al genoma vegetal.', src=SRE, ojo=OJE)
add('open', VEG, '¿Qué ventajas y desventajas tiene la biobalística frente a los vectores biológicos?',
    'Ventajas: es un sistema universal, porque al no depender de un organismo vector se aplica a cualquier especie vegetal; no hay que eliminar después las células del vector de los tejidos transgénicos; requiere construcciones más simples y pequeñas; y es apropiada para estudios de expresión transitoria. '
    'Desventajas: puede dar un número alto de copias, o copias truncas del transgén y del vector, en varios sitios del genoma, y tiene alta frecuencia de reordenamientos en los transgenes. '
    'Las otras vías de transferencia directa son la mediada por cationes divalentes o electroporación, los whiskers de carburo de silicio y la microinyección.', src=SRE, ojo=OJE)
add('open', INM, 'Enumerá los métodos de inmovilización de células y enzimas.',
    'Por retención física, mediante atrapamiento: en matrices (geles o polímeros, micelas reversas) o en membranas (láminas, fibras cóncavas o huecas), encapsulación y reactores de membrana. '
    'Por adhesión: unión covalente, sobre un soporte o por reticulación de proteínas sin soporte; y adsorción o adhesión no covalente, que puede ser inespecífica, por intercambio iónico, hidrofóbica, por pseudoafinidad o por afinidad.', src=SRE, ojo=OJE)
add('open', INM, '¿Qué ventajas y desventajas tiene la inmovilización de biocatalizadores?',
    'Ventajas: gran aumento de la estabilidad de la enzima o célula; mucha mayor productividad por la posibilidad de reutilización; mayor facilidad de recuperación y purificación de los productos; gran variedad de diseños de ingeniería posibles; y mayor facilidad de operación y control, al trabajar en condiciones más suaves. '
    'Desventajas: en general disminuye la actividad enzimática; aumentan los problemas difusionales; aumenta el costo del proceso; y el intervalo de pH de trabajo puede diferir del del biocatalizador nativo.', src=SRE, ojo=OJE)
ms(ANI, 'Mencioná aplicaciones de la biotecnología animal.', ['Expresión de biomoléculas de interés terapéutico', 'Clonación', 'Animales transgénicos',
    'Salud animal y reproducción', 'Investigación básica'], [0, 1, 2, 3, 4], 'Todas.', '', src=SRE, ojo=OJE)
mc(ANI, '¿Cuál de estos pasos es incorrecto en una paraclonación?', ['Los ovocitos en metafase II son enucleados con una micropipeta que retira por succión el núcleo y el corpúsculo polar',
    'Las células donantes del núcleo se introducen entre la zona pelúcida y la membrana plasmática del ovocito',
    'El citoplasto y la célula donante se fusionan mediante transfección',
    'Se mantiene el cultivo in vitro 6 o 7 días hasta el estadio de blastocisto',
    'Los blastocistos viables se transfieren al útero de una hembra sincronizada'], 2,
    'La fusión se hace con pequeñas descargas eléctricas (electrofusión), no por transfección.', src=SRE, ojo=OJE)
add('open', BIOR2, 'Enumerá y explicá los tipos de biorremediación.',
    'Degradación enzimática: enzimas hidrolíticas producidas a escala industrial que hidrolizan polímeros complejos, para después terminar de degradarlos con microorganismos. Las lipasas eliminan depósitos de grasa en las paredes de las tuberías; proteasas y amilasas degradan proteínas y almidón; las peroxidasas eliminan compuestos tóxicos como fenoles y aminas aromáticas. '
    'Biorremediación con microorganismos: se usan directamente en el foco de contaminación, autóctonos o de otros ecosistemas. Hay bacterias capaces de degradar petróleo y derivados. Los metales pesados no son biodegradables, pero algunas bacterias los acumulan, lo que permite aislarlos y eliminarlos más fácilmente. '
    'Fitorremediación: uso de plantas para limpiar ambientes contaminados, todavía en desarrollo. Algunas especies absorben, acumulan y toleran altas concentraciones de metales pesados y de compuestos orgánicos y radiactivos.', src=SRE, ojo=OJE)
add('open', INT, 'Indicá si corresponde a biotecnología tradicional o moderna: (a) una vaca que produce más leche por cruzamiento; (b) yogur por fermentación; (c) pan con levaduras; (d) cerveza; (e) proteínas que no generan rechazo en un paciente; (f) pruebas comparativas de ADN; (g) recuperación de suelos con metales pesados; (h) terapia génica.',
    'Tradicional: (a), (b), (c) y (d). Moderna: (e), (f), (g) y (h). '
    'La línea divisoria es la manipulación directa del material genético. La tradicional nació con la agricultura y la ganadería, y mejora por selección artificial, es decir eligiendo individuos modificados por meiosis o mutación: es lenta y depende del azar. La moderna arranca con el descubrimiento de la doble hélice y permite modificar el genoma a voluntad, sin esperar ciclos de cruzamiento. '
    'Un caso que confunde: la producción de plásticos a partir de bacterias se clasifica como tradicional, porque es un bioproceso con el metabolismo natural del microorganismo.', src=SRE, ojo=OJE)
# ---- De las clases ----
add('open', VEC, '¿Qué es un vector, qué tres elementos comunes tiene y cómo se clasifican?',
    'Es una molécula de ADN que se usa para transferir material genético foráneo, que por sí mismo no puede autorreplicarse en el huésped. '
    'Elementos comunes: el ORI u origen de replicación; el sitio de clonado múltiple, un segmento corto con más de 20 sitios únicos de corte para enzimas de restricción; y los marcadores de selección, que dan una ventaja selectiva (resistencia a antibióticos o a compuestos tóxicos) y permiten quedarse con las células que recibieron el vector. '
    'Por su uso: de clonado, de expresión y especiales, para estudiar promotores y secuencias regulatorias. Por su origen: plásmidos, fagos, cósmidos y cromosomas artificiales.')
add('open', VEC, 'Describí los fagos y los cósmidos como vectores.',
    'Los fagos derivan del bacteriófago λ y son moléculas lineales de ADN. Se inserta el gen en un fragmento del ADN del fago, reemplazando una región no esencial, y por un sistema de empaquetamiento in vitro se forma el virión con el ADN recombinante. Sus extremos, los sitios cos, se aparean entre sí: dentro de la bacteria el ADN se circulariza y la ligasa sella la unión. En el ensamblado participan las enzimas Nu1 y A, que reconocen los sitios cos y dirigen cada molécula a una cabeza vacía del virión. '
    'Los cósmidos son moléculas de ADN circular extracromosómico que combinan características de los fagos, los sitios cos, y de los plásmidos.')
add('open', CLO, 'Describí el esquema de clonado y para qué sirve.',
    'Se parte del ADN de interés y de un vector de clonado. Ambos se cortan con enzimas de restricción, que generan extremos cohesivos, y se ligan con ADN ligasa en un tubo. Después se transforma un sistema procariota, se seleccionan las bacterias que recibieron el vector y se hace un screening para detectar las que además llevan el inserto. '
    'El objetivo es tener el ADN de interés en gran cantidad, porque la bacteria se multiplica, y en copia fiel, porque el sistema procariota reproduce la secuencia exacta. Es decir, un sistema para preservar la información y poder manipularla después: el paso siguiente es pasarla a un vector de expresión.')
add('open', MIC, '¿Qué es un nutriente limitante y qué describe la ecuación de Monod?',
    'Un nutriente limitante es el que está en una concentración que limita el crecimiento; si además es la principal fuente de carbono y energía se lo llama sustrato limitante. '
    'En 1942 Monod propuso la relación que describe su efecto sobre la velocidad específica de crecimiento: µ = µm·S/(Ks + S), donde µm es la velocidad máxima, S la concentración del sustrato limitante y Ks la constante de saturación. '
    'Ks mide la afinidad por el nutriente: si la concentración de sustrato cae por debajo de Ks, la velocidad de crecimiento disminuye marcadamente. Cuando eso ocurre, algunos microorganismos empiezan a producir metabolitos secundarios.')
add('prob', MIC, 'En la fase exponencial, la biomasa crece según Xt = X0·e^(µ·t). Mostrá cómo se linealiza esa ecuación y qué representa la pendiente.',
    'Tomando logaritmo natural a ambos lados: ln Xt = ln X0 + µ·t. Graficando ln Xt en función del tiempo se obtiene una recta de ordenada al origen ln X0 y pendiente µ, la velocidad específica de crecimiento. '
    'Es la forma habitual de obtener µ a partir de datos experimentales: en vez de ajustar una exponencial, se grafica el logaritmo de la biomasa contra el tiempo y se toma la pendiente del tramo recto, que es justamente la fase exponencial.',
    pi='Aplicá logaritmo natural a los dos miembros.',
    s=[{'t': 'Ecuación de partida', 'c': 'Xt = X0·e^(µ·t)', 'r': 'Crecimiento exponencial'},
       {'t': 'Logaritmo', 'c': 'ln Xt = ln X0 + µ·t', 'r': 'Ecuación de una recta'},
       {'t': 'Interpretación', 'e': 'Comparando con y = b + m·x, con y = ln Xt y x = t.', 'r': 'La pendiente es µ'}])
add('open', BIOR, 'Diferenciá los tres sistemas de cultivo: batch, batch alimentado y continuo.',
    'Se deducen del balance de materia según los caudales de entrada y salida. '
    'Batch o por carga: los dos caudales son nulos, el volumen es constante. Se llena el biorreactor con medio fresco, se inocula y se deja en condiciones óptimas; al agotarse el sustrato limitante termina el cultivo, se retira el contenido, se limpia y se esteriliza para empezar otro ciclo. Su duración es limitada y depende de las condiciones iniciales. '
    'Batch alimentado: solo hay caudal de entrada, así que el volumen varía con el tiempo. También tiene duración limitada. '
    'Continuo: hay entrada y salida, el volumen es constante y el sistema alcanza un estado estacionario, con las células creciendo exponencialmente de forma indefinida.')
add('open', CEL, '¿Qué dos orígenes tienen las células animales en cultivo y en qué se diferencian?',
    'Las derivadas de tejido epitelial, conectivo, muscular o nervioso tienen morfología de huso o poligonal, crecen adheridas a una superficie, es decir con dependencia de anclaje, y forman una monocapa. Como provienen de órganos de tamaño finito, conservan la inhibición por contacto: al tocarse, detienen la multiplicación. '
    'Las derivadas del sistema hematopoyético, la médula ósea o el tejido linfoide tienen morfología esférica y son independientes del anclaje, porque en el organismo circulan por la sangre: en cultivo crecen en suspensión.')
add('open', INM, '¿Qué es un biocatalizador inmovilizado y por qué permite una operación continua?',
    'Son enzimas, células enteras u orgánulos celulares, o combinaciones, en un estado que permite su reutilización. La inmovilización transforma enzimas y células en catalizadores heterogéneos: el biocatalizador queda confinado a una región unido a un soporte, por ejemplo un gel, y por ahí se hace pasar la solución del sustrato, que sale como producto libre de catalizador. '
    'Esa heterogeneidad es lo que permite trabajar en forma continua, hasta dos meses, con una productividad mucho mayor que la de la enzima en suspensión en un biorreactor y con menor costo por automatización.')
add('open', INM, '¿Qué tres segmentos componen los productos biofarmacéuticos?',
    'Proteínas recombinantes, con los anticuerpos monoclonales como segmento más importante y en crecimiento. '
    'Inmunoterápicos: inmunomoduladores y vacunas, donde hoy los adyuvantes son verdaderas formas farmacéuticas. '
    'Terapia celular y terapia génica: manejo de células para regenerar tejidos dañados o inserción de genes en enfermedades de base genética. Dentro de la terapia celular entra el uso de células como productoras, por ejemplo islotes pancreáticos para obtener insulina, y las células madre de la medicina regenerativa. '
    'Un punto que remarca el apunte: la dificultad de muchas proteínas recombinantes no es solo producirlas sino formularlas, porque nunca se obtiene únicamente la estructura nativa, y hay que identificar y cuantificar las otras estructuras y saber cuál tiene relevancia clínica, por inmunogenicidad o por pérdida de potencia.')
T = [
 {'t': INT, 'tit': 'De la biotecnología tradicional a la moderna', 'p': [
   'Biotecnología es cualquier técnica que utilice organismos, o partes de organismos, para obtener o modificar productos, mejorar plantas o animales o desarrollar microorganismos para usos específicos. Su base conceptual es que el ADN de un organismo puede ser leído por otro completamente distinto y producir proteínas equivalentes.',
   'La tradicional nació con la agricultura y la ganadería: mejora de plantas y animales por selección artificial, eligiendo individuos modificados por meiosis o mutación. Es lenta, depende del azar y requiere cruzamientos sucesivos. Entran acá la fermentación alcohólica y láctica, el pan, la cerveza, el yogur y los bioprocesos clásicos.',
   'La moderna arranca con el descubrimiento de la doble hélice y de la ADN polimerasa, que permitió entender la replicación, y con la capacidad de manipular el ADN. El punto de inflexión es que ya no hace falta la selección artificial: se puede modificar el genoma a voluntad, de forma dirigida y mucho más rápida.',
   'El otro gran acelerador fue la secuenciación. El Proyecto Genoma Humano empezó a fines de los 80 por el cromosoma 21, el autosoma más pequeño; el primer borrador salió en 2000 y la versión definitiva alrededor de 2002-2003, unos 25 años en total. Hoy secuenciar un genoma lleva de dos semanas a un mes.']},
 {'t': VEC, 'tit': 'Plásmidos, fagos, cósmidos y enzimas de restricción', 'p': [
   'Un vector es una molécula de ADN que transfiere material genético foráneo que por sí solo no puede autorreplicarse en el huésped. Todos comparten tres elementos: ORI u origen de replicación, sitio de clonado múltiple y marcadores de selección.',
   'El sitio de clonado múltiple es un segmento corto con más de 20 sitios únicos de corte para enzimas de restricción. Los marcadores de selección son secuencias que dan una ventaja selectiva, típicamente resistencia a antibióticos como ampicilina o tetraciclina, y permiten quedarse con las células que recibieron el vector.',
   'Plásmido: molécula de ADN circular de doble cadena, extracromosómica, de 1,6 a 200 kb, que se replica de forma autónoma dentro de una bacteria. Codifica resistencia a antibióticos y metales pesados, degradación de compuestos orgánicos (Pseudomonas), producción de toxinas (enterotoxinas de E. coli), bacteriocinas, inducción de tumores en plantas, sistemas de restricción-modificación y producción de antibióticos.',
   'Grupos de compatibilidad: conjunto de plásmidos que pueden coexistir en la misma bacteria. Los incompatibles comparten elementos esenciales para su mantenimiento, el ORI o el sistema de segregación, y no pueden convivir.',
   'Fagos: derivados del bacteriófago λ, lineales. Se reemplaza una región no esencial por el gen de interés y se empaqueta in vitro. Los sitios cos de sus extremos permiten que el ADN se circularice dentro de la bacteria.',
   'Cósmidos: ADN circular extracromosómico que combina los sitios cos de los fagos con las características de los plásmidos. También existen los cromosomas artificiales.',
   'Las enzimas de restricción son endonucleasas que reconocen secuencias palindrómicas, como EcoRI o PstI. Cortan el gen y el vector generando extremos cohesivos o pegajosos, y la ADN ligasa une los extremos para obtener la molécula de ADN recombinante.']},
 {'t': CLO, 'tit': 'Esquema de clonado, α-complementación y screening', 'p': [
   'Clonado molecular es aislar una secuencia de interés, insertarla en un vector y obtener múltiples copias en un organismo. El esquema: cortar el ADN y el vector con enzimas de restricción, ligarlos, transformar un sistema procariota, seleccionar las bacterias que recibieron el vector y hacer screening de las que además tienen el inserto.',
   'El objetivo es doble: cantidad, porque la bacteria se multiplica, y fidelidad, porque el sistema procariota reproduce la secuencia exacta. Es el paso previo a cualquier manipulación posterior, en particular el pasaje a un vector de expresión.',
   'La selección se hace con el marcador del vector: sembrando en un medio con ampicilina, solo crecen las bacterias que lo incorporaron. Pero eso no distingue las que tienen el inserto de las que recibieron el vector vacío: para eso está el screening.',
   'α-complementación: la β-galactosidasa del gen lacZ tiene dos dominios unidos por enlace peptídico. Separados, se reasocian dentro de la célula sin enlace peptídico y recuperan la actividad. Como el fragmento α es corto, su secuencia se pone en el vector como marcador y la β queda en la bacteria. Vector vacío: los dos fragmentos se complementan, hidrolizan el X-gal y la colonia es azul. Vector con inserto: la secuencia α queda interrumpida, no hay complementación y la colonia es blanca.',
   'La alternativa es la PCR en colonia, verificando en cada colonia la presencia del inserto. La α-complementación es la más usada porque da la respuesta como una característica fenotípica directamente visible.',
   'Screening primario: métodos muy selectivos, simples, baratos, rápidos, sensibles y precisos, aplicables a muchas muestras. Screening secundario: selección del microorganismo de real interés, con identificación, requerimientos nutricionales y patogenicidad.']},
 {'t': EXP, 'tit': 'Sistemas heterólogos, proteínas de fusión y modificaciones postraduccionales', 'p': [
   'Expresar una proteína en un sistema heterólogo es hacer que un organismo produzca una proteína que no es suya. El camino: clonado direccionado con dos enzimas de restricción para orientar bien el gen, ligación, transformación de la bacteria hecha competente por electroporación, selección con antibiótico, screening, scale up, purificación y análisis funcional.',
   'La elección del sistema es un compromiso. E. coli se divide cada 30 minutos, es barata y expresa mucho, pero no hace modificaciones postraduccionales. Las levaduras tardan 90 minutos, son baratas, expresan a nivel medio y glicosilan de forma distinta a la humana. Las células de insecto tardan de 18 a 24 horas, son caras y también glicosilan distinto. Las de mamífero tardan 24 horas, son caras y expresan poco, pero hacen las modificaciones correctas.',
   'Las modificaciones postraduccionales dan actividad biológica y estabilidad, y condicionan la distribución y la degradación. La glicosilación de los anticuerpos es esencial para la citotoxicidad vía receptor Fc y la eritropoyetina solo es activa glicosilada. El activador del plasminógeno conserva su actividad sin azúcares, pero la glicosilación le prolonga la vida media. Otras: γ-carboxilación del glutámico, amidación, fosforilación y procesos proteolíticos.',
   'Proteína de fusión: se fusiona en el mismo marco de lectura una etiqueta («tag») con la proteína de interés. Favorece la purificación, protege de la proteólisis, mejora la solubilidad y estabiliza la proteína.']},
 {'t': MIC, 'tit': 'Microbiología industrial, crecimiento y metabolitos', 'p': [
   'La microbiología industrial cultiva microorganismos a gran escala para obtener productos comerciales, intermediarios de rutas metabólicas o productos finales. Fue de las primeras aplicaciones de la biotecnología, con aplicaciones en la industria alimenticia, farmacéutica, textil, del papel y de detergentes.',
   'Ventajas de los microorganismos como unidades productoras: facilidad de manipulación genética; capacidad de sintetizar enantiómeros específicos, decisiva porque solo las enzimas producen L-aminoácidos de forma viable; tecnologías limpias; relación área/volumen favorable, que da absorción rápida de nutrientes y alta velocidad metabólica; diversidad metabólica, al punto de que prácticamente no hay compuesto orgánico que no sea degradable por alguna bacteria, salvo el plástico; y adaptabilidad a amplias condiciones de crecimiento.',
   'Curva de crecimiento en batch: fase lag o de adaptación, cuya duración depende del inóculo y del medio y que se acorta aumentando el inóculo; fase exponencial, donde la velocidad específica µ es constante y se producen los metabolitos primarios; fase estacionaria, con crecimiento neto cero pero metabólicamente activa, donde ocurren la esporulación y la síntesis de metabolitos secundarios; y fase de muerte.',
   'En la fase exponencial, Xt = X0·e^(µ·t). Linealizando: ln Xt = ln X0 + µ·t, una recta cuya pendiente es µ.',
   'Ecuación de Monod (1942): µ = µm·S/(Ks + S). Ks es la constante de saturación y mide la afinidad por el nutriente: si S cae por debajo de Ks, la velocidad de crecimiento disminuye marcadamente.',
   'Metabolitos primarios: estructuras sencillas de vías esenciales, casi idénticas en todos los organismos y baratas de producir; la biomasa misma es un metabolito primario. Secundarios: no esenciales para el crecimiento, de función dudosa para la célula pero de gran utilidad biotecnológica, como los antibióticos.',
   'Cuantificación del crecimiento. Métodos directos: recuento al microscopio, cámara de conteo, peso seco, turbidimetría, siembra en placa. Indirectos: consumo de nutrientes, formación de productos, viscosidad, volumen celular y calor liberado.']},
 {'t': CEL, 'tit': 'Cultivo de células animales', 'p': [
   'Un cultivo celular permite que un tipo celular prolifere en condiciones controladas, in vitro, manteniendo sus características fisiológicas, bioquímicas y genéticas. En células eucariotas importa además la homeostasis del organismo del que provienen.',
   'Dos orígenes. De tejido epitelial, conectivo, muscular o nervioso: morfología de huso o poligonal, dependencia de anclaje, crecen en monocapa y conservan la inhibición por contacto. Del sistema hematopoyético, médula ósea o tejido linfoide: morfología esférica, independientes del anclaje, crecen en suspensión.',
   'Características: tienen núcleo, retículo endoplasmático y aparato de Golgi, responsables de las modificaciones postraduccionales, sobre todo la glicosilación; carecen de pared celular, lo que las vuelve frágiles; y son más grandes que levaduras y bacterias, de 10 a 20 µm.',
   'Tipos de cultivo: primario (células, tejidos u órganos tomados directamente del animal), cultivo de células (mantenimiento de células dispersas), línea celular (subcultivos sucesivos a partir de un primario) y cultivo continuo (células que sobrevivieron a muchos subcultivos, con expectativa de vida «infinita»).',
   'Ventajas: un solo tipo celular bien definido, líneas internacionales de fácil acceso, conservación por congelación con mínima pérdida de viabilidad, trabajo en cualquier escala y modificaciones postraduccionales correctas. Desventajas: rendimiento bajo, fermentadores costosos y complicados, fragilidad celular, control difícil, y no todos los tipos celulares son aceptados por las autoridades regulatorias.',
   'Aplicaciones: investigación (fisiología celular, toxicología, virología), ingeniería de tejidos (piel, hígado, hueso y cartílago) y producción de moléculas de interés o diagnóstico (hormonas como la FSH, enzimas, vacunas virales como la de polio o aftosa).']},
 {'t': BIOR, 'tit': 'Sistemas de cultivo y biorreactores', 'p': [
   'Los sistemas de cultivo se deducen del balance de materia en el biorreactor según los caudales de entrada y salida.',
   'Batch o por carga: ambos caudales nulos, volumen constante. Se llena con medio fresco, se inocula y se deja en condiciones óptimas, con o sin aireación, luz o agitación. Termina cuando se agota el sustrato limitante; después se vacía, se limpia y se esteriliza para otro ciclo.',
   'Batch alimentado: solo caudal de entrada, el volumen varía con el tiempo, duración también limitada.',
   'Continuo: sistema abierto con entrada y salida, volumen constante. Alcanzado el equilibrio, el número de células y la concentración de nutrientes permanecen constantes, en estado estacionario, con crecimiento exponencial sostenido.',
   'El quimiostato controla a la vez la densidad de población y la velocidad de crecimiento, ajustando la tasa de dilución y la concentración de nutriente. Su utilidad es que en un margen amplio de diluciones la densidad celular casi no cambia mientras el tiempo de generación varía mucho.',
   'En los extremos el equilibrio se rompe. A tasas de dilución altas el cultivo se «lava», porque crece más lento de lo que se diluye: es la dilución crítica. A diluciones muy bajas, si el limitante es la fuente de energía, esta solo alcanza para el mantenimiento celular (potencial de membrana, transporte de solutos, recambio de proteínas) y no queda para crecer.']},
 {'t': INM, 'tit': 'Inmovilización de enzimas y células', 'p': [
   'Un biocatalizador inmovilizado es una enzima, célula entera u orgánulo en un estado que permite su reutilización. La inmovilización los convierte en catalizadores heterogéneos: quedan unidos a un soporte y por ahí pasa la solución de sustrato, que sale como producto libre de catalizador. Eso habilita la operación continua, hasta dos meses.',
   'Métodos por retención física: atrapamiento en matrices (geles, polímeros, micelas reversas) o en membranas (láminas, fibras huecas), encapsulación y reactores de membrana. Métodos por adhesión: unión covalente sobre un soporte o reticulación sin soporte, y adsorción no covalente (inespecífica, por intercambio iónico, hidrofóbica, por pseudoafinidad o por afinidad).',
   'Ventajas: mucha mayor estabilidad; alta productividad por reutilización; recuperación y purificación más fáciles; variedad de diseños de ingeniería; y operación y control más simples, en condiciones más suaves. Desventajas: suele disminuir la actividad enzimática, aumentan los problemas difusionales, aumenta el costo y el pH óptimo de trabajo puede cambiar respecto del biocatalizador nativo.',
   'Los productos biofarmacéuticos se agrupan en tres segmentos: proteínas recombinantes, con los anticuerpos monoclonales a la cabeza; inmunoterápicos, incluidas vacunas y adyuvantes; y terapia celular y génica. En las proteínas recombinantes la dificultad no es solo producirlas sino formularlas: nunca se obtiene solo la estructura nativa, y hay que identificar y cuantificar las demás y saber cuál tiene relevancia clínica.']},
 {'t': VEG, 'tit': 'Transformación genética en plantas', 'p': [
   'Dos grandes vías: sistemas basados en vectores biológicos y sistemas de transferencia directa.',
   'Agrobacterium tumefaciens produce en dicotiledóneas tumores en forma de agallas en el cuello, conglomerados de células indiferenciadas. El responsable es el plásmido Ti, que durante la infección transfiere el T-DNA al genoma vegetal. Sus oncogenes codifican fitohormonas (auxinas y citoquininas), que producen la división descontrolada, y opinas, fuente de carbono y nitrógeno para la bacteria.',
   'Etapas: reconocimiento y unión a receptores de la célula vegetal mediados por los genes chv; expresión de VirA; unión de VirG a los demás genes vir y su activación; VirD1 y VirD2, endonucleasas, liberan la cadena simple y forman el complejo T; el complejo pasa por el canal de VirB; entra al núcleo con reconocimiento de la señal de localización nuclear; e integración del T-DNA al genoma.',
   'Biobalística: ventajas, es universal porque no depende de un vector biológico y se aplica a cualquier especie, no hay que eliminar después las células del vector, requiere construcciones más simples y sirve para expresión transitoria. Desventajas, puede dar alto número de copias o copias truncas en varios sitios del genoma y tiene alta frecuencia de reordenamientos.',
   'Otras vías directas: cationes divalentes y electroporación, whiskers de carburo de silicio y microinyección.']},
 {'t': ANI, 'tit': 'Biotecnología animal y clonación', 'p': [
   'Aplicaciones: expresión de biomoléculas de interés terapéutico, clonación, animales transgénicos, salud y reproducción animal, e investigación básica.',
   'Paraclonación: se enuclean ovocitos en metafase II con una micropipeta, retirando por succión el núcleo y el corpúsculo polar. Las células donantes del núcleo se introducen entre la zona pelúcida y la membrana plasmática del ovocito. El citoplasto y la célula donante se fusionan con pequeñas descargas eléctricas, no por transfección. Se cultiva in vitro 6 o 7 días hasta el estadio de blastocisto, de unas 120 células, y los blastocistos viables se transfieren al útero de una hembra sincronizada.']},
 {'t': BIOR2, 'tit': 'Biorremediación', 'p': [
   'Degradación enzimática: enzimas hidrolíticas producidas a escala industrial que rompen polímeros complejos, para terminar la degradación con microorganismos. Lipasas para depósitos de grasa en tuberías; proteasas y amilasas para proteínas y almidón; peroxidasas para compuestos tóxicos como fenoles y aminas aromáticas.',
   'Biorremediación microbiana: microorganismos aplicados en el foco de contaminación, autóctonos o de otros ecosistemas. Hay bacterias que degradan petróleo y derivados. Los metales pesados no son biodegradables, pero ciertas bacterias los acumulan, lo que permite aislarlos.',
   'Fitorremediación: plantas capaces de absorber, acumular y tolerar altas concentraciones de metales pesados y de compuestos orgánicos y radiactivos. Todavía en desarrollo.']},
]
json.dump({'items': items, 'teoria': T}, open(f'site/data/{K}.json', 'w'), ensure_ascii=False)
b = json.load(open('site/bank.json'))
b['materias'] = [m for m in b['materias'] if m['key'] != K]
b['materias'].append({'key': K, 'nombre': 'Biotecnología Farmacéutica', 'corto': 'Biotecnología', 'color': '#00695c', 'n': len(items), 'nt': len(T), 'anio': 5, 'nplan': 42})
for p in b['plan']:
    if p['n'] == 42: p['key'] = K
json.dump(b, open('site/bank.json', 'w'), ensure_ascii=False)
p = json.load(open('site/pref.json')); p['bt'] = K; json.dump(p, open('site/pref.json', 'w'), ensure_ascii=False)
tt = [t['t'] for t in T]; assert all(i['t'] in tt for i in items)
for i in items:
    if i['k'] == 'mc': assert 0 <= i['c'] < len(i['o'])
    if i['k'] == 'ms': assert max(i['c']) < len(i['o'])
print(len(items), 'preguntas ·', len(T), 'temas')
