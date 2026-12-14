# -*- coding: utf-8 -*-
# Farmacognosia: primeros parciales que estaban archivados por error en «28.Inmunologia/Parciales».
import json
K = 'fgn'
d = json.load(open(f'site/data/{K}.json'))
items = d['items']; n0 = len(items)
DV, EX, CR, HE, FL, ME, FA = ('Drogas vegetales', 'Extracción y caracterización', 'Cromatografía',
    'Heterósidos: estructura, clasificación y propiedades', 'Flavonoides', 'Métodos extractivos', 'Factores que intervienen en la extracción')
SR = 'Primeros parciales de Farmacognosia (2022-2023), archivados en «28.Inmunologia/Parciales» del Drive'
OJ = 'Consigna textual de un primer parcial. El archivo trae la consigna sin clave oficial: la resolución es nuestra, cotejada con las respuestas de alumnos que había en la carpeta.'
def it(k, t, q, a, **kw):
    o = {'id': f'fg-{len(items)+1:03d}', 'm': K, 'k': k, 't': t, 'q': q, 'a': a, 'src': SR, 'ojo': OJ}
    o.update(kw); o['t0'] = t; items.append(o)
def vf(t, q, c, x):
    it('vf', t, q, ('Verdadero. ' if c else 'Falso. ') + x, c=c)

vf(HE, 'Los agliconas determinan las características de polaridad del grupo fitoquímico y su actividad farmacológica.', True,
   'La aglicona define el grupo fitoquímico y la acción farmacológica; el azúcar modula sobre todo la solubilidad y la absorción. Ojo con el matiz: la polaridad del heterósido completo la da en buena medida el azúcar, que lo hace hidrosoluble, mientras que la aglicona libre es poco polar.')
vf(ME, 'Una infusión es una preparación oficial.', True,
   'Está descrita en la Farmacopea: la droga triturada se pone en contacto con agua a ebullición, se deja reposar tapada y se filtra. Es oficinal, no un preparado casero.')
vf(FL, 'La reacción de Shinoda da positivo para casi todos los flavonoides.', False,
   'Shinoda (magnesio y HCl concentrado) da color rojo a violeta con flavonas, flavonoles, flavanonas y flavanonoles, pero es negativa o débil con chalconas, auronas, isoflavonas y catequinas. Sirve para orientar, no para descartar.')
vf(ME, 'El extractor líquido-líquido para solvente pesado contiene solvente en el balón y en el cuerpo del extractor.', True,
   'El solvente pesado se calienta en el balón, condensa, atraviesa la fase acuosa liviana que está en el cuerpo, extrae al pasar y vuelve al balón. Hay solvente en los dos lugares.')
vf(CR, 'En cromatografía ascendente, una sustancia con Rf alto tiene un k alto y debo disminuir la fuerza del solvente para mejorar la resolución.', False,
   'Rf alto significa que la sustancia está poco retenida, es decir k bajo. La conclusión práctica sí es correcta: hay que bajar la fuerza de la fase móvil para que se retenga más. El error está en asociar Rf alto con k alto.')
vf(CR, 'En cromatografía ascendente, una sustancia con Rf bajo tiene un k alto y debo disminuir la fuerza del solvente para mejorar la resolución.', False,
   'Rf bajo sí implica k alto, porque la sustancia está muy retenida por la fase estacionaria. Pero entonces hay que aumentar la fuerza de la fase móvil, para que compita por los sitios de la fase estacionaria y desplace a la sustancia.')
vf(CR, 'El criterio de pureza se hace siempre en tres sistemas cromatográficos donde varía k.', False,
   'Lo que se varía entre los tres sistemas es la selectividad, α, no k. Si en tres sistemas con distinta selectividad la muestra da una sola mancha, coincidente con el testigo, se la considera pura.')
vf(CR, 'La cromatografía preparativa sirve para determinar la cantidad de sustancia.', False,
   'Sirve para aislar o purificar sustancia en cantidad. Para cuantificar se usa la cromatografía analítica cuantitativa, con estándar y curva o patrón.')
