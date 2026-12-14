# -*- coding: utf-8 -*-
# Amplía Farmacognosia con «Guia teóricos parte 2 Heterósidos.pdf» (60 pág.) y
# «teoria tp 2024 CORREGIDO.pdf» (67 pág.) de la carpeta «26.Farmacognosia» del Drive.
import json
K = 'fgn'
d = json.load(open(f'site/data/{K}.json'))
T = {
 'def': 'Definiciones y metabolitos secundarios',
 'het': 'Heterósidos: estructura, clasificación y propiedades',
 'hid': 'Hidrólisis y solubilidad de los heterósidos',
 'fla': 'Flavonoides',
 'ext': 'Métodos extractivos',
 'fac': 'Factores que intervienen en la extracción',
}
SR = '«Guia teóricos parte 2 Heterósidos» y «Guía de teoría de TP: extracción, cromatografía, HPLC» de la carpeta «26.Farmacognosia» del Drive'
OJ = 'No salió de un parcial: es una pregunta de práctica que armó Claude con las guías teóricas de la cátedra.'

d['teoria'] += [
 {'t': T['def'], 'tit': 'Las definiciones que hay que tener exactas', 'tb': [], 'p': [
  'Planta medicinal: cualquier planta que contenga en uno o más de sus órganos sustancias con actividad farmacológica que puedan usarse con fines terapéuticos o como prototipo para obtener nuevos fármacos.',
  'Droga vegetal: la parte de la planta medicinal, la planta entera o los productos obtenidos de ella por incisión o cualquier otra técnica —gomas, resinas, látex— que no han sufrido más manipulación que los procesos de recolección y conservación. La clave está en esa última parte: si hubo fraccionamiento o purificación, ya no es droga vegetal.',
  'Principio activo: la sustancia o sustancias responsables de la acción farmacológica. Preparación vegetal: todo material vegetal triturado o pulverizado, extractos, tinturas, aceites grasos o esenciales, jugos y preparaciones cuya producción comprende procesos de fraccionamiento, purificación y concentración.',
  'Extracto: preparado concentrado de consistencia líquida, semisólida y plástica, o sólida y pulverulenta, que se obtiene a partir de material vegetal por acción de soluciones extractivas. El extracto crudo o entero es el primero, sin ningún proceso de purificación; el extracto purificado es el que se sometió a procesos para sacarle lo que no interesa farmacológicamente —clorofilas, pigmentos, ácidos orgánicos, resinas, grasas—, por ejemplo mediante partición líquido-líquido.',
  'Metabolitos primarios: aminoácidos, nucleótidos, azúcares y lípidos, presentes en todas las plantas y cumpliendo las mismas funciones. Metabolitos secundarios o productos naturales: moléculas que no tienen función directa en fotosíntesis, respiración, asimilación de nutrientes, transporte de solutos ni síntesis de proteínas, carbohidratos o lípidos. Se sintetizan en pequeñas cantidades, con distribución restringida: a menudo su producción se limita a un género, una familia o incluso algunas especies.',
  'Las plantas tienen potencial terapéutico de tres formas: como fuente de principios activos puros químicamente definidos, por ejemplo el taxol para el cáncer; con acciones farmacológicas moderadas o menos específicas; y cuando se desconoce el principio activo responsable de la acción, como en la tintura de valeriana.',
  'Un punto conceptual que la cátedra subraya: a diferencia de los fármacos sintéticos, basados en una única molécula, muchos medicamentos fitoterápicos actúan por acción aditiva o sinérgica de varios compuestos sobre uno o varios sitios. Ese sinergismo no solo da eficacia contra un espectro más amplio, sino que disminuye las posibilidades de desarrollar resistencia y puede eliminar efectos secundarios asociados al predominio de un solo compuesto.',
  'En farmacia las plantas medicinales se usan en forma directa, al natural, solas o en mezclas; en forma de preparaciones vegetales, extractos o tinturas; como fuente de precursores de principios activos; y como herramientas en experimentación farmacológica.']},
 {'t': T['het'], 'tit': 'Qué es un heterósido', 'tb': [], 'p': [
  'Los heterósidos son compuestos que resultan de la combinación del grupo reductor de un azúcar con una sustancia no glucídica, con eliminación de una molécula de agua. Químicamente son acetales: por hidrólisis dan una molécula no glucídica, el aglucón o genina, y uno o más azúcares, el glucón.',
  'Según el átomo por el que se une el azúcar hay tres tipos. O-heterósidos: la unión se produce entre la función reductora del azúcar y un hidroxilo, fenólico o alcohólico, del aglucón. S-heterósidos: la unión se hace a través de azufre. C-heterósidos: la unión se efectúa entre el grupo reductor del azúcar y un hidrógeno lábil del aglucón; estos son difíciles de hidrolizar, porque la unión genina-azúcar es carbono-carbono.',
  'Otra distinción que se pregunta: glucósidos son los que por hidrólisis dan el aglucón y solo glucosa; glicósidos son aquellos entre cuyos productos de hidrólisis aparecen otros azúcares además de la glucosa.',
  'Los azúcares más frecuentes: la D-glucosa es el más común, y también aparecen fructosa, galactosa, manosa y pentosas como arabinosa y xilosa; metilpentosas como la ramnosa; y desoxiazúcares como la digitoxosa y la cimarosa, propios de los cardiotónicos. Las cadenas llegan a 4 o 5 azúcares, y hasta 7 en algunas saponinas.',
  'Clasificarlos es difícil. Por los azúcares es complicado, porque muchos todavía son desconocidos. Por sus acciones farmacológicas tiene la desventaja de dejar afuera muchos heterósidos de valor farmacognóstico que no tienen acción alguna. La cátedra elige clasificarlos según la estructura química de la genina: antraquinonas, fenoles, triterpenos, cardiotónicos, saponinas, flavonoides.',
  'Distribución: ciertas familias son muy ricas en un tipo. Los cardiotónicos abundan en Apocináceas y Escrofulariáceas; los antraquinónicos, en Ramnáceas. Un mismo heterósido puede estar en géneros distintos: la rutina aparece en Sophora, Ruta y Eucalyptus. Por órgano: cortezas, como la cáscara sagrada con antraquinónicos; hojas y folíolos, como el sen, también antraquinónicos; semillas, como el estrofanto con cardiotónicos; bulbo, como la escila, también cardiotónicos. Muchos heterósidos se nombran por la planta de origen con el sufijo «ósido»: rutinósido, de Ruta graveolens.',
  'Propiedades generales: son sólidos, cristalinos, incoloros o coloreados según la estructura de la genina, de sabor amargo. Son ópticamente activos, y casi siempre los más activos son los levógiros, con excepciones como la d-tubocurarina de los curares.',
  'Un punto central: la acción farmacológica se debe a la naturaleza química del aglucón. El azúcar solo le confiere mayor solubilidad, y por esa vía influye en la actividad del principio activo, pero no es el que la produce.']},
 {'t': T['hid'], 'tit': 'Hidrólisis, solubilidad y caracterización', 'tb': [], 'p': [
  'La propiedad común a todos los heterósidos es la facultad de hidrolizarse por acción de enzimas y de ácidos: se fija una molécula de agua y se rompe el heterósido, liberando el aglucón y el azúcar.',
  'En las plantas frescas existen los heterósidos genuinos o primarios, que contienen todos sus azúcares pero pierden fácilmente uno por acción de las enzimas del vegetal. El dato clave: en todos los vegetales que contienen heterósidos, estos están en un tejido determinado, y en ese mismo tejido pero en células distintas están las enzimas capaces de hidrolizarlos. No se tocan, salvo que se rompa el tejido por injuria o por procesos fisiológicos como la germinación.',
  'Hidrólisis enzimática: es parcial y específica. Hidrólisis ácida: puede ser total o parcial según el tiempo de exposición, y es inespecífica; se hace con ácidos diluidos en caliente y rompe las uniones azúcar-azúcar empezando por la más alejada del aglucón. Para compuestos nuevos hay que tomar alícuotas a distintos tiempos para ir reconociendo los productos intermedios.',
  'Solubilidad: como tienen azúcares unidos, los heterósidos son más solubles en agua que las geninas libres, aunque eso depende de la naturaleza del aglucón y del número de azúcares. Son solubles además en alcohol y en mezclas alcohol-agua, y poco solubles en el resto de los solventes orgánicos, con la excepción de los cardiotónicos. Los aglucones libres, en cambio, son insolubles en agua y solubles en solventes orgánicos.',
  'No existe una única reacción de caracterización, porque los núcleos químicos de las geninas son distintos. El esquema general es hidrolizar e identificar los productos: los azúcares, directamente por cromatografía descendente; las geninas, según su núcleo químico, y después por cromatografía sobre planos o en columna. Para cardiotónicos las reacciones son Kedde, Liebermann-Burchard y Keller-Kiliani.',
  'Los heterósidos provienen de rutas metabólicas distintas según la estructura de la genina. La única reacción común a todos es la unión del azúcar al aglucón, catalizada por uridiltransferasas y glicosiltransferasas.']},
 {'t': T['fla'], 'tit': 'Flavonoides', 'tb': [], 'p': [
  'Los flavonoides, libres o como heterósidos, son el grupo más amplio de fenoles naturales. Todos tienen un carbonilo en posición 4, y las variaciones se producen en la posición 3 y en el anillo B. Se conocen más de 2.000, de los cuales unos 500 están en forma libre.',
  'Pueden encontrarse como aglucones libres o glicosidados, como O-heterósido o C-heterósido, más frecuentemente con D-glucosa. Los O-heterósidos se unen en general al OH en C3 en los flavonoles y al OH en 7 en otros casos; las geninas difieren sobre todo en la posición de los OH, en 5 y 7 del anillo A y en 3′ y 4′ del B. Las antocianidinas también forman O-heterósidos.',
  'Distribución: están disueltos en la savia de los vegetales superiores, sobre todo en plantas jóvenes, y son pigmentos ampliamente distribuidos en flores, frutos, hojas, tallos, leños, cortezas, raíces y semillas. Abundan en Poligonáceas, Rutáceas, Leguminosas y Umbelíferas. Las flavonas e isoflavonas suelen ser de color amarillo a naranja; las antocianidinas son pigmentos rojos o azules. Las geninas libres se concentran en tejidos leñosos, cortezas, raíces, rizomas y exudados resinosos.',
  'Propiedades: son compuestos coloreados, y el aglucón tiene color más intenso que el heterósido; cristalinos, de punto de fusión definido y sabor amargo. La solubilidad depende del grado de hidroxilación y de glicosidación: las geninas son solubles en solventes orgánicos y los heterósidos flavonoides en solventes polares, alcohol, mezclas alcohol-agua y agua caliente, e insolubles en apolares. Su solubilidad en polares aumenta con el número de OH y con los restos de azúcar.',
  'Una propiedad útil: los flavonoides se disuelven en álcalis dando soluciones coloreadas, generalmente amarillas, que por adición de ácidos vuelven a incoloras. Eso se debe a que forman estructuras resonantes responsables del color. Y son fácilmente hidrolizables por vía ácida o enzimática.',
  'Reacciones de caracterización. Shinoda: positiva para todos los flavonoides excepto las chalconas; se funda en la producción de hidrógeno naciente que actúa sobre el flavonoide dando una antocianidina de color rojo escarlata, y el positivo va de rosa a magenta. Cloruro férrico, para compuestos con o-difenoles: un OH da amarillo fuerte, dos OH dan verde y tres OH dan azul-negro. Cloruro de aluminio: los flavonoles con OH en 5 o con ortohidroxilo en 3′ y 4′ dan una laca amarilla. Acetato básico de plomo: precipita con la mayoría; acetato neutro: solo con los que tienen OH en orto. Las antocianidinas, por acción del amoníaco, dan verde azulado o verde; las chalconas, con amoníaco, viran de amarillo a naranja o rojo-naranja.',
  'Para extraer flavonoides hay que hacer primero una extracción con metanol y después con tres o cuatro solventes de polaridad creciente, porque su solubilidad es muy variable. Y nunca extraer en medio ácido, porque se hidrolizan fácilmente.']},
 {'t': T['ext'], 'tit': 'Tipos de procesos extractivos', 'tb': [], 'p': [
  'Extracción mecánica: se aplica una fuerza mecánica al material vegetal para obtener los principios activos disueltos en los fluidos propios de la planta. Puede ser expresión directa, como en zumos y aceites fijos, o incisiones en la droga vegetal, como para la goma arábiga.',
  'Destilación por arrastre con vapor: se basa en la diferente volatilidad de los componentes y es el método apropiado para separar los aceites esenciales, que son volátiles. Su técnica está descrita en la Farmacopea Argentina VII edición, volumen I, en el punto 630 de determinación de aceites esenciales.',
  'Extracción con gases en condiciones supercríticas: trabaja a presión y temperatura superiores a las críticas. La densidad de esos fluidos varía directamente con su poder solvatante, que cambia con pequeñas variaciones de presión y temperatura, y eso los vuelve solventes excelentes y muy selectivos: penetran el material y su solvatación es modulable. Los gases más usados son CO₂ y butano. La gran ventaja es que el solvente se elimina solo, por ser gas, de modo que los extractos son de alta pureza y libres de restos de solvente.',
  'Extracción sólido-líquido: es una operación difusional o de transferencia de materia de una fase a otra, y siempre tienen que existir dos fases para que ocurra. Lo característico es que se crea una fase nueva, el extracto, al agregar la fase líquida del solvente. Como el solvente no contiene la sustancia buscada, se establece una diferencia de concentración entre ambas fases, que es la fuerza impulsora de la transferencia; esta continúa hasta alcanzar un equilibrio que depende del coeficiente de reparto.',
  'Dos términos que conviene no confundir: el marco es la droga vegetal una vez extraída con el solvente; el refinado es el remanente de una extracción líquido-líquido.']},
 {'t': T['fac'], 'tit': 'De qué depende que una extracción salga bien', 'tb': [], 'p': [
  'Superficie de contacto: la droga tiene que estar convenientemente desecada y triturada, para que el solvente alcance el interior del material.',
  'Polaridad del solvente: la naturaleza del solvente selecciona el tipo de sustancia extraída, porque en general los polares extraen sustancias polares y los apolares, apolares. El metanol es considerado el solvente universal, porque puede extraer de la droga tanto sustancias poco polares como medianamente polares y polares. Un dato práctico: los extractos acuosos tienen estabilidad poco duradera y son fácilmente atacados por hongos y microorganismos, así que en general hay que usarlos de inmediato; los extractos con solventes orgánicos son más estables.',
  'Temperatura: el aumento favorece la extracción porque aumenta la solubilidad, pero puede degradar estructuras químicas. La temperatura ideal depende de los principios activos y de la droga: raíces y cortezas son materiales más resistentes que hojas o flores.',
  'Tiempo de contacto: a mayor tiempo, mayor extracción, hasta llegar al equilibrio que fija el coeficiente de reparto.',
  'Agregado de nuevas porciones de solvente: como la extracción se detiene al llegar al equilibrio, conviene renovar el solvente. Al agregar solvente puro se restablece la diferencia de composición entre las fases y empieza una nueva extracción, hasta un nuevo equilibrio; repitiendo sucesivamente se agota la extracción de ese principio activo.',
  'Antes de extraer heterósidos hay una precaución específica. Los tejidos contienen glicosidasas y otras enzimas capaces de modificar su estructura, y al recolectar la droga se producen reacciones autolíticas que hidrolizan parcial o totalmente los heterósidos. Si el material no se desecó correctamente, o si el almacenamiento es prolongado, se liberan aglucones que después se extraen y se aíslan, y eso da un dato erróneo de la composición química de la planta. La desecación inmediata y rápida del material fresco alcanza para evitarlo.']},
]

