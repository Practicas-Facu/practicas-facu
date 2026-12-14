# -*- coding: utf-8 -*-
# Farmacognosia: temas nuevos del «RESUMEN FARMACOGNOSIA 2026 - Carolina Laws» (107 pág. manuscritas,
# leídas como imágenes). Se omiten a propósito los pasos de procesamiento de cocaína que trae el resumen.
import json
K = 'fgn'
d = json.load(open(f'site/data/{K}.json'))
SR = 'Resumen de Farmacognosia 2026 de Carolina Laws (apunte de compañera), carpeta 26.Farmacognocia'
OJ = 'Pregunta de práctica armada con el resumen de la compañera: no es una consigna de la cátedra.'
SAP, ANT, ALC, MAR, CAR, DUI = ('Saponinas', 'Heterósidos antraquinónicos y reacción de Bontrager',
  'Alcaloides', 'Marcha fitoquímica: esquemas de separación', 'Heterósidos cardiotónicos',
  'Drogas de uso indebido')
items = []
def add(k, t, q, a, **kw):
    o = {'id': f'fgn-cl{len(items)+1:03d}', 'm': K, 'k': k, 't': t, 'q': q, 'a': a, 'src': SR, 'ojo': OJ}
    o.update(kw); o['t0'] = t; items.append(o)
def mc(t, q, ops, c, x, **kw): add('mc', t, q, ops[c], o=ops, c=c, x=x, **kw)
def vf(t, q, c, x, **kw): add('vf', t, q, ('Verdadero. ' if c else 'Falso. ') + x, c=c, **kw)

mc(SAP, '¿Por qué las saponinas interfieren en la marcha de extracción?', [
  'Porque precipitan los alcaloides', 'Porque son tensioactivas y arrastran compuestos no solubles en agua',
  'Porque hidrolizan los heterósidos', 'Porque colorean la fase acuosa'], 1,
  'La saponina es un heterósido con azúcar, soluble en agua, y actúa como molécula anfipática. Esa actividad tensioactiva permite la salida de otros componentes que no son solubles en agua, y por eso en la fase acuosa pueden aparecer lípidos que no deberían estar ahí.')
add('open', SAP, 'Diferenciá sapogenina de saponina, y decí en qué solventes es soluble cada una.',
  'La sapogenina es el aglucón, no tiene azúcares y es un lípido: soluble en hexano y benceno. Cuando se le une un azúcar en el carbono 3 pasa de aglucón a saponina, y esa saponina, al ser heterósido con azúcar, es soluble en agua.')
mc(SAP, 'Reacción de Liebermann-Burchard: ¿qué color da cada tipo de saponina?', [
  'Esteroide rosa, triterpénica azul-verde', 'Esteroide azul-verde, triterpénica rosa',
  'Ambas rojo', 'Ambas naranja'], 1,
  'Mismo criterio que para los aglucones: el núcleo esteroide da positivo azul-verde y el triterpeno, rosa. El aglucón sapogenina en cambio no tiene reacción de caracterización propia.')
vf(SAP, 'La saponina triterpénica presenta dobles enlaces y ciclos en su estructura.', True,
  'Es lo que le da carácter anfipático junto con el azúcar.')

add('open', ANT, '¿Por qué la antraquinona libre es el único compuesto que cambia su solubilidad con el pH?',
  'Porque es una estructura fenólica de baja polaridad que se comporta como ácido: puede liberar un H+. Tal como está es soluble en hexano y benceno, pero al agregarle una base (HO-) forma el fenato, que es soluble en agua. Ese cambio de solubilidad por pH es la base de toda la reacción de Bontrager.')
mc(ANT, 'En la clasificación de los heterósidos antraquinónicos, un C-heterósido es aquel en el que:', [
  'El azúcar se une a un oxígeno', 'El azúcar se une directamente a un carbono',
  'Hay dos azúcares unidos entre sí', 'No hay azúcar'], 1,
  'En los O-heterósidos el azúcar se une a un oxígeno; en los C-heterósidos, como la barbaloína, se une a un carbono; y los cascarósidos tienen un azúcar unido a un carbono y otro a un oxígeno. Los cascarósidos son los más solubles en agua y, por ser moléculas solubles tanto en medio ácido como básico, no cambian su solubilidad con el pH.')