vf(CR, 'Para variar α debo variar la fase estacionaria o la fase móvil.', True,
   'La selectividad depende de la naturaleza química de las dos fases. Se mejora cambiando un solvente de la mezcla por otro de fuerza parecida, agregando un modificador como unas gotas de amoníaco o ácido acético, o cambiando la fase estacionaria.')
vf(CR, 'Para mejorar la selectividad puedo cambiar la fase estacionaria.', True,
   'Es una de las tres formas de modificar α, junto con cambiar un solvente de la fase móvil o agregar un modificador.')
vf(EX, 'Los alcaloides son solubles en cloroformo y cambian su solubilidad con el pH por comportarse como ácidos.', False,
   'Los alcaloides se comportan como bases, por el nitrógeno. Como base libre, en medio alcalino, son solubles en cloroformo; en medio ácido forman sales, como los clorhidratos, solubles en agua. Ese comportamiento es el que se aprovecha para separarlos.')
vf(EX, 'Las grasas nunca pueden estar presentes en un extracto acuoso.', False,
   'Pueden aparecer si en la droga hay saponinas, que por ser tensioactivas emulsionan o solubilizan sustancias poco polares en el agua.')
vf(FA, 'El calor no siempre mejora una extracción.', True,
   'Aumenta la solubilidad y la difusión, pero degrada los principios activos termolábiles, volatiliza esencias y extrae más impurezas, como gomas y almidón. Por eso hay métodos en frío, como la maceración.')
vf(ME, 'Un Soxhlet permite extraer una droga vegetal hasta agotarla en alguno de sus componentes.', True,
   'Como el solvente se renueva continuamente por destilación y condensación, la droga siempre está en contacto con solvente limpio: es una extracción continua y exhaustiva. La contra es que el extracto queda caliente mucho tiempo en el balón.')
vf(CR, 'El tamaño de partícula influye sobre la eficiencia de un proceso cromatográfico.', True,
   'Partículas más chicas y uniformes dan más platos teóricos, es decir más eficiencia (N), con picos o manchas más finos, a costa de mayor resistencia al flujo.')
vf(CR, 'En la cromatografía con sílica gel el fenómeno que predomina es la partición.', False,
   'Predomina la adsorción: los grupos silanol de la superficie retienen a las sustancias por puentes de hidrógeno y fuerzas polares, y la fase móvil compite por esos sitios.')
vf(CR, 'La cantidad de sustancia sembrada influye sobre el Rf.', True,
   'Una siembra excesiva sobrecarga la fase estacionaria y da manchas con cola y Rf alterado. Por eso la cantidad sembrada es una de las condiciones que hay que estandarizar.')
vf(EX, 'Si la reacción de Bornträger indirecta sobre una muestra es positiva, siempre informa que contiene heterósidos antraquinónicos.', False,
   'La indirecta incluye una hidrólisis previa, así que detecta antraquinonas libres y también las que estaban como heterósidos. Para afirmar que hay heterósidos hay que separar primero las agliconas libres con un solvente orgánico y hacer la indirecta sobre la fase acuosa remanente, o comparar con una Bornträger directa.')
vf(FL, 'La reacción de Shinoda se usa para heterósidos.', False,
   'Shinoda es una reacción de caracterización de flavonoides, que pueden estar libres o como heterósidos. No caracteriza a los heterósidos como grupo.')
vf(ME, 'Una maceración es una extracción líquido-líquido a temperatura ambiente.', False,
   'La maceración es una extracción sólido-líquido: la droga sólida se deja en contacto con el solvente a temperatura ambiente durante horas o días, con agitación ocasional.')
vf(EX, 'Las antraquinonas se comportan como sustancias básicas y son solubles en amoníaco o hidróxido de amonio.', False,
   'Es al revés: son sustancias ácidas, por sus hidroxilos fenólicos, y por eso se disuelven en medio alcalino, formando fenolatos de color rojo. Es la base de la reacción de Bornträger.')