items = d['items']
def it(k, t, q, **kw):
    x = {'id': f'fg-{len(items)+1:03d}', 'm': K, 'k': k, 't': t, 'q': q, 'src': SR, 'ojo': OJ}
    x.update(kw); x['t0'] = x['t']; items.append(x)

it('mc', T['def'], '¿Cuál es la diferencia entre droga vegetal y preparación vegetal?',
   o=['La droga vegetal no sufrió más manipulación que recolección y conservación; la preparación implica fraccionamiento, purificación o concentración',
      'La droga vegetal es siempre la planta entera', 'La preparación vegetal no tiene principios activos',
      'Son sinónimos'], c=0, a='El grado de manipulación')
it('mc', T['def'], 'Un extracto crudo o entero es:',
   o=['El primer extracto del material vegetal, sin ningún proceso de purificación',
      'El extracto más concentrado', 'El que se obtiene por arrastre con vapor',
      'El que no tiene solvente residual'], c=0, a='El primero, sin purificar',
   w='Viene acompañado de clorofilas, pigmentos, ácidos orgánicos, resinas y grasas, que no son de interés farmacológico; para sacarlos se lo somete a procesos como la partición líquido-líquido.')
it('ms', T['def'], '¿Qué distingue a los metabolitos secundarios de los primarios?',
   o=['No tienen función directa en fotosíntesis, respiración, asimilación de nutrientes ni síntesis de macromoléculas',
      'Tienen distribución restringida: a veces a un género, una familia o algunas especies',
      'Se sintetizan en pequeñas cantidades',
      'Están en todas las plantas cumpliendo las mismas funciones'], c=[0, 1, 2], a='Las tres primeras',
   w='Lo último describe a los metabolitos primarios: aminoácidos, nucleótidos, azúcares y lípidos.')
