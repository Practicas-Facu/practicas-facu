# -*- coding: utf-8 -*-
# Farmacobotánica: «REPASO segundo y primer parcial - con respuestas.pptx» y «REPASO 1° PARCIAL.pptx»
# (21-22 MB cada uno, leídos desde el disco sincronizado). Se omiten las preguntas que dependen de un esquema.
import json
K = 'fbot'
d = json.load(open(f'site/data/{K}.json')); items = d['items']; n0 = len(items)
CIT, MER, TEJ, RAIZ, TH, FFS, SIS, DRO, MED = ('Citología vegetal: pared celular y organelas', 'Tejidos meristemáticos',
  'Tejidos permanentes: protección, sostén y conducción', 'Organografía: la raíz', 'Organografía: tallo y hoja',
  'Flor, fruto y semilla', 'Sistemática aplicada: gimnospermas y angiospermas', 'Droga vegetal y grupos morfológicos',
  'Drogas vegetales medicinales por acción')
SR = 'Repasos de 1.er y 2.º parcial de la cátedra (.pptx), carpeta «7.Farmacobotanica»'
OK = 'Consigna y respuesta tomadas del repaso de la cátedra, que trae esta pregunta resuelta.'
OJ = 'Consigna del repaso de la cátedra. El archivo no trae la respuesta marcada: la resolución es nuestra.'
def add(k, t, q, a, ojo=OJ, **kw):
    o = {'id': f'fb-{len(items)+1:03d}', 'm': K, 'k': k, 't': t, 'q': q, 'a': a, 'src': SR, 'ojo': ojo}
    o.update(kw); o['t0'] = t; items.append(o)
def mc(t, q, ops, c, x, ojo=OJ): add('mc', t, q, ops[c], ojo, o=ops, c=c, x=x)

add('open', MED, 'Una monografía de la Farmacopea Argentina describe una droga en polvo pardo amarillenta pálida, algo aromática: fragmentos de súber de paredes delgadas, parénquima con granos de almidón simples o de dos a cinco compuestos, células con drusas de oxalato de calcio, parénquima con canales secretores de masas anaranjado-parduscas, vasos reticulados, anulares y escalariformes, y fibras floemáticas de extremos irregulares o espatulados. Entre boldo, manzanilla, ginkgo, ginseng y centella, ¿a cuál corresponde? Indicá origen botánico, parte usada, principios activos, acción y sustancias ergásticas.',
    'Ginseng. Lo que decide es la presencia de súber, almidón abundante y canales secretores: es la anatomía de un órgano subterráneo de reserva, una raíz. Se descartan boldo, ginkgo y centella, que se usan por la hoja (tendrían epidermis con estomas, mesófilo y pelos), y manzanilla, que es una flor (tendría polen y restos de corola). '
    'Origen botánico: Panax ginseng, Araliáceas. Parte usada: raíz. Principios activos: ginsenósidos, que son saponinas triterpénicas, y algo de aceite esencial. Acción: adaptógena, antiasténica, tónica e inmunoestimulante. '
    'Sustancias ergásticas: almidón y drusas de oxalato de calcio.', ojo=OK)
add('open', MED, 'Una monografía describe una droga en polvo con epidermis superior de paredes anticlinales onduladas, epidermis inferior con estomas principalmente paracíticos, pelos tectores estrellados de 4 a 12 brazos, fibras lignificadas con vaina de cristales prismáticos, parénquima en empalizada, esclereidas ramificadas y prismas y drusas de oxalato de calcio. Entre regaliz, castaño de Indias, digital, ginseng y frángula, ¿a cuál corresponde? Indicá origen botánico, parte usada, principios activos, acción y sustancias ergásticas.',
    'Digital. Hay epidermis con estomas y mesófilo en empalizada, así que es una hoja, y de las opciones la única que se usa por la hoja es la digital. Se descartan regaliz y ginseng (raíces), castaño de Indias (semilla) y frángula (corteza). '
    'Origen botánico: Digitalis spp. (D. purpurea, D. lanata), tradicionalmente Escrofulariáceas, hoy ubicada en Plantagináceas. Parte usada: hoja. Principios activos: heterósidos cardiotónicos, como digitoxina y, en D. lanata, digoxina. Acción: cardiotónica, aumenta la fuerza de contracción del miocardio. '
    'Sustancias ergásticas: cristales prismáticos y drusas de oxalato de calcio.', ojo=OK)