vf(EX, 'Para lípidos la reacción de caracterización es la de Liebermann-Burchard.', False,
   'Liebermann-Burchard caracteriza el núcleo esteroide o triterpénico: esteroles, saponinas, cardiotónicos. No es una reacción general de lípidos.')
vf(EX, 'La reacción de Bornträger indirecta siempre se hace con hidrólisis previa de la muestra.', True,
   'Eso es justamente lo que la distingue de la directa: la hidrólisis ácida, a veces con oxidante, libera y oxida las agliconas para que reaccionen.')
vf(CR, 'En la cromatografía de adsorción, k se mejora variando la fase móvil.', True,
   'La forma habitual de ajustar k es variar la fuerza de la fase móvil, cambiando la proporción de los solventes de la mezcla.')
vf(CR, 'El criterio de pureza se puede aplicar a cualquier muestra.', False,
   'Se aplica a una fracción que se presume pura, es decir que ya da una sola mancha coincidente con el testigo. A una mezcla primero hay que separarla.')
vf(ME, 'Una infusión puede contener trazas de sustancias insolubles en agua cuando la droga tiene saponinas.', True,
   'Las saponinas son tensioactivas y arrastran al agua compuestos de baja polaridad.')
vf(DV, 'Una droga vegetal, para usarse como tal, debe ser sólida, estar seca y en polvo.', False,
   'Una droga vegetal puede ser entera, fragmentada o pulverizada, y también hay drogas que no son sólidas, como resinas, látex o gomas. Lo que la define es ser la parte de la planta o el producto que contiene los principios activos.')
vf(ME, 'En la extracción sólido-líquido, las dos fases se separan por filtración.', True,
   'El marco sólido se separa del extracto líquido por filtración o expresión. En la líquido-líquido, en cambio, se separan por decantación.')
it('open', EX, 'Elementos de la extracción: definí extracto, marco, residuo y refinado.',
   'Extracto: la fase nueva que se forma y que contiene los componentes extraídos de la droga. '
   'Marco: la droga vegetal que queda después de extraída con el solvente. '
   'Residuo: el extracto seco, lo que queda al evaporar totalmente el solvente. '
   'Refinado: en la extracción líquido-líquido, la fase original remanente de la que se extrajeron los componentes.')
it('open', EX, '¿Por qué se usa metanol para obtener el extracto crudo de una droga vegetal?',
   'Porque es un solvente prácticamente universal: su molécula es anfipática, con una parte polar y otra no polar, y extrae desde heterósidos y alcaloides hasta agliconas y lípidos. Da un extracto crudo que contiene casi todos los componentes de interés y deja un marco agotado que no se reutiliza. '
   'Por eso el esquema típico arranca con metanol, a menudo en caliente, y lleva el extracto a seco a presión reducida: el metanol es miscible con casi todo e interferiría en los repartos posteriores.')
it('open', FA, 'Mencioná los factores que mejoran la extracción.',
   'Mayor superficie de contacto, es decir la droga bien triturada; temperatura más alta, siempre que los activos sean termoestables; agitación; mayor tiempo de contacto; renovación del solvente con porciones nuevas; y un solvente de polaridad adecuada al compuesto que se busca. '
   'Una superficie de contacto menor o una temperatura más baja, en cambio, la empeoran.')
it('open', ME, 'Definí infusión, digestión, maceración, decocción y Soxhlet.',
   'Infusión: se vierte agua a ebullición sobre la droga, se deja en contacto tapado un tiempo corto y se filtra; para partes blandas, como hojas y flores. '
   'Decocción: la droga se hierve con el agua durante un tiempo; para partes duras, como raíces, cortezas y semillas. '
   'Maceración: contacto prolongado de la droga con el solvente a temperatura ambiente, con agitación ocasional; para activos termolábiles. '
   'Digestión: una maceración a temperatura moderada, por encima de la ambiente pero por debajo de la ebullición. '
   'Soxhlet: extracción continua sólido-líquido en caliente en la que el solvente se destila, condensa sobre la droga, la atraviesa y vuelve al balón, renovándose en cada ciclo hasta agotar la droga.')