add('open', ANT, 'Explicá la reacción de Bontrager directa: qué informa y cómo se hace.',
  'Informa presencia de antraquinonas libres. Se parte de la droga vegetal, se extrae con benceno y se filtra. Se usa benceno justamente porque las saponinas no interfieren, ya que no estamos usando agua. El extracto bencénico queda incoloro: ahí están la antraquinona libre y el heterósido antraquinónico, que queda en el marco. Al agregar NaOH, la antraquinona libre forma el fenato y pasa a la fase acuosa alcalina, que da positivo color rojo.')
add('open', ANT, '¿Cuándo se hace la Bontrager indirecta y en qué se diferencia de la directa?',
  'Solo sirve si la Bontrager directa dio negativo, es decir si no hay antraquinonas libres. Entonces hay que liberarlas de los heterósidos, y para eso se hace una hidrólisis previa del material a analizar: se rompen los enlaces covalentes con NaOH a reflujo durante dos horas. Se filtra y se obtiene un extracto acuoso alcalino con los fenatos de las antraquinonas liberadas más los azúcares. Se agrega HCl, que desolubiliza los fenatos, se extrae con benceno y se decanta: la fase orgánica bencénica lleva las antraquinonas liberadas y la fase acuosa ácida, los azúcares. Al agregar NaOH a la fase bencénica se forma de nuevo el fenato, rojo positivo. Informa presencia de antraquinonas liberadas por heterósidos antraquinónicos.')
vf(ANT, 'En la Bontrager indirecta se agrega HCl para que los fenatos queden desolubilizados y puedan pasar al benceno.', True,
  'Si no se acidifica, los fenatos siguen en la fase acuosa y no se extraen con el solvente orgánico.')

add('open', ALC, '¿Qué define a un alcaloide y por qué su solubilidad cambia con el pH?',
  'Son compuestos básicos de mediana polaridad que poseen un nitrógeno heterocíclico. En la planta están como bases libres o como sales de ácidos débiles. Esa basicidad del nitrógeno les da la capacidad de formar sales: como base libre son solubles en cloroformo e insolubles en agua, pero al agregarles HCl se transforman en clorhidrato de alcaloide, soluble en agua ácida, y la reacción es reversible. '
  'A diferencia de los heterósidos, no tienen un grupo que los englobe. Son los que más actividad tienen en el sistema nervioso central y autónomo, y actúan en dosis muy bajas.')
mc(ALC, 'En la marcha fitoquímica, si la droga vegetal contiene un alcaloide:', [
  'Se extrae al final, después de los heterósidos', 'Se extrae primero, antes que los demás compuestos',
  'Se extrae junto con las saponinas', 'No se extrae, queda en el marco'], 1,
  'Siempre se separa primero a los alcaloides del resto de los compuestos; si no, interfieren en toda la marcha.')
mc(ALC, 'Reacciones de caracterización de alcaloides: ¿qué informa cada una?', [
  'Dragendorff naranja (bases libres) y Mayer blanco', 'Dragendorff blanco y Mayer naranja',
  'Shinoda rojo y Bontrager rojo', 'Liebermann-Burchard azul y Keller-Kiliani'], 0,
  'Dragendorff da caracterización naranja y confirma presencia de alcaloides como bases libres; Mayer da precipitado blanco y confirma presencia de alcaloides.')
add('open', ALC, 'Describí el método de extracción de alcaloides partiendo de la droga vegetal en polvo seco.',
  'Se extrae con metanol y se filtra; el marco se descarta. El extracto metanólico se lleva a seco, porque hay que deshacerse de todo el metanol, que es miscible con los demás solventes. En el residuo quedan los alcaloides como bases libres o como sales de ácidos débiles. '
  'Se agrega HCl y se filtra: el HCl pasa los alcaloides de bases y de sales de ácidos débiles a clorhidrato de alcaloide, soluble en agua ácida. La fase acuosa ácida soluble lleva todos los alcaloides como clorhidrato, y queda insoluble la sal del ácido fuerte. Sobre esa fase se hacen Dragendorff y Mayer.')
