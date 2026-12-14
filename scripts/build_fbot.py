# Farmacobotánica (plan 7, 1.º año)
# Fuente: fichas de la cátedra de la carpeta «Farmacobotanica» del Drive:
# 1-Citología Vegetal, 2-Histología Vegetal, 3-Organografía 1, 4-Organografía 2,
# 6-Sistemática Aplicada 2 y 7-Ecofisiología Vegetal (PDF escaneados, leídos con OCR).
import json
K = 'fbot'
T = {
 'cit': 'Citología vegetal: pared celular y organelas',
 'mer': 'Tejidos meristemáticos',
 'per': 'Tejidos permanentes: protección, sostén y conducción',
 'raiz': 'Organografía: la raíz',
 'tal': 'Organografía: tallo y hoja',
 'flor': 'Flor, fruto y semilla',
 'sis': 'Sistemática aplicada: gimnospermas y angiospermas',
 'eco': 'Ecofisiología: simbiosis, líquenes y micorrizas',
 'dro': 'Droga vegetal y grupos morfológicos',
}
teoria = [
 {'t': T['cit'], 'tit': 'La pared celular y sus componentes', 'tb': [], 'p': [
  'La pared celular es una estructura rígida o semirrígida que rodea la membrana plasmática de la célula vegetal. Su espesor puede llegar a 1 µm, mientras que la membrana plasmática mide unos 10 nm, es decir cien veces menos. Está organizada en laminilla media, pared primaria y pared secundaria, atravesadas por plasmodesmos que conectan los citoplasmas de células vecinas.',
  'La celulosa es el esqueleto de la pared: un homopolisacárido lineal de glucosas unidas por enlaces β 1-4. No es un componente protoplasmático, sino el resultado de un proceso de secreción: las moléculas sintetizadas se agrupan en fibras que se depositan según una dirección determinada.',
  'La matriz que rodea a ese esqueleto tiene hemicelulosas, heteropolisacáridos de glucosa, manosa, xilosa y ácido glucurónico que se extraen con álcalis, y sustancias pécticas, ácidos poligalacturónicos parcialmente metoxilados de peso molecular cercano a 200.000 que se extraen con ácidos.',
  'En menor proporción hay proteínas, ricas en hidroxiprolina, y ligninas, polímeros de fenoles derivados del fenilpropano que forman redes tridimensionales que atrapan la celulosa: eso le da al conjunto resistencia, dureza e impermeabilidad, porque la lignina es hidrófoba. Donde se lignifica la pared secundaria también se lignifica la primaria, ya que el proceso empieza en la primaria o en la laminilla media.',
  'Los lípidos de pared vuelven a la célula impermeable al agua. Las ceras son mezclas de ácidos grasos esterificados con alcoholes de cadena larga, más ácidos grasos libres e hidrocarburos; aparecen en la capa externa de hojas, frutos y tallos herbáceos, asociadas a paredes cutinizadas o suberificadas. Las ceras vegetales más importantes son la de China, la de carnauba y la de palma, todas sólidas; la excepción es la cera de la semilla de jojoba, que es líquida y se conoce como «aceite de jojoba».',
  'La cutina es el principal integrante de la cutícula, la película externa de la epidermis, y se forma por polimerización de ácidos grasos hidroxilados. La suberina está en las células del corcho o súber de las cortezas y también forma las bandas de Caspary de la endodermis de la raíz; también es un polímero de ácidos grasos hidroxilados, pero distintos de los de la cutina.',
  'Dentro de la célula vegetal, además del citosol, hay organelas rodeadas por dos membranas (plástidos y mitocondrias), rodeadas por una membrana (vacuolas, microcuerpos como lisosomas y peroxisomas, retículo endoplásmico liso y rugoso, dictiosomas o aparato de Golgi, vesículas de transporte) y estructuras no delimitadas por membranas (ribosomas, microtúbulos, microfilamentos, filamentos intermedios). A esto se suman el núcleo y las sustancias ergásticas o inclusiones paraplasmáticas, que son los productos de reserva y de desecho del metabolismo.']},
 {'t': T['mer'], 'tit': 'Meristemas: dónde y cómo crece la planta', 'tb': [], 'p': [
  'Un tejido es un grupo de células que funcionan como una unidad, es decir que cumplen la misma función. Los tejidos vegetales se dividen en meristemáticos, de crecimiento o embrionales, donde las células se dividen activamente, y permanentes, maduros o adultos, donde ya no se dividen. Los permanentes a su vez pueden ser simples, si constan de una sola clase de células, o complejos, si constan de varias.',
  'En los primeros estadios del embrión casi todas las células se dividen. Con el desarrollo posterior las divisiones quedan restringidas a partes especiales de la planta, que conservan su carácter embrionario: esos son los meristemas. Sus células tienen pared primaria delgada y celulósica, forma más isodiamétrica que las adultas, más protoplasma, numerosas vacuolas pequeñas y núcleo grande. El proceso por el cual las células que salen del meristema se especializan anatómica y funcionalmente se llama diferenciación.',
  'Por su posición en el cuerpo de la planta, los meristemas son apicales, en los ápices de raíces y tallos, que permiten el crecimiento en longitud, y laterales, paralelos a la circunferencia del órgano, que permiten el crecimiento en grosor.',
  'Por su origen, los meristemas primarios derivan directamente del embrión y son tres, todos apicales: la protodermis, que da origen a la epidermis; el meristema fundamental, que da el parénquima y los tejidos mecánicos (colénquima y esclerénquima), es decir la corteza y la médula de raíces y tallos; y el procámbium, que da los tejidos vasculares primarios, xilema y floema primarios.',
  'Los meristemas secundarios provienen de tejidos meristemáticos primarios preexistentes e inactivos que retoman su actividad de división, o de células adultas que se desdiferencian. Son laterales y producen el crecimiento en grosor: el cámbium vascular, que origina xilema y floema secundarios, y el felógeno o cámbium suberoso, que origina el súber hacia afuera y la felodermis hacia adentro.']},
 {'t': T['per'], 'tit': 'Tejidos permanentes', 'tb': [], 'p': [
  'Los tejidos de protección son la epidermis, que recubre los órganos primarios y está cutinizada por fuera, y el peridermis o súber, que reemplaza a la epidermis en los órganos con crecimiento secundario y cuyas paredes están suberificadas. La epidermis lleva estomas, que regulan el intercambio gaseoso y la transpiración, y pelos o tricomas, que pueden ser tectores o glandulares; estos últimos son importantes en farmacobotánica porque muchos suelen secretar los aceites esenciales de la droga.',
  'El parénquima es el tejido fundamental, de células vivas con pared primaria celulósica delgada: según su función puede ser clorofiliano o asimilador, de reserva, acuífero o aerífero.',
  'Los tejidos de sostén son el colénquima, de células vivas con pared primaria engrosada de forma desigual y no lignificada, propio de órganos en crecimiento, y el esclerénquima, de células muertas con pared secundaria lignificada, que se presenta como fibras, alargadas, o como esclereidas, más o menos isodiamétricas. La proporción y la forma de las fibras y las esclereidas es uno de los criterios diagnósticos al identificar drogas pulverizadas.',
  'Los tejidos de conducción son complejos. El xilema conduce la savia bruta, agua y sales desde la raíz, y está formado por traqueidas y vasos o tráqueas, células muertas con pared lignificada, más fibras y parénquima. El floema conduce la savia elaborada y está formado por tubos cribosos con sus células acompañantes, más fibras y parénquima; a diferencia del xilema, sus elementos conductores están vivos.']},
 {'t': T['raiz'], 'tit': 'La raíz', 'tb': [], 'p': [
  'La raíz es un órgano vegetativo, generalmente hipogeo. Sus funciones son la absorción de agua y sales minerales, la fijación de la planta al suelo, la circulación de la savia bruta y elaborada y la percepción del estímulo gravitatorio a través de la caliptra. A veces actúa además como órgano de acumulación de sustancias de reserva. La raíz siempre carece de hojas y, por lo tanto, también de nudos y entrenudos: ese es el rasgo que la distingue de un tallo subterráneo o rizoma.',
  'Por su origen, las raíces son verdaderas, cuando derivan de la radícula del embrión, o adventicias, cuando nacen a partir de tallos u hojas, es decir con origen caulinar o foliar.',
  'Hay dos tipos de sistema radical. El sistema pivotante o axonomorfo tiene un eje principal mucho más desarrollado que sus ramificaciones: la raíz principal viene del desarrollo de la radícula y las ramificaciones son las raíces laterales; es el de la mayoría de gimnospermas y dicotiledóneas. El sistema fasciculado o fibroso consta de un fascículo de raíces de desarrollo similar, sin eje principal, de origen principalmente adventicio; es el de la mayoría de las monocotiledóneas.',
  'Morfológicamente, de la punta hacia arriba se distinguen la cofia, caliptra o pilorriza, un casquete de células parenquimáticas con amiloplastos que protege al meristema apical y percibe la gravedad; la zona de crecimiento o de elongación; la zona pilífera, con los pelos absorbentes, que es donde ocurre efectivamente la absorción; y la zona de ramificación, con las raíces laterales.',
  'En estructura primaria, de afuera hacia adentro hay epidermis o rizodermis con pelos absorbentes, corteza parenquimática, endodermis con las bandas de Caspary suberificadas que obligan al agua a pasar por el citoplasma, y el cilindro central con los haces de xilema y floema alternados alrededor de la médula. En estructura secundaria entra en actividad el cámbium vascular, que forma xilema y floema secundarios, y el felógeno, que reemplaza la epidermis por el peridermis.']},
 {'t': T['tal'], 'tit': 'Tallo y hoja', 'tb': [], 'p': [
  'El tallo es un órgano vegetativo generalmente epígeo, con nudos, de los que nacen las hojas, y entrenudos entre ellos. Sostiene a las hojas y flores y conduce la savia. Hay tallos subterráneos, como el rizoma, el tubérculo y el bulbo, que se distinguen de una raíz justamente porque conservan nudos, entrenudos y hojas, aunque sean escamosas.',
  'En el tallo primario de una dicotiledónea los haces vasculares se disponen en un círculo, con el xilema hacia el interior y el floema hacia el exterior, separando una corteza de una médula central. En la monocotiledónea los haces están dispersos en todo el tejido fundamental y no hay crecimiento secundario típico. En el tallo secundario de la dicotiledónea el cámbium produce anillos de xilema (leño) hacia adentro y floema hacia afuera, y el felógeno produce el súber.',
  'La hoja es un órgano vegetativo de simetría dorsiventral y crecimiento limitado, sede de la fotosíntesis y de la transpiración. Sus partes son la vaina, el pecíolo y la lámina o limbo; cuando falta el pecíolo la hoja es sésil. La nervadura puede ser paralelinervada, típica de monocotiledóneas, o reticulada, típica de dicotiledóneas.',
  'En un corte transversal de hoja se ven epidermis superior e inferior cutinizadas y con estomas, generalmente más abundantes en la inferior; el mesófilo, con parénquima en palisada hacia la cara superior y parénquima esponjoso o lagunoso hacia la inferior; y los haces vasculares de la nervadura, con xilema hacia arriba y floema hacia abajo, acompañados de tejido de sostén.']},
 {'t': T['flor'], 'tit': 'Flor, fruto y semilla', 'tb': [], 'p': [
  'La flor verdadera es el aparato de reproducción sexual de las angiospermas. Está formada por órganos sexuales femeninos, los carpelos, que constituyen el gineceo, y masculinos, los estambres, que constituyen el androceo, más órganos protectores: el cáliz, de sépalos, y la corola, de pétalos, que juntos forman el perianto.',
  'Una flor es completa si tiene los cuatro verticilos e incompleta si le falta alguno. Es hermafrodita o perfecta si tiene androceo y gineceo, y unisexual si tiene solo uno de los dos: masculina si tiene solo androceo y femenina si tiene solo gineceo. También existen flores sin perianto, llamadas aclamídeas.',
  'Cada estambre tiene filamento y antera, y en los sacos polínicos de la antera se forman los granos de polen, donde se desarrollan las gametas masculinas haploides. El grano de polen está cubierto por una doble pared: la exina, externa, y la intina, interna. La escultura de la exina es tan característica de cada especie que la observación del polen es un criterio diagnóstico en el análisis de drogas pulverizadas.',
  'El gineceo es unicarpelar o pluricarpelar y, si los carpelos están soldados, gamocarpelar. En el óvulo se diferencia el saco embrionario, donde está la gameta femenina. En las angiospermas la fecundación es doble: un núcleo espermático fecunda a la ovocélula y origina el cigoto, y el otro se une a los núcleos polares y origina el endosperma triploide. En las gimnospermas, en cambio, la fecundación es simple.',
  'Después de la fecundación, la hoja carpelar que originó el ovario se transforma en el pericarpo del fruto y el óvulo en la semilla. Cuando en el fruto participan además órganos anexos, como el receptáculo floral en la frutilla, el fruto es falso o complejo. Los frutos se clasifican en simples, carnosos o secos, agregados, cuando provienen de varios carpelos libres de una misma flor, y múltiples, cuando provienen de varias flores de una inflorescencia.',
  'La semilla consta de tegumentos o testa, embrión y tejido de reserva, que puede ser endosperma o perisperma. Algunas semillas llevan penachos de pelos que facilitan la dispersión por el viento.']},
 {'t': T['sis'], 'tit': 'Espermatófitos: gimnospermas y angiospermas', 'tb': [], 'p': [
  'Las plantas con semilla, o espermatófitos, colonizaron casi todos los ambientes. Son cormófitos, es decir que tienen raíz, tallo y hojas, y en su ciclo biológico predomina la generación esporofítica, la parte visible de la planta; la fase gametofítica está muy reducida, porque el gametofito masculino se desarrolla dentro del grano de polen y el femenino es el saco embrionario del óvulo.',
  'La división Pinophyta o gimnospermas tiene unos 66 géneros y 850 especies. Su característica principal son las semillas desnudas, no encerradas en un fruto en la madurez, insertadas directamente sobre hojas muy modificadas. Las palabras griegas de las que viene «gimnosperma» significan semillas desnudas, mientras que «angiosperma» se traduce como semillas encerradas en un vaso o vaina.',
  'En las gimnospermas la polinización es principalmente anemófila, es decir por el viento, y son frecuentes las fecundaciones múltiples, que no hay que confundir con la fecundación doble de las angiospermas: se forman varios embriones y en general solo uno se desarrolla plenamente, agotando las reservas del nucelo, mientras el tegumento se endurece y forma la testa. Su sistema vascular es muy desarrollado, con xilema secundario integrado por traqueidas, lo que les permite alcanzar grandes dimensiones y larga vida.',
  'La estructura más frecuente del cono masculino es un eje central con escamas poliníferas o microsporófilos dispuestas en espiral; en la base de cada escama hay un saco polínico donde se forman los granos de polen, cuya exina se engancha a ambos lados formando dos sacos aéreos que ayudan a la dispersión. El cono femenino tiene escamas ovulíferas o macrosporófilos y sobre ellas los óvulos, cada uno rodeado por un tegumento grueso con una abertura, la micrópila, por donde entra el tubo polínico.',
  'La división Ginkgophyta tuvo su máximo desarrollo en el Mesozoico y hoy solo se conoce una especie viviente, Ginkgo biloba: un árbol dioico de hasta 30 metros, usado como ornamental desde el siglo XVIII, de hojas con pecíolo largo y limbo generalmente bilobulado, con nervaduras ramificadas que no se anastomosan. Es notablemente resistente a enfermedades víricas, hongos, insectos, contaminación y radiaciones, tanto que fue la única especie que sobrevivió a la bomba atómica de Hiroshima y rebrotó la primavera siguiente.',
  'La droga vegetal del ginkgo son las hojas, que contienen flavonoides libres y como heterósidos, biflavonoides (flavonas dimerizadas) y lactonas policíclicas, los bilobálidos y los ginkgólidos A, B y C. El extracto tiene actividad vasorreguladora sobre arterias, venas y capilares: en arterias produce vasorrelajación, es tónico venoso, inhibe la agregación plaquetaria, aumenta la resistencia capilar y disminuye su hiperpermeabilidad y la acumulación de productos tóxicos resultantes de hipoxia y acidosis, con lo que mejora la irrigación de los tejidos y baja el riesgo de trombosis.']},
 {'t': T['eco'], 'tit': 'Simbiosis, líquenes y micorrizas', 'tb': [], 'p': [
  'La simbiosis es una característica permanente de los ciclos vitales de los seres vivos y no una interacción casual. Implica contacto físico entre los organismos asociados y un intercambio de metabolitos, unilateral o bilateral, que da la oportunidad de producir metabolitos que ninguno de los dos formaría por separado. Se define como un estado de interdependencia fisiológica equilibrada de dos o más organismos en el que no se estimulan permanentemente los mecanismos de reacción defensiva.',
  'La asociación de un alga y un hongo constituye un liquen. Las células del alga se llaman ficobionte y las hifas del hongo, micobionte. La mayoría de los micobiontes son ascomicetes, de modo que su reproducción sexual se hace por ascosporas; sin embargo, la reproducción vegetativa es un medio de dispersión mucho más eficiente que iniciar una simbiosis nueva entre una ascospora y el alga. Se cree que el espesor de la capa de ficobionte en el talo, el cuerpo del liquen, está controlado por la intensidad lumínica.',
  'Las micorrizas son asociaciones entre las hifas de distintos hongos y las raíces de plantas vasculares. En las ectomicorrizas, o micorrizas formadoras de manto, el hongo se desarrolla en la superficie de la raíz formando un manto de hifas que la cubren, y dentro de la corteza crece intercelularmente constituyendo la red de Hartig; el hongo pertenece en general a los basidiomicetes. Las forman alrededor del 3 % de las plantas superiores, en su mayoría especies de interés forestal como pino, abeto, abedul, haya, roble y eucalipto.',
  'Las micorrizas vesículo-arbusculares son el tipo más distribuido en la naturaleza: las forman alrededor del 96 % de las plantas existentes, entre ellas especies de gran interés agrícola e industrial. No forman manto externo y se desarrollan dentro de la raíz, inter e intracelularmente, dando lugar a los elementos morfológicos típicos de esa infección, los arbúsculos y las vesículas.',
  'La ventaja para la planta es que las hifas externas, por su longitud y distribución, le permiten explorar un volumen de suelo muy superior al que alcanzan sus raíces sin micorrizar, lo que aumenta su campo de absorción de fósforo. Eso tiene gran interés en la nutrición vegetal.']},
 {'t': T['dro'], 'tit': 'Qué es una droga vegetal', 'tb': [], 'p': [
  'La organografía estudia los órganos a partir de su morfología externa e interna; la morfología interna comprende la naturaleza y la disposición de los tejidos en esos órganos. Un órgano es un conjunto de tejidos relacionados entre sí que participan en una misma función, y un aparato es un conjunto de órganos que participan a su vez en una gran función.',
  'Según su función, los órganos vegetales son vegetativos, que cumplen la nutrición y son la raíz, el tallo y la hoja; reproductores, que son los estambres y los carpelos; y protectores, que son el cáliz y la corola. Los tres órganos vegetativos forman el aparato de nutrición. Solo las plantas vasculares o traqueófitas, es decir pteridófitas, gimnospermas y angiospermas, tienen raíz, tallo y hojas verdaderos.',
  'Cuando una planta se usa con fines medicinales, para una infusión o para extraer un principio activo, en general no se emplea la planta entera. La parte o las partes de la planta empleadas con fines medicinales constituyen la droga vegetal.',
  'Las drogas vegetales pueden ordenarse por familias y por componentes químicos, pero también en grupos morfológicos: cortezas, raíces, rizomas, hojas, flores, frutos y semillas. Algunas drogas se componen de más de una parte morfológica: se pueden usar las partes aéreas, floríferas o fructíferas, como en el paico, o las partes subterráneas incluyendo raíces y rizomas, como en la ipecacuana.']},
]
SR = 'Fichas de la cátedra de Farmacobotánica (Citología, Histología, Organografía 1 y 2, Sistemática Aplicada 2 y Ecofisiología Vegetal, carpeta Farmacobotanica del Drive)'
OJ = 'No salió de un parcial: es una pregunta de práctica que armó Claude con las fichas de la cátedra (en la carpeta no hay parciales ni finales con respuestas).'
items = []
def it(k, tk, q, **kw):
    x = {'id': f'fb-{len(items)+1:03d}', 'm': K, 'k': k, 't': T[tk], 'q': q, 'src': SR, 'ojo': OJ}
    x.update(kw); x['t0'] = x['t']; items.append(x)