it('mc', T['def'], 'El taxol para el tratamiento del cáncer es ejemplo de:',
   o=['Planta como fuente de principios activos puros químicamente definidos',
      'Acción farmacológica moderada o poco específica', 'Principio activo desconocido',
      'Sinergismo entre varios componentes'], c=0, a='Principio activo puro y definido',
   w='La tintura de valeriana es el ejemplo del caso contrario: se usa aunque se desconozca el principio activo responsable de la acción.')
it('open', T['def'], '¿Por qué un medicamento fitoterápico puede ser ventajoso frente a un fármaco sintético de una sola molécula?',
   a='Porque su efecto suele resultar de la acción aditiva o sinérgica de varios compuestos que actúan en uno o varios sitios asociados a una respuesta fisiológica. '
     'Eso tiene tres consecuencias: garantiza eficacia contra una gama más amplia de patógenos, disminuye las posibilidades de que se desarrolle resistencia o respuestas adaptativas, '
     'y puede eliminar los efectos secundarios problemáticos asociados al predominio de un solo compuesto en el cuerpo. '
     'La cátedra sostiene que estas interacciones sinérgicas son la verdadera base de la eficacia terapéutica de la mayoría de las drogas vegetales.')
it('mc', T['het'], 'Químicamente, los heterósidos se definen como:',
   o=['Acetales: por hidrólisis dan una molécula no glucídica (aglucón o genina) y uno o más azúcares (glucón)',
      'Ésteres de ácidos grasos', 'Polímeros de glucosa', 'Alcaloides glicosilados'],
   c=0, a='Acetales',
   w='Resultan de la combinación del grupo reductor de un azúcar con una sustancia no glucídica, con eliminación de una molécula de agua.')