mc(TEJ, 'En el análisis microscópico de una droga vegetal que es una semilla, indicá qué se puede observar:', [
    'Positivo con azul de toluidina (o azul brillante de Coomassie) y lenticelas', 'Unidades de vaso con distintos engrosamientos y restos de súber',
    'Vasos anillados y espiralados y mesófilo en empalizada con estomas anomocíticos', 'Positivo con lugol y restos de corola', 'Ninguna es correcta'], 4,
    'Una semilla puede dar positivo con lugol (almidón) o con colorantes de proteínas (aleurona), pero no tiene lenticelas, ni súber, ni mesófilo con estomas, ni corola: cada opción mezcla un rasgo posible con otro propio de otros órganos.')
mc(TEJ, 'Respecto de los tipos de haces vasculares, indicá la frase correcta:', [
    'Los bicolaterales se observan dispersos en transcortes de tallos de monocotiledóneas', 'Los radiales se observan en transcortes de hojas',
    'Los colaterales abiertos se observan en transcortes de tallos primarios de dicotiledóneas', 'Los cerrados se observan en transcortes de raíz'], 2,
    'En dicotiledóneas el haz colateral es abierto porque conserva cámbium entre floema y xilema, lo que permite el crecimiento secundario. En monocotiledóneas son cerrados y dispersos; los radiales son propios de la raíz.')
mc(FFS, 'El pericarpo se origina:', ['Del mesocarpo', 'Del felógeno', 'Del endocarpo', 'De la hoja carpelar'], 3,
    'El pericarpo es la pared del fruto y deriva de la pared del ovario, es decir de la hoja carpelar. Mesocarpo y endocarpo son capas del propio pericarpo, no su origen.')
add('open', CIT, 'Completá: (A) … son productos del protoplasto, algunos con función de reserva y otros de desecho. (B) En farmacobotánica, se denomina … a la parte de la planta de donde se extraen los principios activos.',
    '(A) Sustancias ergásticas. (B) Droga vegetal.')
add('ms', CIT, 'Son sustancias ergásticas:', 'Las cuatro.', o=['Almidón', 'Taninos', 'Aceites fijos', 'Pigmentos'], c=[0, 1, 2, 3],
    x='Son productos del metabolismo del protoplasto, de reserva o de desecho: granos de almidón y aleurona, gotas de aceite, cristales de oxalato de calcio, taninos y pigmentos.')
mc(TEJ, 'El colénquima está presente en:', ['Hoja, raíz y tallo', 'Todos los órganos vegetales', 'Hoja y tallo', 'Tallo y raíz'], 2,
    'Es el tejido de sostén de los órganos jóvenes en crecimiento y de partes aéreas: tallos herbáceos, pecíolos y nervaduras. Es raro en la raíz, donde el sostén lo da el cilindro central.')
mc(SIS, 'Las dicotiledóneas se caracterizan por poseer:', [
    'Raíz pivotante, tépalos y mesófilo homogéneo', 'Raíz fibrosa, haces colaterales abiertos y perianto',
    'Hojas retinervadas, perianto, y raíces y tallos que pueden presentar xilema primario y secundario',
    'Hojas retinervadas, perianto, y raíces y tallos solo con crecimiento primario', 'a y c son correctas'], 2,
    'Los tépalos, la raíz fibrosa y el crecimiento solo primario son rasgos de las monocotiledóneas. Las dicotiledóneas tienen hojas de nervadura reticulada, flor con perianto diferenciado en cáliz y corola, y crecimiento secundario.')