it('mc', 'cit', '¿Qué componente constituye el esqueleto de la pared celular vegetal?',
   o=['La celulosa', 'La lignina', 'Las sustancias pécticas', 'La cutina'], c=0, a='La celulosa',
   w='Es un homopolisacárido lineal de glucosas unidas por enlaces β 1-4 y no es un componente protoplasmático: resulta de un proceso de secreción de la célula.')
it('mc', 'cit', 'Las sustancias pécticas de la pared celular se extraen con:',
   o=['Ácidos', 'Álcalis', 'Solventes orgánicos', 'Agua a 100 °C'], c=0, a='Ácidos',
   w='Las hemicelulosas, en cambio, se extraen con álcalis.')
it('mc', 'cit', '¿Qué propiedad le da la lignina a la pared celular y por qué?',
   o=['Resistencia, dureza e impermeabilidad, porque es una molécula hidrófoba que forma redes que atrapan la celulosa',
      'Elasticidad, porque es un polisacárido lineal', 'Permeabilidad selectiva, porque es anfipática',
      'Capacidad de intercambio iónico, porque está cargada'], c=0, a='Resistencia, dureza e impermeabilidad',
   w='Donde se lignifica la pared secundaria también lo hace la primaria, porque el proceso de lignificación en realidad empieza en la pared primaria o en la laminilla media.')