it('mc', T['het'], '¿Cuál de los tres tipos de heterósido es el más difícil de hidrolizar y por qué?',
   o=['El C-heterósido, porque la unión entre la genina y el azúcar es carbono-carbono',
      'El O-heterósido, porque el oxígeno es muy estable', 'El S-heterósido, por el azufre',
      'Todos se hidrolizan igual'], c=0, a='El C-heterósido')
it('mc', T['het'], 'La diferencia entre glucósido y glicósido es que:',
   o=['El glucósido da por hidrólisis el aglucón y solo glucosa; el glicósido da también otros azúcares',
      'Al revés', 'El glucósido no tiene azúcar', 'El glicósido es sintético'],
   c=0, a='Solo glucosa versus otros azúcares')
it('ms', T['het'], '¿Qué azúcares pueden aparecer en los heterósidos?',
   o=['D-glucosa, el más común', 'Fructosa, galactosa y manosa', 'Pentosas como arabinosa y xilosa',
      'Metilpentosas como la ramnosa y desoxiazúcares como digitoxosa y cimarosa',
      'Solo glucosa'], c=[0, 1, 2, 3], a='Todas menos la última',
   w='La digitoxosa y la cimarosa son características de los cardiotónicos. Las cadenas llegan a 4 o 5 azúcares, y hasta 7 en algunas saponinas.')