add('open', ALC, 'En la extracción de alcaloides, ¿para qué se usa NH3 y para qué el Cl3CH?',
  'El NH3 alcaliniza y pasa los alcaloides de clorhidrato a bases libres neutras; el Cl3CH los solubiliza como bases libres y permite separarlos en la fase clorofórmica. El par HCl/NH3 permite ir y volver entre las dos formas tantas veces como la marcha lo necesite, porque la reacción es reversible.')

add('open', MAR, '¿Cuál es el orden de solventes de la marcha y por qué siempre se arranca del menos polar?',
  'El orden del menos polar al más polar es: hexano, benceno, cloroformo, acetato de etilo, metanol y agua. Siempre se extrae del solvente menos polar al más polar, porque así cada solvente arrastra solo lo que le es afín y se van separando los grupos de a uno. '
  'El metanol es el solvente universal: no es selectivo. El extracto metanólico es el extracto crudo y presenta toda la composición química de la droga vegetal, por eso se usa como punto de partida y después se lleva a seco.')
add('prob', MAR, 'De una droga vegetal hay que separar: (A) esteroides, (B) saponinas y (C) heterósidos cardiotónicos. Armá la marcha.',
  'Se extrae con metanol, se filtra, se descarta el marco y se lleva a seco el extracto metanólico crudo, que contiene A, B y C. '
  'Sobre el residuo se agrega hexano y se filtra: lo soluble es la fase hexánica con los esteroides, que se caracterizan con Liebermann-Burchard, positivo azul-verde. Lo insoluble son los heterósidos cardiotónicos y las saponinas. '
  'Sobre el insoluble se agrega Cl3CH y se filtra: la fase clorofórmica lleva los heterósidos cardiotónicos, y las saponinas quedan insolubles. '
  'Sobre esas saponinas se agrega agua y se filtra: la fase acuosa soluble lleva la saponina. El orden queda hexano 1.º, Cl3CH 2.º y agua 3.º.',
  pi='Ordená los solventes del menos polar al más polar y fijate qué grupo arrastra cada uno.',
  s=[{'t': 'Extracto crudo', 'e': 'Metanol y filtro; se lleva a seco.', 'r': 'Residuo con A, B y C'},
     {'t': 'Hexano', 'e': 'Lo menos polar primero.', 'r': 'Soluble: esteroides (Liebermann-Burchard azul-verde)'},
     {'t': 'Cl3CH', 'e': 'Sobre el insoluble anterior.', 'r': 'Soluble: heterósidos cardiotónicos'},
     {'t': 'Agua', 'e': 'Último, el más polar.', 'r': 'Soluble: saponina'}])
add('prob', MAR, 'Separar (A) heterósidos flavonoides, (B) heterósidos antraquinónicos y (C) alcaloides.',
  'Metanol, filtro, se lleva a seco. Sobre el residuo se agrega HCl y se filtra: la fase soluble ácida lleva los cascarósidos y todos los alcaloides como clorhidrato de alcaloide; lo insoluble son los heterósidos flavonoides. '
  'Al insoluble se le agrega acetato de etilo y se filtra: la fase de acetato de etilo lleva los heterósidos flavonoides, que se caracterizan con Shinoda, positivo rojo. '
  'A la fase soluble ácida se le agrega NH3, después Cl3CH y se decanta: la fase clorofórmica lleva todos los alcaloides como bases libres, que se caracterizan con Mayer, y la fase acuosa alcalina lleva los heterósidos antraquinónicos, que se caracterizan con Bontrager indirecta.',
  pi='Los alcaloides se separan primero aprovechando el cambio de solubilidad con el pH.',
  s=[{'t': 'Extracto crudo', 'e': 'Metanol, filtro, a seco.', 'r': 'Residuo con A, B y C'},
     {'t': 'HCl', 'e': 'Pasa los alcaloides a clorhidrato.', 'r': 'Soluble: alcaloides + cascarósidos · Insoluble: flavonoides'},
     {'t': 'Acetato de etilo', 'e': 'Sobre el insoluble.', 'r': 'Het. flavonoides, Shinoda rojo'},
     {'t': 'NH3 + Cl3CH', 'e': 'Sobre la fase ácida; se decanta.', 'r': 'Cl3CH: alcaloides (Mayer) · Acuosa OH-: antraquinónicos (Bontrager indirecta)'}])