it('ms', 'cit', 'Sobre los lípidos de la pared celular, señalá lo correcto:',
   o=['La cutina es el principal integrante de la cutícula', 'La suberina está en el corcho y forma las bandas de Caspary',
      'Las ceras son ácidos grasos esterificados con alcoholes de cadena larga',
      'La cera de jojoba es líquida y se conoce como «aceite de jojoba»',
      'La cutina y la suberina son el mismo polímero'], c=[0, 1, 2, 3], a='Todas menos la última',
   w='Las dos son polímeros de ácidos grasos hidroxilados, pero los de la suberina son distintos de los de la cutina.')
it('mc', 'cit', '¿Cuál de estas ceras vegetales es líquida?',
   o=['La de semilla de jojoba', 'La de carnauba', 'La de China', 'La de palma'], c=0, a='La de jojoba')
it('ms', 'cit', '¿Cuáles de estas organelas de la célula vegetal están rodeadas por dos membranas?',
   o=['Plástidos', 'Mitocondrias', 'Vacuolas', 'Peroxisomas', 'Dictiosomas'], c=[0, 1], a='Plástidos y mitocondrias',
   w='Vacuolas, microcuerpos (lisosomas y peroxisomas), retículo endoplásmico, dictiosomas y vesículas de transporte están rodeados por una sola membrana.')