it('mc', T['het'], '¿Por qué la cátedra elige clasificar los heterósidos por la estructura de la genina y no por sus acciones farmacológicas?',
   o=['Porque clasificar por acción dejaría afuera muchos heterósidos de valor farmacognóstico que no tienen acción alguna',
      'Porque las geninas son más fáciles de aislar', 'Porque las acciones todavía no se conocen',
      'Porque es la clasificación de la Farmacopea'], c=0, a='Porque la clasificación por acción deja material afuera',
   w='Clasificar por los azúcares tampoco sirve, porque muchos siguen siendo desconocidos.')
it('ms', T['het'], 'Relacioná droga vegetal con el tipo de heterósido y el órgano:',
   o=['Cáscara sagrada: corteza, heterósidos antraquinónicos', 'Sen: hojas y folíolos, antraquinónicos',
      'Estrofanto: semillas, cardiotónicos', 'Escila: bulbo, cardiotónicos',
      'Rutina: raíz, cardiotónicos'], c=[0, 1, 2, 3], a='Todas menos la última',
   w='La rutina es un flavonoide, y aparece en géneros distintos: Sophora, Ruta y Eucalyptus.')
it('mc', T['het'], 'En un heterósido, ¿qué parte es la responsable de la acción farmacológica?',
   o=['El aglucón o genina; el azúcar solo le da mayor solubilidad e influye por esa vía',
      'El azúcar', 'Las dos por igual', 'Depende del tipo de unión'],
   c=0, a='El aglucón',
   w='Es el concepto que ordena toda la unidad: la naturaleza química del aglucón determina la acción, y el glucón modula la solubilidad y con ella la actividad.')