it('open', CR, 'Mencioná al menos tres diferencias entre una cromatografía preparativa y una analítica cuantitativa.',
   'Objetivo: la preparativa aísla sustancia para usarla; la cuantitativa mide cuánta hay. '
   'Siembra: en la preparativa se siembra todo el volumen de la muestra, en banda y en placas o columnas de mayor capacidad; en la cuantitativa se siembra un volumen exacto y conocido, junto al estándar. '
   'Destino de la mancha: en la preparativa se raspa y se eluye la sustancia para recuperarla; en la cuantitativa se mide por densitometría o por elución y lectura, contra un patrón. '
   'Exigencia: la cuantitativa requiere que el método esté validado y que la sustancia esté bien resuelta; en la preparativa alcanza con separar lo suficiente para aplicar después el criterio de pureza.')
it('open', CR, 'Nombrá tres condiciones de la fase estacionaria que hay que tener en cuenta para estandarizar el Rf en una cromatografía plana.',
   'La naturaleza y la granulometría del adsorbente (tipo de sílica, tamaño de partícula); el espesor de la capa; y su grado de activación, es decir el contenido de humedad, que depende de cómo se secó y se guardó la placa. '
   'Del sistema en general también influyen la saturación de la cuba, la temperatura, la distancia de corrida y la cantidad sembrada.')
it('open', CR, 'Definí serie eluotrópica y explicá cómo se revelan las fracciones de una columna abierta.',
   'Una serie eluotrópica ordena los solventes según su fuerza de elución para un adsorbente dado: en sílica, desde el hexano, el más débil, pasando por el benceno o el tolueno, el cloroformo y el acetato de etilo, hasta el metanol y el agua. Se usa para elegir o ajustar la fase móvil. '
   'Una columna no se revela directamente: se recogen fracciones de igual volumen en tubos numerados y se siembra cada una en una placa de TLC con el mismo sistema que la columna, junto al testigo. Las sustancias poco retenidas, de Rf alto en la placa, salen en los primeros tubos; las más retenidas, después. Las fracciones con una mancha que coincide con el testigo son las que se reúnen.')
it('open', EX, 'Una droga vegetal contiene un alcaloide, una saponina esteroide y una aglicona flavonoide. Diseñá un método para extraerlos, separarlos y caracterizarlos.',
   'Extracción: droga con metanol en caliente, que disuelve los tres; se filtra, se descarta el marco y se lleva el extracto a seco a presión reducida. '
   'Separación: el residuo se trata con HCl diluido. El alcaloide pasa a clorhidrato, soluble, y la saponina, hidrosoluble por su azúcar, también se disuelve; la aglicona flavonoide, poco polar, queda insoluble. Se filtra. '
   'El insoluble se redisuelve en un solvente orgánico y se caracteriza la aglicona flavonoide con Shinoda: rojo a violeta. '
   'La fase ácida se alcaliniza con amoníaco, con lo que el alcaloide pasa a base libre, y se extrae con cloroformo en ampolla. En la fase clorofórmica queda el alcaloide: Dragendorff da precipitado naranja y Mayer, blanco. En la fase acuosa queda la saponina: espuma persistente por agitación, y Liebermann-Burchard con color verde a azul, propio del núcleo esteroide.')
it('open', EX, 'Una droga vegetal contiene un esteroide, un heterósido cardiotónico y un heterósido antraquinónico (cascarósido). Diseñá el método de extracción, separación y caracterización.',
   'Extracción con metanol, filtración y llevar a seco a presión reducida. '
   'Separación por solubilidad diferencial, de menor a mayor polaridad. Primero con benceno: se disuelve el esteroide, que es el menos polar; se caracteriza con Liebermann-Burchard, verde a azul. '
   'Lo insoluble se trata con cloroformo: se disuelve el heterósido cardiotónico. Se caracteriza por sus tres partes: Liebermann-Burchard para el núcleo esteroide, Legal o Kedde para la lactona insaturada y Keller-Kiliani para el desoxiazúcar. '
   'Lo que queda se trata con agua: se disuelve el cascarósido, el más polar. Se caracteriza con Bornträger indirecta, después de verificar que la directa da negativa, para asegurar que no hay antraquinonas libres y que el color proviene del heterósido.')