it('mc', 'cit', 'La pared celular puede medir unos 1 µm de espesor. ¿Cuánto mide la membrana plasmática?',
   o=['Unos 10 nm, cien veces menos', 'Lo mismo', 'Unos 100 µm', 'Unos 10 µm'], c=0, a='Unos 10 nm')
it('open', 'cit', '¿Qué son las sustancias ergásticas?',
   a='Son las inclusiones paraplasmáticas de la célula vegetal: los productos del metabolismo que se acumulan dentro de la célula, ya sea como sustancias de reserva '
     '(almidón en amiloplastos, aceites, proteínas) o como productos de desecho y secreción (cristales de oxalato de calcio, taninos, aceites esenciales, alcaloides). '
     'No forman parte del protoplasto activo. En farmacobotánica importan mucho, porque buena parte de los principios activos de una droga vegetal son justamente sustancias ergásticas, '
     'y la forma de los granos de almidón y de los cristales es un criterio diagnóstico para identificar drogas pulverizadas.')
it('mc', 'mer', '¿Qué es un meristema?',
   o=['Un tejido que conserva su carácter embrionario y cuyas células siguen dividiéndose indefinidamente',
      'Un tejido adulto especializado en la conducción', 'El tejido de reserva de la semilla',
      'La capa más externa de la corteza'], c=0, a='Un tejido de carácter embrionario, con células que se dividen',
   w='Sus células tienen pared primaria delgada y celulósica, forma isodiamétrica, más protoplasma, muchas vacuolas pequeñas y núcleo grande.')