it('vf', T['het'], 'Entre los heterósidos ópticamente activos, casi siempre los más activos son los levógiros.',
   c=True, a='Verdadero', w='Con excepciones, como la d-tubocurarina de los curares.')
it('open', T['hid'], 'Explicá por qué en la planta fresca los heterósidos no se hidrolizan solos, aunque las enzimas que pueden hidrolizarlos estén en la misma planta.',
   a='Porque hay una separación física. En todos los vegetales que contienen heterósidos, estos se encuentran en un tejido determinado, y en ese mismo tejido pero en células distintas están las enzimas capaces de hidrolizarlos. '
     'Mientras las células están íntegras, enzimas y heterósidos no entran en contacto. El contacto se produce cuando se rompen los tejidos, sea por injuria o por procesos fisiológicos como la germinación, '
     'y ahí el heterósido se hidroliza. Esa es la razón por la que la recolección desencadena reacciones autolíticas y por la que hay que desecar rápido el material fresco.')
it('mc', T['hid'], '¿En qué se diferencian la hidrólisis enzimática y la ácida de un heterósido?',
   o=['La enzimática es parcial y específica; la ácida puede ser total o parcial según el tiempo y es inespecífica',
      'Al revés', 'Las dos son totales', 'La ácida no rompe uniones azúcar-azúcar'],
   c=0, a='Específica y parcial versus inespecífica',
   w='La ácida se hace con ácidos diluidos en caliente y rompe las uniones azúcar-azúcar empezando por la más alejada del aglucón.')
it('mc', T['hid'], '¿Por qué un heterósido es más soluble en agua que su genina libre?',
   o=['Porque tiene azúcares unidos al aglucón', 'Porque tiene menor peso molecular',
      'Porque es ópticamente activo', 'Porque es más ácido'], c=0, a='Por los azúcares',
   w='Aunque depende de la naturaleza del aglucón y de la cantidad de azúcares. Los aglucones libres son insolubles en agua y solubles en solventes orgánicos; la excepción entre los heterósidos son los cardiotónicos.')
it('mc', T['hid'], 'Las reacciones de Kedde, Liebermann-Burchard y Keller-Kiliani caracterizan geninas de tipo:',
   o=['Cardiotónico', 'Flavonoide', 'Antraquinónico', 'Saponínico'], c=0, a='Cardiotónicas')
it('mc', T['hid'], '¿Cuál es la única reacción común a la biosíntesis de todos los heterósidos?',
   o=['La unión del azúcar al aglucón, catalizada por uridiltransferasas y glicosiltransferasas',
      'La oxidación del aglucón', 'La metilación del azúcar', 'La ciclación del anillo'],
   c=0, a='La glicosidación',
   w='Las geninas provienen de rutas metabólicas distintas según su estructura, así que lo único que comparten todos es el paso de unir el azúcar.')
it('mc', T['hid'], 'En el esquema de identificación de un heterósido, los azúcares de la hidrólisis se identifican:',
   o=['Directamente por cromatografía descendente', 'Por reacción de Shinoda',
      'Por cloruro férrico', 'Por punto de fusión'], c=0, a='Por cromatografía descendente',
   w='Las geninas, en cambio, se caracterizan según su núcleo químico y después se identifican por cromatografía sobre planos o en columna.')
it('mc', T['fla'], '¿Qué tienen en común todos los flavonoides en su estructura?',
   o=['Un carbonilo en posición 4; las variaciones se dan en la posición 3 y en el anillo B',
      'Un azúcar en C3', 'Un anillo antraquinónico', 'Un núcleo esteroide'],
   c=0, a='El carbonilo en 4')
it('mc', T['fla'], '¿Qué reacción es positiva para todos los flavonoides excepto las chalconas?',
   o=['Shinoda', 'Cloruro férrico', 'Acetato neutro de plomo', 'Kedde'], c=0, a='Shinoda',
   w='Se funda en la producción de hidrógeno naciente, que actúa sobre el flavonoide dando una antocianidina de color rojo escarlata; el positivo va de rosa a magenta.')