mc(MAR, 'En la marcha fitoquímica se agrega NaOH al extracto metanólico antes de seguir. ¿Para qué?', [
  'Para hidrolizar los heterósidos', 'Para evitar la interferencia de las saponinas por su capacidad tensioactiva',
  'Para formar los fenatos', 'Para precipitar los azúcares'], 1,
  'Es el paso que se agrega cuando se parte del neutro: evita que las saponinas arrastren a la fase acuosa compuestos que no deberían estar ahí.')

mc(CAR, 'El heterósido cardiotónico es el único heterósido que, a pesar de tener azúcares, es soluble en:', [
  'Hexano', 'Benceno', 'Cloroformo', 'Agua únicamente'], 2,
  'Debe presentar estructura ciclopentanoperhidrofenantreno. Es soluble en cloroformo, y también en agua por la presencia de saponinas.')
add('open', CAR, '¿Qué informa cada reacción de caracterización del heterósido cardiotónico?',
  'Liebermann-Burchard informa el grupo esteroide, positivo azul a verde. Keller-Kiliani informa los desoxiazúcares. Kedde informa el anillo lactónico α,β-insaturado. '
  'En la estructura, R1 es el desoxiazúcar, que puede ser otro azúcar, y R2 el anillo lactónico, hexagonal o pentagonal, con unión cis entre los ciclos C y D y un OH en el C14.')

add('open', DUI, 'Caracterizá las principales clases de sustancias psicoactivas de origen vegetal y sus efectos.',
  'Estimulantes: actúan sobre la dopamina; anfetaminas, cocaína, éxtasis y nicotina. Producen estimulación y excitación, aumento de la energía y de la concentración, disminución del apetito y aumento del ritmo cardíaco. '
  'Depresivos: alcohol, ansiolíticos e inhalantes. Dan relajación, desinhibición, disminución motora y de la memoria y la cognición, y ansiólisis. '
  'Opioides: morfina y codeína. Euforia, analgesia y sedación, que es su acción farmacológica propia. '
  'Alucinógenos: LSD, fenciclidina (PCP) y ketamina. Alucinaciones, conciencia sensorial incrementada y déficit motor y cognitivo. '
  'Cannabinoides: delta-9-THC de Cannabis sativa, que afecta la memoria y lo cognitivo.')
mc(DUI, 'Los opiáceos son alcaloides naturales que se encuentran en:', [
  'Las hojas de Erythroxylum coca', 'El látex exudado de los frutos de Papaver somniferum',
  'Las semillas de Cannabis sativa', 'La corteza de Cinchona'], 1,
  'Son morfina, codeína, papaverina y noscapina. «Opioide» en cambio es el término para cualquier sustancia endógena o exógena con efecto análogo al de la morfina.')
add('open', DUI, '¿Qué receptores opioides hay y qué media cada uno?',
  'Mu: morfina. Analgesia supraespinal, depresión respiratoria, bradicardia, miosis, euforia, sedación, disminución de la motilidad intestinal e hipotermia; son los efectos agonistas típicos. '
  'Kappa: analgesia espinal, miosis, sedación y depresión de reflejos flexores. '
  'Delta. '
  'La morfina se une a estos receptores reemplazando a las endorfinas, que disminuyen paulatinamente con el uso crónico de estas drogas.')