it('mc', 'mer', 'Los meristemas apicales permiten:',
   o=['El crecimiento en longitud', 'El crecimiento en grosor', 'La cicatrización de heridas',
      'La formación de los frutos'], c=0, a='El crecimiento en longitud',
   w='Los laterales, que se sitúan paralelamente a la circunferencia del órgano, son los del crecimiento en grosor.')
it('ms', 'mer', 'Los tres meristemas primarios y lo que originan:',
   o=['Protodermis → epidermis', 'Meristema fundamental → parénquima, colénquima y esclerénquima',
      'Procámbium → xilema y floema primarios', 'Felógeno → súber'], c=[0, 1, 2], a='Los tres primeros',
   w='El felógeno o cámbium suberoso es un meristema secundario, no primario.')
it('mc', 'mer', '¿De dónde provienen los meristemas secundarios?',
   o=['De tejidos meristemáticos primarios preexistentes e inactivos que retoman su actividad, o de células adultas que se desdiferencian',
      'Directamente del embrión', 'De la caliptra', 'Del endosperma de la semilla'],
   c=0, a='De tejidos primarios inactivos que retoman la división')
it('open', 'mer', '¿Qué es la diferenciación celular en la planta?',
   a='Es el proceso de crecimiento y especialización anatómica y funcional de las células producidas en los meristemas. '
     'Los tejidos que se diferencian van perdiendo gradualmente las características embrionarias del meristema (pared delgada, forma isodiamétrica, mucho protoplasma, capacidad de dividirse) '
     'y llegan a un estado adulto o maduro: por eso los tejidos diferenciados se llaman adultos o permanentes.')
it('mc', 'per', '¿Cuál es la diferencia fundamental entre colénquima y esclerénquima?',
   o=['El colénquima tiene células vivas con pared primaria engrosada y no lignificada; el esclerénquima, células muertas con pared secundaria lignificada',
      'El colénquima está lignificado y el esclerénquima no', 'El colénquima conduce savia y el esclerénquima no',
      'Son sinónimos'], c=0, a='Colénquima: vivo y no lignificado; esclerénquima: muerto y lignificado',
   w='Por eso el colénquima es el sostén de los órganos en crecimiento, que todavía tienen que elongarse, y el esclerénquima el de los órganos ya formados.')
it('mc', 'per', '¿Qué conduce el xilema y qué el floema?',
   o=['El xilema la savia bruta y el floema la savia elaborada', 'El xilema la savia elaborada y el floema la bruta',
      'Los dos conducen savia bruta', 'El xilema conduce agua y el floema aire'],
   c=0, a='Xilema: savia bruta; floema: savia elaborada',
   w='Además los elementos conductores del xilema (traqueidas y vasos) son células muertas con pared lignificada, mientras que los tubos cribosos del floema están vivos.')
it('mc', 'per', 'Los pelos glandulares de la epidermis tienen interés farmacobotánico porque:',
   o=['Suelen secretar los aceites esenciales de la droga', 'Dan rigidez a la hoja',
      'Conducen la savia elaborada', 'Regulan la apertura de los estomas'], c=0, a='Secretan aceites esenciales')