mc(TEJ, 'Señalá el ítem correcto sobre el colénquima:', [
    'Es un tejido de sostén cuyas células tienen una pared secundaria importante', 'Es un tejido de sostén cuyas células tienen pared primaria con distintos engrosamientos',
    'Es un tejido fotosintético con pared primaria engrosada', 'Es un tejido fotosintético con pared secundaria engrosada', 'Ninguna es correcta'], 1,
    'El colénquima es tejido de sostén de células vivas, con pared primaria engrosada de forma desigual (angular, laminar, lagunar). El sostén con pared secundaria lignificada y células muertas es el esclerénquima.')
add('open', TEJ, '¿Cuál es la función del clorénquima?',
    'Es el parénquima con cloroplastos: su función es la fotosíntesis. En la hoja forma el mesófilo, en empalizada y esponjoso.')
add('open', MER, '¿Cuáles son los meristemas laterales o secundarios y qué origina cada uno?',
    'El cámbium vascular, que produce xilema secundario hacia adentro y floema secundario hacia afuera, y el felógeno o cámbium suberoso, que produce súber hacia afuera y felodermis hacia adentro. Son los responsables del crecimiento en grosor.')
add('open', FFS, 'En angiospermas, luego de la fecundación, ¿en qué se transforman el ovario y los óvulos?',
    'El ovario se transforma en el fruto y los óvulos en las semillas.')
add('open', TEJ, 'Mencioná todos los tejidos que componen la peridermis.',
    'Súber o corcho, felógeno y felodermis. El felógeno es el meristema que da súber hacia afuera y felodermis hacia adentro. Las lenticelas son zonas de la peridermis con células sueltas que permiten el intercambio gaseoso.')
mc(FFS, 'Un fruto simple, carnoso y con todo el pericarpio carnoso se denomina:', ['Legumbre', 'Cariopse', 'Drupa', 'Baya', 'Folículo'], 3,
    'En la baya todo el pericarpio es carnoso, como en el tomate o la uva. En la drupa el endocarpo es leñoso y forma el carozo, como en el durazno.')
mc(FFS, 'Un fruto simple, seco e indehiscente se denomina:', ['Baya', 'Folículo', 'Cariopse', 'Cápsula', 'Drupa'], 2,
    'La cariopse, propia de las gramíneas, es seca y no se abre, con el pericarpio soldado a la semilla. Folículo y cápsula son secos pero dehiscentes; baya y drupa son carnosos.')
add('open', MER, 'Indicá el origen de los meristemas primarios y secundarios y qué tejidos genera cada uno.',
    'Primarios, derivados de los meristemas apicales: la protodermis origina la epidermis; el meristema fundamental, el parénquima, el colénquima y el esclerénquima; el procámbium, los tejidos vasculares primarios y el cámbium fascicular. '
    'Secundarios o laterales: el cámbium origina xilema y floema secundarios, y el felógeno origina súber y felodermis.')
add('open', TH, 'Compará la estructura primaria del tallo de monocotiledóneas y dicotiledóneas.',
    'Monocotiledóneas: epidermis uniestratificada con estomas, parénquima clorofílico o incoloro, a veces un anillo de colénquima o esclerénquima, y numerosos haces vasculares colaterales cerrados o concéntricos, dispersos, sin distinción entre corteza y médula. '
    'Dicotiledóneas: epidermis uniestratificada con estomas; corteza con hipodermis colenquimática, parénquima cortical clorofílico y endodermis o vaina amilífera, en general poco marcada; y un cilindro central con periciclo, haces colaterales abiertos o bicolaterales dispuestos en anillo, y médula parenquimática. '
    'La estructura secundaria agrega peridermis, y en el cilindro central floema y xilema secundarios a ambos lados del cámbium.')
n = len(items) - n0
json.dump(d, open(f'site/data/{K}.json', 'w'), ensure_ascii=False)
b = json.load(open('site/bank.json'))
for m in b['materias']:
    if m['key'] == K: m['n'] = len(items)
json.dump(b, open('site/bank.json', 'w'), ensure_ascii=False)
print(f'+{n} → {len(items)}')