add('open', DUI, 'Explicá por qué aparece el síndrome de abstinencia a los opiáceos y cuáles son sus signos.',
  'Cuando una endorfina exógena como la morfina se instala en los receptores opioides internos, provoca un engaño cerebral: el sitio donde se sintetizan las endorfinas recibe el mensaje de detener la producción. Cuando esto se suspende y al mismo tiempo se retira la morfina, el sistema enfrenta una carencia repentina del neurotransmisor. Los centros de producción no pueden activarse con la rapidez necesaria para enfrentar el déficit, y entonces aparece el síndrome de abstinencia. '
  'Signos: calambres abdominales, diarrea y vómitos; agitación, taquicardia, hipertensión y mialgias; goteo nasal, lagrimeo y bostezos; insomnio, pupilas dilatadas, anorexia y fiebre; sudoración excesiva; ansiedad y espasmos musculares; movimientos en forma de patadas; ansia de consumo; y picazón en la piel con escalofríos. '
  'Entre las 8 y 12 horas del último consumo aparecen lagrimeo, bostezos, ansiedad, fiebre, sudoración, calambres musculares y estomacales, diarrea y escalofríos.')
add('open', DUI, 'Diferenciá dependencia psíquica de dependencia física en los opiáceos.',
  'Dependencia psíquica: los opiáceos estimulan el sistema de recompensa del cerebro, mediado por la liberación de dopamina. Ese sistema es el responsable de los efectos placenteros de la heroína, la morfina y la codeína, y de su poder adictivo. '
  'Dependencia física: otros sistemas de neurotransmisores, como los relacionados con las endorfinas, son los responsables del efecto de tolerancia, de la dependencia y del síndrome de abstinencia por el retiro abrupto de la droga.')
mc(DUI, 'La acción farmacológica de la cocaína es:', [
  'Anestésico local, vasoconstrictor periférico y estimulante',
  'Analgésico, sedante y miótico', 'Alucinógeno y depresor respiratorio',
  'Antiinflamatorio y antipirético'], 0, '')
add('open', DUI, 'Mencioná las formas legales de consumo de hoja de coca y su acción.',
  'Chacchado, que es la forma popular; mate de coca, una infusión de hojas frescas o secas, en bolsitas filtrantes pesadas y homogeneizadas que contienen aproximadamente 1 gramo de hoja de coca molida y natural; y harina de coca, polvo de droga vegetal que se usa amasado y en repostería, rica en nutrientes. '
  'Se le atribuye acción antiflatulenta y digestiva, antiséptica y analgésica, estimula la función respiratoria, recupera fuerza y energía vital, regula el nivel de carbohidratos y el metabolismo, y alivia los síntomas de artritis y fiebre reumática. '
  'En Bolivia el consumo es regional y folklórico, en las yungas de la cordillera de los Andes, donde las hojas tienen menos contenido de cocaína y son menos amargas; en Chapare son más amargas y con más contenido, y muchas veces se desvía al uso ilícito. La legislación boliviana reconoce como legales 12.000 hectáreas de las zonas de yungas, cultivadas desde la época de los incas para usos tradicionales. En Perú, ENACO es la empresa nacional de la coca y la comercializa de forma única y monopólica, solo si el productor está empadronado.')
add('open', DUI, '¿Cómo se obtienen productos legales e ilegales a partir de la adormidera?',
  'De las cápsulas de adormidera salen dos caminos. El ilegal parte de las cápsulas verdes, de las que se obtiene el opio y de ahí la morfina, y por semisíntesis, la heroína. El legal parte de las cápsulas maduras, la paja de adormidera, de la que se extraen morfina, codeína, papaverina y noscapina para uso en la industria farmacéutica. '
  'El cultivo ilícito se concentra en el triángulo de oro del sudeste asiático, Tailandia, Myanmar y Laos, y se extendió a otros países como Colombia; hoy el principal mercado del opio y la heroína está en Afganistán. Existe la Junta Internacional de Estupefacientes (JIFE), y la heroína está en la lista IV de estupefacientes.')