it('ms', 'per', 'Según su función, el parénquima puede ser:',
   o=['Clorofiliano o asimilador', 'De reserva', 'Acuífero', 'Aerífero', 'Conductor'],
   c=[0, 1, 2, 3], a='Todas menos conductor',
   w='La conducción la hacen los tejidos vasculares, xilema y floema, que son tejidos complejos.')
it('mc', 'per', '¿Qué tejido reemplaza a la epidermis en los órganos con crecimiento secundario?',
   o=['El peridermis o súber, de paredes suberificadas', 'El colénquima', 'La endodermis', 'El procámbium'],
   c=0, a='El peridermis o súber')
it('mc', 'raiz', '¿Cuál es el rasgo que distingue siempre a una raíz de un tallo subterráneo?',
   o=['La raíz carece de hojas y, por lo tanto, de nudos y entrenudos', 'La raíz es siempre más gruesa',
      'La raíz no tiene xilema', 'El tallo subterráneo no tiene pelos'], c=0, a='La ausencia de nudos y entrenudos',
   w='Es exactamente la diferencia entre una raíz y un rizoma, que es un tallo subterráneo y conserva nudos, entrenudos y hojas escamosas.')
it('ms', 'raiz', '¿Cuáles son funciones de la raíz?',
   o=['Absorción de agua y sales minerales', 'Fijación de la planta al suelo',
      'Circulación de la savia bruta y elaborada', 'Percepción del estímulo gravitatorio mediante la caliptra',
      'Fotosíntesis'], c=[0, 1, 2, 3], a='Todas menos fotosíntesis',
   w='A veces la raíz también acumula sustancias de reserva, como en la zanahoria.')
it('mc', 'raiz', 'Un sistema radical fasciculado o fibroso es típico de:',
   o=['La mayoría de las monocotiledóneas', 'La mayoría de las dicotiledóneas', 'Las gimnospermas',
      'Los helechos'], c=0, a='Monocotiledóneas',
   w='Consta de un fascículo de raíces de desarrollo similar, sin eje principal, y son principalmente adventicias. El pivotante, con una raíz principal dominante, es el de gimnospermas y dicotiledóneas.')
it('mc', 'raiz', '¿Qué es la cofia o caliptra y para qué sirve?',
   o=['Un casquete de células parenquimáticas con amiloplastos que protege el meristema apical y percibe la gravedad',
      'La zona donde están los pelos absorbentes', 'El cilindro central de la raíz',
      'La capa suberificada de la endodermis'], c=0, a='El casquete protector del ápice radical')
it('mc', 'raiz', 'Las bandas de Caspary se encuentran en:',
   o=['La endodermis de la raíz', 'La epidermis de la hoja', 'El cámbium vascular', 'La caliptra'],
   c=0, a='La endodermis',
   w='Están suberificadas, así que obligan al agua y los solutos a pasar por el citoplasma de las células endodérmicas en vez de seguir por la pared: es el punto de control de lo que entra al cilindro central.')
it('open', 'raiz', 'Diferenciá raíces verdaderas de raíces adventicias.',
   a='Las verdaderas derivan de la radícula del embrión: son el eje principal de un sistema pivotante y sus ramificaciones. '
     'Las adventicias nacen a partir de tallos o de hojas, es decir que tienen origen caulinar o foliar, no embrionario. '
     'El sistema fasciculado de las monocotiledóneas está formado principalmente por raíces adventicias.')
it('mc', 'tal', 'En el tallo primario de una monocotiledónea, los haces vasculares:',
   o=['Están dispersos en todo el tejido fundamental', 'Se disponen en un círculo',
      'Están alternados alrededor de la médula', 'Faltan por completo'], c=0, a='Dispersos',
   w='En la dicotiledónea se disponen en un círculo, con el xilema hacia adentro y el floema hacia afuera, separando corteza de médula.')
it('mc', 'tal', '¿Qué tipo de parénquima está hacia la cara superior de la hoja?',
   o=['El parénquima en palisada', 'El parénquima esponjoso o lagunoso', 'El parénquima acuífero',
      'El colénquima'], c=0, a='En palisada',
   w='El esponjoso o lagunoso queda hacia la cara inferior, donde también son más abundantes los estomas.')
it('mc', 'tal', 'Una nervadura paralelinervada es característica de:',
   o=['Monocotiledóneas', 'Dicotiledóneas', 'Gimnospermas', 'Pteridófitas'], c=0, a='Monocotiledóneas')
it('vf', 'tal', 'Una hoja sin pecíolo se llama sésil.', c=True, a='Verdadero',
   w='Las partes de la hoja son vaina, pecíolo y lámina o limbo; cuando falta el pecíolo la hoja es sésil.')
it('mc', 'flor', '¿Cómo se llama una flor que tiene solo gineceo?',
   o=['Femenina', 'Masculina', 'Hermafrodita', 'Aclamídea'], c=0, a='Femenina',
   w='La que tiene solo androceo es masculina, la que tiene los dos es hermafrodita o perfecta y la que no tiene perianto es aclamídea.')
it('mc', 'flor', 'Las dos capas de la pared del grano de polen son:',
   o=['Exina e intina', 'Testa y tegumento', 'Epispermo y endospermo', 'Pericarpo y mesocarpo'],
   c=0, a='Exina (externa) e intina (interna)',
   w='La escultura de la exina es tan característica de cada especie que la observación del polen es un criterio diagnóstico en el análisis de drogas pulverizadas. En las gimnospermas la exina además forma dos sacos aéreos que facilitan la dispersión por el viento.')