it('prob', T['fla'], 'Se hace la reacción de cloruro férrico sobre tres geninas flavonoides distintas y se obtienen un amarillo fuerte, un verde y un azul-negro. ¿Qué información da cada color?',
   pi='La reacción de cloruro férrico responde al número de hidroxilos fenólicos.',
   d=['Reacción con solución de cloruro férrico', 'Tres resultados: amarillo fuerte, verde y azul-negro'],
   s=[{'t': 'Amarillo fuerte', 'r': 'Compuesto con 1 OH'},
      {'t': 'Verde', 'r': 'Compuesto con 2 OH'},
      {'t': 'Azul-negro', 'r': 'Compuesto con 3 OH'}],
   a='El color indica el número de hidroxilos: amarillo fuerte para 1 OH, verde para 2 OH y azul-negro para 3 OH. '
     'La reacción es para compuestos con o-difenoles, así que informa a la vez sobre la presencia de los fenoles y sobre su número.')
it('ms', T['fla'], 'Sobre las antocianidinas y las chalconas:',
   o=['Las antocianidinas son pigmentos rojos o azules', 'Por acción del amoníaco las antocianidinas dan verde azulado o verde',
      'Las chalconas, con amoníaco, viran de amarillo a naranja o rojo-naranja',
      'Las chalconas dan positiva la reacción de Shinoda'], c=[0, 1, 2], a='Las tres primeras',
   w='Las chalconas son justamente la excepción de Shinoda.')
it('mc', T['fla'], '¿Por qué los flavonoides se disuelven en álcalis dando soluciones amarillas que vuelven a incoloras con ácido?',
   o=['Porque forman estructuras resonantes responsables del color', 'Porque se hidrolizan',
      'Porque precipitan como sales', 'Porque se oxidan'], c=0, a='Por formación de estructuras resonantes')
it('open', T['fla'], '¿Cómo se extraen los flavonoides de una droga vegetal y qué hay que evitar?',
   a='Primero una extracción con metanol y después con tres o cuatro solventes de polaridad creciente, porque la solubilidad de los flavonoides es muy variable: '
     'depende del grado de hidroxilación y de glicosidación, de modo que un solo solvente nunca los saca a todos. '
     'Lo que hay que evitar es extraer en medio ácido, porque los flavonoides se hidrolizan fácilmente por vía ácida y se perdería la forma glicosidada original.')
it('mc', T['fla'], '¿Dónde se concentran las geninas o aglucones flavonoides libres?',
   o=['En tejidos leñosos, cortezas, raíces, rizomas y exudados resinosos de la madera',
      'En las flores', 'En la savia de plantas jóvenes', 'En las semillas'],
   c=0, a='En tejidos leñosos y exudados',
   w='Los heterósidos, en cambio, están disueltos en la savia de vegetales superiores, sobre todo en plantas jóvenes.')
it('mc', T['ext'], '¿Qué método extractivo corresponde a los aceites esenciales y dónde está descrito?',
   o=['Destilación por arrastre con vapor, en la Farmacopea Argentina VII, volumen I, punto 630',
      'Extracción mecánica por expresión', 'Extracción con fluidos supercríticos',
      'Extracción sólido-líquido con metanol'], c=0, a='Arrastre con vapor',
   w='Se basa en la diferente volatilidad de los componentes de la droga.')
it('ms', T['ext'], 'Ventajas de la extracción con gases en condiciones supercríticas:',
   o=['Es muy selectiva, porque el poder solvatante se modula con pequeños cambios de presión y temperatura',
      'El solvente se elimina con facilidad por ser un gas',
      'Los extractos son de alta pureza y libres de restos de solvente',
      'Es el método más barato y simple'], c=[0, 1, 2], a='Las tres primeras',
   w='Los gases más usados son CO₂ y butano.')
it('mc', T['ext'], 'En una extracción sólido-líquido, ¿cuál es la fuerza impulsora de la transferencia de materia?',
   o=['La diferencia de concentración de la sustancia entre ambas fases',
      'La temperatura', 'La agitación mecánica', 'La polaridad del solvente'],
   c=0, a='La diferencia de concentración',
   w='La transferencia continúa hasta alcanzar un equilibrio que depende del coeficiente de reparto. Y siempre tiene que haber dos fases para que la operación exista.')