for i in items: assert i['t'] in (SAP, ANT, ALC, MAR, CAR, DUI)
T = [
 {'t': SAP, 'tit': 'Tensioactivos de la marcha', 'src': SR, 'p': [
   'Las saponinas son tensioactivos que se encuentran en todas las drogas vegetales e interfieren en la salida de otros compuestos. Esa es la razón por la que aparecen una y otra vez en los esquemas de separación.',
   'El aglucón se llama sapogenina: no posee azúcares, es un lípido y es soluble en hexano y benceno. Cuando en el carbono 3 se une un azúcar, pasa de aglucón a saponina, y la saponina, al ser heterósido con azúcar, es soluble en agua.',
   'Saponina esteroide: aglucón esteroide, lípido, soluble en hexano y benceno. Reacción de Liebermann-Burchard positiva azul-verde, con el lípido particular ciclopentano.',
   'Saponina triterpénica: actúa como molécula anfipática, con características tensoactivas; permite la salida de otros componentes no solubles en agua. Presenta dobles enlaces y ciclos. Liebermann-Burchard positiva rosa.',
   'El aglucón sapogenina, en cambio, no tiene reacción de caracterización propia.']},
 {'t': ANT, 'tit': 'El único grupo que cambia de solubilidad con el pH', 'src': SR, 'p': [
   'La antraquinona libre, que es el aglucón, es una estructura fenólica de baja polaridad que se comporta como ácido porque puede liberar un H+. Es soluble en hexano y benceno, y al agregarle una base forma el fenato, soluble en agua. Es el único compuesto que cambia su solubilidad con el pH; el otro grupo que lo hace son los alcaloides.',
   'Los heterósidos antraquinónicos se clasifican por cómo se une el azúcar: O-heterósidos, el azúcar se une a un oxígeno; C-heterósidos, como la barbaloína, el azúcar se une a un carbono; y cascarósidos, con un azúcar unido a un carbono y otro a un oxígeno. Los cascarósidos son los más solubles en agua y no cambian su solubilidad con el pH, porque son solubles tanto en medio ácido como básico. La aloína se extrae con acetato de etilo.',
   'Bontrager planteó dos reacciones. Directa: informa antraquinonas libres, que tienen afinidad con el benceno. Se extrae la droga vegetal con benceno y se filtra; se usa benceno porque así las saponinas no interfieren, al no haber agua. El extracto bencénico queda incoloro; el heterósido antraquinónico queda en el marco. Al agregar NaOH se forma el fenato, que pasa a la fase acuosa alcalina: rojo positivo.',
   'Indirecta: solo sirve si la directa dio negativo, es decir si no hay antraquinonas libres. Requiere hidrólisis previa del material, con NaOH a reflujo durante dos horas, que rompe los enlaces covalentes. Se filtra y se obtiene el extracto acuoso alcalino con los fenatos de las antraquinonas liberadas más azúcares. Se agrega HCl para desolubilizar los fenatos, después benceno, y se decanta: la fase orgánica bencénica lleva las antraquinonas liberadas y la fase acuosa ácida, los azúcares. Al agregar NaOH a la bencénica, rojo positivo. Informa antraquinonas liberadas por heterósidos antraquinónicos.']},
 {'t': ALC, 'tit': 'Bases nitrogenadas y juego de pH', 'src': SR, 'p': [
   'Son compuestos básicos de mediana polaridad con un nitrógeno heterocíclico. Para saber si algo es alcaloide hay que buscar ese nitrógeno heterocíclico, presente en la planta como base libre. Son los que más actividad tienen en el sistema nervioso central y autónomo y actúan en dosis muy bajas. A diferencia de los heterósidos, no tienen un grupo que los englobe.',
   'Como bases libres son solubles en cloroformo e insolubles en agua. Al agregar HCl se transforman en sal ácida fuerte, el clorhidrato de alcaloide, soluble en agua ácida, y la reacción es reversible. En la naturaleza están como base libre o como sal de ácido débil; el HCl los lleva a clorhidrato en ambos casos, y el NH3 o el NaOH los devuelve a base libre.',
   'Método de extracción: droga vegetal en polvo seco, metanol y filtro; se descarta el marco. El extracto metanólico se lleva a seco para deshacerse del metanol, que es miscible con los demás solventes. En el residuo quedan los alcaloides como base libre o como sales de ácidos débiles. Se agrega HCl y se filtra: la fase acuosa ácida soluble lleva todos los alcaloides como clorhidrato de alcaloide, y queda insoluble la sal del ácido fuerte.',
   'Caracterización: Dragendorff, naranja, presencia de alcaloides como bases libres; Mayer, blanco, presencia de alcaloides.',
   'Regla práctica: si en una droga vegetal hay un alcaloide, hay que extraerlo primero, antes que los demás compuestos. Es el primer grupo fitoquímico que se separa en cualquier marcha.']},
 {'t': MAR, 'tit': 'Cómo armar la separación de un parcial', 'src': SR, 'p': [
   'El orden de solventes, del menos polar al más polar, es: hexano, benceno, cloroformo, acetato de etilo, metanol y agua. Siempre se extrae del menos polar al más polar, para que cada solvente arrastre solo lo que le es afín.',
   'El hexano es afín a los lípidos; el agua, a los azúcares; el metanol es el solvente universal y no es selectivo, por eso el extracto metanólico es el extracto crudo y presenta toda la composición química de la droga vegetal. Después se lleva a seco y se trabaja sobre el residuo.',
   'Vocabulario fijo de los esquemas: marco es la fase sólida, la droga vegetal ya extraída con un solvente; extracto crudo es la nueva fase líquida con los componentes de la droga; refinado es el remanente líquido de una extracción líquido-líquido; y residuo es el extracto seco que se obtiene al evaporar el solvente de extracción.',
   'Resumen de solubilidades y reacciones: monosacáridos, agua, Tollens. Desoxiazúcares, agua, Keller-Kiliani. Aglucón esteroide lípido, hexano-benceno, Liebermann-Burchard azul-verde. Aglucón triterpénico lípido, hexano-benceno, Liebermann-Burchard rosa. Saponina esteroide y triterpénica, agua, Liebermann-Burchard azul-verde y rosa respectivamente. Aglucón sapogenina, hexano-benceno, sin reacción. Heterósidos flavonoides glicosilados, éter etílico o acetato de etilo, Shinoda rojo. Aglucón flavonoide metoxilado, benceno, Shinoda rojo. Aglucón flavonoide hidroxilado, Cl3CH, Shinoda rojo. Heterósidos cardiotónicos, Cl3CH, Liebermann-Burchard y Keller-Kiliani y Kedde. Heterósidos antraquinónicos cascarósidos y aloínas, Bontrager indirecta. Antraquinonas libres, benceno más NaOH, Bontrager directa. Bases de alcaloides, Cl3CH, y clorhidratos de alcaloides, agua ácida, ambos con Dragendorff o Mayer.',
   'Las dos palancas de toda marcha son el cambio de solvente, que separa por afinidad, y el cambio de pH, que separa a los dos únicos grupos que responden a él: antraquinonas libres, que forman fenatos con HO-, y alcaloides, que pasan a clorhidrato con HCl.']},
 {'t': CAR, 'tit': 'El heterósido soluble en cloroformo', 'src': SR, 'p': [
   'El heterósido cardiotónico es aglucón más azúcares y debe presentar estructura ciclopentanoperhidrofenantreno. Es el único heterósido que, a pesar de tener azúcares, es soluble en cloroformo; también lo es en agua por la presencia de saponinas.',
   'En su estructura, R1 es el desoxiazúcar, que puede ser otro azúcar, y R2 el anillo lactónico, hexagonal o pentagonal. La unión entre los ciclos C y D es cis, y hay un OH en el C14.',
   'Caracterización: Liebermann-Burchard para el grupo esteroide, positivo azul a verde; Keller-Kiliani para los desoxiazúcares; y Kedde para el anillo lactónico α,β-insaturado.',
   'Los desoxiazúcares que acompañan a los cardiotónicos son moléculas polihidroxiladas, generalmente se quedan en el marco y son solubles en solventes apolares como benceno, cloroformo y hexano.']},
 {'t': DUI, 'tit': 'Drogas de abuso de origen vegetal', 'src': SR, 'p': [
   'Clases de sustancias psicoactivas y sus efectos. Estimulantes, que actúan sobre la dopamina (anfetaminas, cocaína, éxtasis, nicotina): estimulación y excitación, aumento de energía y concentración, disminución del apetito, aumento del ritmo cardíaco. Depresivos (alcohol, ansiolíticos, inhalantes): relajación, desinhibición, disminución motora, de la memoria y la cognición, ansiólisis. Opioides (morfina, codeína): euforia, analgesia y sedación. Alucinógenos (LSD, fenciclidina, ketamina): alucinaciones, conciencia sensorial incrementada, déficit motor y cognitivo. Cannabinoides (delta-9-THC de Cannabis sativa): afecta la memoria y lo cognitivo.',
   'Opiáceos son los alcaloides naturales del látex exudado de los frutos de Papaver somniferum: morfina, codeína, papaverina y noscapina. Opioide es el término más amplio para toda sustancia endógena o exógena con efecto análogo al de la morfina.',
   'Uso analgésico: la respuesta farmacológica al dolor y los efectos no analgésicos ocurren en forma simultánea, y pueden aparecer efectos secundarios como depresión respiratoria, dependencia o tolerancia.',
   'Receptores. Mu: morfina, analgesia supraespinal, depresión respiratoria, bradicardia, miosis, euforia, sedación, menor motilidad intestinal, hipotermia. Kappa: analgesia espinal, miosis, sedación, depresión de reflejos flexores. Delta. La morfina se une a estos receptores reemplazando a las endorfinas, que disminuyen paulatinamente con el uso crónico.',
   'Abstinencia: la endorfina exógena instalada en los receptores produce un engaño cerebral y el sitio de síntesis de endorfinas recibe el mensaje de detener la producción. Al retirar la droga el sistema enfrenta una carencia repentina del neurotransmisor que los centros de producción no alcanzan a compensar. Signos: calambres abdominales, diarrea y vómitos; agitación, taquicardia, hipertensión, mialgias; goteo nasal, lagrimeo, bostezos; insomnio, midriasis, anorexia, fiebre; sudoración excesiva; ansiedad y espasmos musculares; ansia de consumo; picazón y escalofríos. Entre las 8 y 12 horas del último consumo ya aparecen lagrimeo, bostezos, ansiedad, fiebre y sudoración.',
   'Dependencia psíquica: los opiáceos estimulan el sistema de recompensa, mediado por liberación de dopamina, responsable de los efectos placenteros y del poder adictivo. Dependencia física: otros sistemas, como los relacionados con las endorfinas, son responsables de la tolerancia, la dependencia y el síndrome de abstinencia por retiro abrupto.',
   'Cocaína: su acción farmacológica es anestésico local, vasoconstrictor periférico y estimulante. Formas legales de consumo de la hoja: chacchado, mate de coca en bolsitas filtrantes con alrededor de 1 gramo de hoja molida, y harina de coca para amasado y repostería. Se le atribuye acción antiflatulenta y digestiva, antiséptica y analgésica, estimulante de la función respiratoria, y alivio de síntomas de artritis y fiebre reumática. En Bolivia la legislación reconoce como legales 12.000 hectáreas en las yungas, cultivadas desde la época de los incas; las hojas de yungas tienen menos cocaína y son menos amargas que las de Chapare. En Perú, ENACO comercializa la hoja de forma monopólica y solo a productores empadronados.',
   'Adormidera: de las cápsulas verdes salen el opio, la morfina y, por semisíntesis, la heroína, por vía ilegal; de las cápsulas maduras, la paja de adormidera, se extraen morfina, codeína, papaverina y noscapina para la industria farmacéutica, por vía legal. El cultivo ilícito se concentró en el triángulo de oro del sudeste asiático y hoy el principal mercado está en Afganistán. La Junta Internacional de Estupefacientes (JIFE) controla la materia y la heroína está en la lista IV de estupefacientes.']},
]
d['items'].extend(items); d['teoria'].extend(T)
json.dump(d, open(f'site/data/{K}.json', 'w'), ensure_ascii=False)
b = json.load(open('site/bank.json'))
for m in b['materias']:
    if m['key'] == K: m['n'] = len(d['items']); m['nt'] = len(d['teoria'])
json.dump(b, open('site/bank.json', 'w'), ensure_ascii=False)
ids = [i['id'] for i in d['items']]; assert len(ids) == len(set(ids))
tt = {t['t'] for t in d['teoria']}; assert all(i['t'] in tt for i in d['items'])
for i in d['items']:
    if i['k'] == 'mc': assert 0 <= i['c'] < len(i['o'])
print(len(d['items']), 'preguntas ·', len(d['teoria']), 'temas')