it('mc', 'flor', '¿Qué significa que en las angiospermas la fecundación es doble?',
   o=['Un núcleo espermático fecunda la ovocélula y origina el cigoto, y el otro se une a los núcleos polares y origina el endosperma',
      'Que hacen falta dos granos de polen', 'Que se forman dos embriones y uno se reabsorbe',
      'Que la flor es hermafrodita'], c=0, a='Dos núcleos espermáticos con dos destinos distintos',
   w='En las gimnospermas, en cambio, la fecundación es simple, y lo que puede haber son fecundaciones múltiples, que es otra cosa: se forman varios embriones y en general solo uno se desarrolla plenamente.')
it('mc', 'flor', 'La frutilla es un ejemplo de fruto falso o complejo porque:',
   o=['En su formación participa el receptáculo floral, además del carpelo', 'Tiene más de una semilla',
      'Proviene de varias flores', 'No tiene pericarpo'], c=0, a='Porque interviene el receptáculo floral')
it('ms', 'flor', 'Sobre la clasificación de frutos, señalá lo correcto:',
   o=['Los simples provienen de un solo gineceo y pueden ser carnosos o secos',
      'Los agregados provienen de varios carpelos libres de una misma flor',
      'Los múltiples provienen de varias flores de una inflorescencia',
      'Todos los frutos provienen de una sola flor'], c=[0, 1, 2], a='Las tres primeras')
it('mc', 'flor', 'Las partes de la semilla son:',
   o=['Tegumentos o testa, embrión y tejido de reserva', 'Pericarpo, mesocarpo y endocarpo',
      'Cáliz, corola y perianto', 'Exina, intina y nucelo'], c=0, a='Testa, embrión y reserva',
   w='El tejido de reserva puede ser endosperma o perisperma. Algunas semillas llevan penachos de pelos para facilitar la dispersión por el viento.')
it('mc', 'sis', '¿Qué significa literalmente «gimnosperma» y qué implica?',
   o=['Semillas desnudas: no quedan encerradas en un fruto en la madurez',
      'Semillas encerradas en un vaso o vaina', 'Plantas sin semilla', 'Plantas sin flor ni raíz'],
   c=0, a='Semillas desnudas',
   w='«Angiosperma», en cambio, se traduce como semillas encerradas en un vaso o vaina: ahí la semilla queda dentro del fruto.')
it('ms', 'sis', 'Sobre los espermatófitos, señalá lo correcto:',
   o=['Son cormófitos: tienen raíz, tallo y hojas', 'En su ciclo predomina la generación esporofítica',
      'El gametofito masculino se desarrolla dentro del grano de polen',
      'El gametofito femenino es el saco embrionario del óvulo',
      'La fase gametofítica es la parte visible de la planta'], c=[0, 1, 2, 3], a='Todas menos la última',
   w='Justamente al revés: la fase gametofítica está muy reducida y la parte conspicua de la planta es el esporofito.')
it('mc', 'sis', '¿Cuál es la única especie viviente de la división Ginkgophyta?',
   o=['Ginkgo biloba', 'Ginkgo officinalis', 'Pinus sylvestris', 'Ephedra sinica'], c=0, a='Ginkgo biloba',
   w='Es un árbol dioico de hasta 30 metros, con hojas de limbo generalmente bilobulado y nervaduras ramificadas que no se anastomosan entre sí. Tuvo su máximo desarrollo en el Mesozoico.')
it('ms', 'sis', '¿Qué grupos de compuestos se identificaron en la hoja de Ginkgo biloba?',
   o=['Flavonoides libres y como heterósidos', 'Biflavonoides (flavonas dimerizadas)',
      'Lactonas policíclicas: bilobálidos y ginkgólidos A, B y C', 'Alcaloides tropánicos'],
   c=[0, 1, 2], a='Los tres primeros')
it('ms', 'sis', 'Sobre la acción del extracto de ginkgo, señalá lo correcto:',
   o=['Produce vasorrelajación arterial', 'Es tónico venoso', 'Inhibe la agregación plaquetaria',
      'Aumenta la resistencia capilar y disminuye su hiperpermeabilidad', 'Es un vasoconstrictor potente'],
   c=[0, 1, 2, 3], a='Todas menos la última',
   w='El resultado global es más irrigación de los tejidos, menos acumulación de productos tóxicos de la hipoxia y la acidosis, y menor riesgo de trombosis.')
it('mc', 'sis', 'El xilema secundario de las gimnospermas está integrado por:',
   o=['Traqueidas', 'Vasos o tráqueas', 'Tubos cribosos', 'Fibras liberianas'], c=0, a='Traqueidas')
it('mc', 'eco', '¿Cómo se definió la simbiosis en la ficha de la cátedra?',
   o=['Un estado de interdependencia fisiológica equilibrada entre dos o más organismos, en el que no se estimulan permanentemente los mecanismos de reacción defensiva',
      'Una relación en la que un organismo se beneficia a costa del otro',
      'Una asociación casual que puede ocurrir o no', 'La fusión de dos especies en una sola'],
   c=0, a='Interdependencia fisiológica equilibrada, sin reacción defensiva permanente',
   w='El punto importante es que es una característica permanente de los ciclos vitales, no una interacción casual, e implica contacto físico e intercambio de metabolitos.')
it('mc', 'eco', 'En un liquen, ¿cómo se llaman las células del alga y las hifas del hongo?',
   o=['Ficobionte y micobionte', 'Micobionte y ficobionte', 'Arbúsculo y vesícula',
      'Esporofito y gametofito'], c=0, a='Ficobionte (alga) y micobionte (hongo)')