it('open', EX, 'Una muestra da Bornträger directa e indirecta positivas. ¿Cómo determinás si contiene heterósidos antraquinónicos?',
   'La directa positiva indica que hay antraquinonas libres; la indirecta positiva solo dice que hay antraquinonas en alguna forma, así que por sí sola no prueba que haya heterósidos. '
   'Hay que eliminar primero las libres. Se toma el extracto en medio acuoso y se agota con un solvente orgánico, como benceno o cloroformo, que arrastra las agliconas libres y deja a los heterósidos, más polares, en la fase acuosa. Se repite hasta que una Bornträger directa sobre la fase acuosa dé negativa. '
   'Recién entonces se hace la Bornträger indirecta sobre esa fase acuosa: la hidrólisis libera las agliconas de los heterósidos, y si da rojo, hay heterósidos antraquinónicos.')
it('open', CR, 'En una columna de sílica eluida con benceno:acetato de etilo (7:3) se sembró un extracto clorofórmico del que se quiere aislar chamazuleno. Las fracciones 30 a 33 tienen un Rf similar al testigo, pero la 30 y la 31 muestran manchas muy cercanas. ¿Cómo procedés?',
   'Fracciones 32 y 33: dan una sola mancha coincidente con el testigo, así que se reúnen y se les aplica directamente el criterio de pureza. Se corren en tres sistemas que difieran en selectividad (α): por ejemplo sílica con benceno:acetato de etilo 7:3, con tolueno:acetato de etilo 7:3 y con benceno:acetato de etilo 7:3 más unas gotas de amoníaco. Si en los tres da una sola mancha igual al testigo, son puras: se evapora el solvente y se obtiene el chamazuleno. '
   'Fracciones 30 y 31: se reúnen, pero tienen una impureza mal resuelta. Primero se ajusta α modificando la fase móvil hasta separar bien las manchas. Después se hace una cromatografía preparativa: se siembra todo el volumen en banda, se corre, se raspa la banda que coincide con el testigo, se eluye con metanol, se centrifuga o filtra y se toma el sobrenadante. A ese sobrenadante se le aplica el criterio de pureza en tres sistemas, y si cumple se evapora para obtener el chamazuleno.')
it('open', CR, 'Tenés una droga que coincide con la descripción de Farmacopea del beleño y querés valorar su porcentaje de hiosciamina. ¿Necesitás un extracto purificado? ¿Cómo procedés?',
   'Sí: para una cromatografía cuantitativa conviene partir de un extracto purificado de alcaloides, porque la droga tiene muchos otros componentes que darían manchas interferentes. Se obtiene por el reparto ácido-base habitual: extracción en medio ácido, alcalinización con amoníaco y extracción de la base libre con cloroformo. '
   'Valoración por TLC cuantitativa: se siembran volúmenes exactos del extracto y de una solución patrón de hiosciamina, de concentración conocida, en la misma placa, con un sistema que dé buena resolución y un k adecuado, con Rf entre 0,2 y 0,8. Se revela con Dragendorff. '
   'La mancha se cuantifica por densitometría o raspándola, eluyéndola y midiendo, y se calcula la concentración contra el patrón. Con eso y la masa de droga de partida se expresa el porcentaje.')

n = len(items) - n0
json.dump(d, open(f'site/data/{K}.json', 'w'), ensure_ascii=False)
b = json.load(open('site/bank.json'))
for m in b['materias']:
    if m['key'] == K: m['n'] = len(items)
json.dump(b, open('site/bank.json', 'w'), ensure_ascii=False)
print(f'+{n} → {len(items)}')