it('mc', T['ext'], 'En extracción, ¿qué es el «marco»?',
   o=['La droga vegetal una vez extraída con el solvente', 'El remanente de una extracción líquido-líquido',
      'El extracto concentrado', 'El solvente agotado'], c=0, a='La droga ya extraída',
   w='El remanente de una extracción líquido-líquido es el refinado.')
it('mc', T['fac'], '¿Por qué el metanol se considera un solvente universal en farmacognosia?',
   o=['Porque puede extraer tanto sustancias poco polares como medianamente polares y polares',
      'Porque no degrada ningún principio activo', 'Porque es el más barato',
      'Porque se elimina sin dejar residuo'], c=0, a='Por su rango de polaridad')
it('ms', T['fac'], '¿Qué factores intervienen en una extracción?',
   o=['Superficie de contacto: droga desecada y triturada', 'Polaridad del solvente',
      'Temperatura', 'Tiempo de contacto', 'Agregado de nuevas porciones de solvente'],
   c=[0, 1, 2, 3, 4], a='Los cinco')
it('open', T['fac'], '¿Por qué conviene agregar nuevas porciones de solvente en vez de dejar más tiempo la misma?',
   a='Porque la extracción se detiene al llegar al equilibrio entre las dos fases, y ese equilibrio lo fija el coeficiente de reparto: por más tiempo que se deje, no se extrae más. '
     'Al renovar el solvente con solvente puro se restablece la diferencia de composición entre las fases, que es la fuerza impulsora, y empieza una extracción nueva hasta un nuevo equilibrio. '
     'Repitiendo sucesivamente se llega a agotar la extracción de ese principio activo.')
it('mc', T['fac'], 'Sobre la temperatura en la extracción:',
   o=['La aumenta porque aumenta la solubilidad, pero puede degradar estructuras químicas; raíces y cortezas resisten más que hojas o flores',
      'Siempre conviene la máxima posible', 'No influye', 'Solo importa en la extracción mecánica'],
   c=0, a='Favorece la extracción pero puede degradar')
it('mc', T['fac'], '¿Por qué los extractos acuosos deben usarse de inmediato?',
   o=['Porque tienen estabilidad poco duradera y son fácilmente atacados por hongos y microorganismos',
      'Porque precipitan', 'Porque pierden color', 'Porque se evaporan'],
   c=0, a='Por su baja estabilidad microbiológica',
   w='Los extractos con solventes orgánicos son generalmente más estables.')
it('prob', T['fac'], 'Una droga vegetal con heterósidos se recolecta y se guarda sin desecar correctamente. Al analizarla meses después aparecen muchos aglucones libres. ¿Qué pasó y qué consecuencia tiene?',
   pi='Pensá dónde están las enzimas respecto de los heterósidos y qué ocurre al romperse el tejido.',
   d=['Droga con heterósidos', 'Desecación insuficiente', 'Almacenamiento prolongado'],
   s=[{'t': 'Qué se rompió', 'e': 'Al recolectar se rompen tejidos y las glicosidasas, que estaban en células vecinas, entran en contacto con los heterósidos.',
       'r': 'Se desencadenan reacciones autolíticas'},
      {'t': 'Por qué no se frenó', 'e': 'La desecación inmediata y rápida inhibe esas enzimas; si fue insuficiente, siguen activas.',
       'r': 'Hidrólisis parcial o total de los heterósidos'},
      {'t': 'Qué se extrae después', 'e': 'Los aglucones liberados se extraen y se aíslan como si fueran constituyentes originales.',
       'r': 'Se informa una composición química que la planta no tenía'}],
   a='Las glicosidasas del propio vegetal hidrolizaron los heterósidos durante el almacenamiento, porque la desecación fue insuficiente para inhibirlas. '
     'La consecuencia es un dato erróneo de la composición química de la planta: se informan aglucones libres que en la droga íntegra estaban glicosidados. '
     'La prevención es simple: desecación inmediata y rápida del material vegetal fresco.')

json.dump(d, open(f'site/data/{K}.json', 'w'), ensure_ascii=False)
b = json.load(open('site/bank.json'))
for m in b['materias']:
    if m['key'] == K: m['n'] = len(items); m['nt'] = len(d['teoria'])
json.dump(b, open('site/bank.json', 'w'), ensure_ascii=False)
print(len(items), 'items ·', len(d['teoria']), 'temas')