it('mc', 'eco', 'La mayoría de los micobiontes de los líquenes son ascomicetes, así que su reproducción sexual se hace por:',
   o=['Ascosporas', 'Basidiosporas', 'Conidios', 'Zoosporas'], c=0, a='Ascosporas',
   w='Aun así, la reproducción vegetativa es un medio de dispersión mucho más eficiente que iniciar una simbiosis nueva entre una ascospora y el alga.')
it('mc', 'eco', '¿Qué es la red de Hartig y en qué tipo de micorriza aparece?',
   o=['El desarrollo intercelular del hongo dentro de la corteza de la raíz, en las ectomicorrizas',
      'El manto de hifas externo, en las micorrizas vesículo-arbusculares',
      'Las vesículas de reserva del hongo', 'El conjunto de hifas externas que absorben fósforo'],
   c=0, a='El crecimiento intercelular del hongo en la corteza radical, en ectomicorrizas')
it('prob', 'eco', 'Compará los dos tipos de micorrizas en cuanto a estructura, porcentaje de plantas que las forman y tipo de plantas involucradas.',
   pi='Pensá primero si el hongo forma manto por fuera o no, y después en los números.',
   d=['Ectomicorrizas', 'Micorrizas vesículo-arbusculares (VA)'],
   s=[{'t': 'Ectomicorrizas', 'e': 'El hongo, en general un basidiomicete, forma un manto de hifas que cubre la raíz y, dentro de la corteza, crece intercelularmente formando la red de Hartig.',
       'r': 'Las forman alrededor del 3 % de las plantas superiores, en su mayoría de interés forestal: pino, abeto, abedul, haya, roble, eucalipto'},
      {'t': 'Vesículo-arbusculares', 'e': 'No forman manto externo: el hongo se desarrolla en el interior de la raíz, inter e intracelularmente, con dos elementos morfológicos típicos, los arbúsculos y las vesículas.',
       'r': 'Son el tipo más distribuido en la naturaleza: las forman alrededor del 96 % de las plantas, con especies de gran interés agrícola e industrial'},
      {'t': 'Ventaja común', 'e': 'Las hifas externas, por su longitud y distribución, permiten explorar un volumen de suelo muy superior al que alcanzan las raíces sin micorrizar.',
       'r': 'Aumenta el campo de absorción de fósforo, de gran interés en la nutrición vegetal'}],
   a='Las ectomicorrizas forman manto externo más red de Hartig, están en el 3 % de las plantas superiores y son sobre todo forestales; las vesículo-arbusculares no forman manto, '
     'crecen inter e intracelularmente con arbúsculos y vesículas, y están en el 96 % de las plantas, incluidas las de interés agrícola. '
     'Las dos aumentan el volumen de suelo explorado y, con eso, la absorción de fósforo.')
it('mc', 'dro', '¿Qué es una droga vegetal?',
   o=['La parte o las partes de la planta que se emplean con fines medicinales', 'La planta entera, siempre',
      'El principio activo purificado', 'Cualquier extracto de una planta'],
   c=0, a='La parte de la planta empleada con fines medicinales',
   w='Es importante porque casi nunca se usa la planta entera: puede ser la corteza, la raíz, el rizoma, la hoja, la flor, el fruto o la semilla.')
it('ms', 'dro', '¿Cómo pueden ordenarse las drogas vegetales?',
   o=['Por familias', 'Por componentes químicos', 'Por grupos morfológicos: cortezas, raíces, hojas, semillas',
      'Por orden alfabético del nombre vulgar, que es el criterio oficial'], c=[0, 1, 2], a='Las tres primeras')
it('mc', 'dro', 'Algunas drogas se componen de más de una parte morfológica. ¿Cuál de estos es un ejemplo de droga formada por partes subterráneas, raíces y rizomas?',
   o=['La ipecacuana', 'El paico', 'El ginkgo', 'La jojoba'], c=0, a='La ipecacuana',
   w='El paico, en cambio, es un ejemplo de droga formada por partes aéreas, floríferas o fructíferas.')
it('mc', 'dro', 'Según la ficha, los órganos vegetales protectores son:',
   o=['El cáliz y la corola', 'La raíz, el tallo y la hoja', 'Los estambres y los carpelos',
      'La epidermis y el súber'], c=0, a='Cáliz y corola',
   w='Los vegetativos son raíz, tallo y hoja, que juntos forman el aparato de nutrición, y los reproductores son estambres y carpelos.')
it('vf', 'dro', 'Solo las plantas vasculares o traqueófitas tienen raíz, tallo y hojas verdaderos.',
   c=True, a='Verdadero',
   w='Son las pteridófitas (helechos), las gimnospermas y las angiospermas. En briófitas no hay órganos verdaderos.')

data = {'key': K, 'items': items, 'teoria': teoria, 'exams': [], 'lessons': {}}
json.dump(data, open(f'site/data/{K}.json', 'w'), ensure_ascii=False)
b = json.load(open('site/bank.json'))
b['materias'] = [m for m in b['materias'] if m['key'] != K]
b['materias'].append({'key': K, 'nombre': 'Farmacobotánica', 'corto': 'Farmacobotánica',
                      'color': '#2e7d32', 'n': len(items), 'nt': len(teoria), 'anio': 1, 'nplan': 7})
for p_ in b['plan']:
    if p_['n'] == 7: p_['key'] = K
json.dump(b, open('site/bank.json', 'w'), ensure_ascii=False)
p = json.load(open('site/pref.json')); p['fb-'] = K; json.dump(p, open('site/pref.json', 'w'), ensure_ascii=False)
print(len(items), 'items ·', len(teoria), 'temas')
