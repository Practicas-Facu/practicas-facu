# -*- coding: utf-8 -*-
# Materia nueva: Anatomía (plan 8, 1.er año).
# Fuente: carpeta compartida «Anatomia» (anatomiauk@gmail.com, cursada 2020), subcarpeta
# «parciales - siempre revisar las rtas»: recopilaciones de preguntas del 1.er y 2.º parcial.
# Teoría redactada por Claude a partir de los temas que cubren esas preguntas.
import json
K = 'anat'
SR1 = 'Recopilación de preguntas del 1.er parcial de Anatomía (alumnos, 2020), carpeta compartida «Anatomia»'
SR2 = 'Recopilación corregida de preguntas del 2.º parcial de Anatomía (alumnos, 25/06/2020), carpeta compartida «Anatomia»'
OJ1 = 'Pregunta real de parcial recopilada por alumnos. El archivo no trae las respuestas marcadas: la resolución es nuestra.'
OJ2 = 'Pregunta real de parcial. La respuesta es la que marcaron los alumnos en la recopilación corregida, revisada por Claude; no es una clave oficial de la cátedra.'
OJ2C = 'Pregunta real de parcial. En la recopilación de los alumnos la marca era dudosa o no coincidía con la anatomía: acá va la respuesta revisada por Claude.'
OS, CO, VA, RE, DI, UR, GE, SNC, SNP, EN = ('Osteología y artrología', 'Corazón', 'Grandes vasos y circulación', 'Aparato respiratorio y mediastino',
    'Aparato digestivo y peritoneo', 'Aparato urinario', 'Aparatos genitales', 'Sistema nervioso central', 'Médula, vías y sistema nervioso autónomo', 'Sistema endocrino')
items = []
def q(t, src, ojo, k, enun, ops, c, x=''):
    o = {'id': f'an-{len(items)+1:03d}', 'm': K, 'k': k, 't': t, 'q': enun, 'o': ops, 'c': c, 'src': src, 'ojo': ojo}
    o['a'] = ops[c] if k == 'mc' else '; '.join(ops[i] for i in c)
    if x: o['x'] = x
    o['t0'] = t; items.append(o)
def p1(t, enun, ops, c, x=''): q(t, SR1, OJ1, 'ms' if isinstance(c, list) else 'mc', enun, ops, c, x)
def p2(t, enun, ops, c, x='', corr=False): q(t, SR2, OJ2C if corr else OJ2, 'ms' if isinstance(c, list) else 'mc', enun, ops, c, x)

# ===== 1.er parcial =====
p1(OS, '¿Cuál de estos huesos no pertenece al cráneo?', ['Esfenoides', 'Unguis', 'Etmoides', 'Frontal', 'Parietal'], 1, 'El unguis o lagrimal es un hueso de la cara. Los del cráneo son ocho: frontal, etmoides, esfenoides, occipital, y los parietales y temporales, pares.')
p1(OS, 'Indique cuál de estos huesos no es de la cara.', ['Malar', 'Maxilar', 'Temporal', 'Cornete inferior', 'Mandíbula'], 2, 'El temporal forma parte del cráneo.')
p1(OS, '¿Cuál de los siguientes huesos NO corresponde al cráneo?', ['Hioides', 'Frontal', 'Esfenoides', 'Etmoides', 'Occipital'], 0, 'El hioides está en el cuello, suspendido por músculos y ligamentos, sin articularse con otro hueso.')
p1(OS, 'El número de vértebras cervicales es:', ['8', '12', '5', '10', '7'], 4, 'Siete cervicales, doce dorsales, cinco lumbares, más sacro y cóccix. Ojo con no confundirlo con los ocho nervios raquídeos cervicales.')
p1(OS, 'La articulación del hombro es una:', ['Anfiartrosis', 'Sinartrosis', 'Enartrosis', 'Esquindilesis', 'Trocleartrosis'], 2, 'Es una diartrosis de tipo enartrosis: una superficie esférica, la cabeza del húmero, en una cavidad, la glenoidea, con movimiento en los tres ejes.')
p1(OS, 'Con respecto a la articulación escápulo-humeral:', ['Es una sinartrosis', 'Está entre la cavidad glenoidea del omóplato y la cabeza del húmero',
    'Está entre la cavidad cotiloidea del omóplato y la cabeza del húmero', 'Es una enartrosis', 'A y B son correctas', 'B y D son correctas'], 5,
    'La cavidad cotiloidea es la de la cadera, en el coxal.')
p1(OS, 'Indique cuál de los siguientes tipos de articulación NO es una diartrosis.', ['Enartrosis', 'Por encaje recíproco', 'Sinartrosis', 'Artrodia', 'Trocleartrosis'], 2,
    'Las sinartrosis son articulaciones fijas, como las suturas del cráneo. Las demás son variantes de diartrosis, las articulaciones móviles.')
p1(OS, 'Indique cuál de las siguientes articulaciones NO pertenece al tórax.', ['Condroesternal', 'Costocondral', 'Costovertebral', 'Esternoclavicular', 'Costotransversa'], 3,
    'La esternoclavicular une el miembro superior al tronco: forma parte de la cintura escapular.')
p1(CO, 'Las columnas carnosas de primer orden (pilares o músculos papilares) están en:', ['Aurículas', 'Ventrículos', 'Aurículas y ventrículos', 'Riñón', 'Hígado'], 1,
    'Son los músculos papilares de los ventrículos, de los que salen las cuerdas tendinosas hacia las válvulas auriculoventriculares.')
p1(CO, 'La recolección venosa del cuerpo llega a:', ['Aurícula derecha', 'Aurícula izquierda', 'Ventrículo derecho', 'Ventrículo izquierdo', 'Ambas aurículas'], 0,
    'Las venas cavas superior e inferior y el seno coronario desembocan en la aurícula derecha.')
p1(CO, '¿Qué válvula comunica la aurícula derecha con el ventrículo derecho?', ['Mitral', 'Tricúspide', 'Sigmoidea aórtica', 'Sigmoidea pulmonar', 'De Eustaquio'], 1)
p1(CO, 'La válvula tricúspide se encuentra en:', ['El corazón izquierdo', 'La arteria aorta', 'La vena cava', 'El corazón derecho', 'Entre el ventrículo izquierdo y la aurícula derecha'], 3)
p1(CO, 'La sangre está en contacto con una de estas capas del corazón:', ['Pericardio seroso', 'Miocardio', 'Pericardio parietal', 'Pericardio visceral', 'Endocardio'], 4,
    'El endocardio tapiza las cavidades y las válvulas. De adentro hacia afuera: endocardio, miocardio, pericardio seroso visceral (epicardio), cavidad pericárdica, pericardio seroso parietal y pericardio fibroso.')
p1(CO, '¿Cuál de estas capas del corazón se halla en contacto con los pulmones?', ['Pericardio parietal', 'Miocardio', 'Pericardio fibroso', 'Pericardio visceral', 'Endocardio'], 2,
    'El pericardio fibroso es la capa más externa, la que se relaciona con la pleura mediastínica y, a través de ella, con los pulmones.')
p1(CO, 'Las arterias coronarias nacen de:', ['Carótida externa', 'Carótida interna', 'Subclavia', 'Aorta ascendente', 'Carótida primitiva'], 3,
    'Nacen de los senos aórticos, apenas por encima de la válvula sigmoidea aórtica.')
p1(CO, 'El nodo marcapasos del corazón es:', ['Nodo sinoauricular (sinusal o de Keith y Flack)', 'Haz de His', 'Nódulo auriculoventricular (de Aschoff y Tawara)', 'Ramas del haz de His', 'Red de Purkinje'], 0)
p1(CO, 'El haz de His:', ['Tiene dos ramas', 'Tiene una rama', 'Conduce el impulso eléctrico', 'Conduce la sangre', 'Solo a y c son correctas'], 4,
    'Es parte del sistema de conducción: sale del nódulo auriculoventricular y se divide en ramas derecha e izquierda, que terminan en la red de Purkinje.')
p1(CO, 'La aurícula izquierda recibe sangre de:', ['La arteria aorta', 'La arteria pulmonar', 'La vena cava', 'Las venas pulmonares', 'Las arterias coronarias'], 3,
    'Las cuatro venas pulmonares traen la sangre oxigenada desde los pulmones.')
p1(VA, 'La arteria pulmonar se origina en:', ['La aurícula derecha', 'El ventrículo derecho', 'La aurícula izquierda', 'El ventrículo izquierdo', 'La arteria aorta'], 1)
p1(VA, 'Las ramas del cayado de la aorta son (hay más de una correcta):', ['Tronco braquiocefálico', 'Arteria bronquial', 'Arteria carótida primitiva izquierda',
    'Arteria carótida primitiva derecha', 'Arteria subclavia izquierda', 'Arteria subclavia derecha'], [0, 2, 4],
    'La carótida primitiva derecha y la subclavia derecha no salen del cayado: son ramas del tronco braquiocefálico.')
p1(VA, 'Indique cuál de las siguientes afirmaciones sobre la circulación mayor es FALSA.', ['Se inicia en el ventrículo izquierdo', 'Se distribuye por las arterias pulmonares',
    'Retorna por las venas cavas superior e inferior', 'Termina en la aurícula derecha', 'El intercambio de gases y nutrientes se efectúa a nivel capilar-intersticio-celular'], 1,
    'La circulación mayor se distribuye por la aorta y sus ramas. Las arterias pulmonares son de la circulación menor.')
p1(VA, 'El tronco celíaco está formado por:', ['Arteria mesentérica superior', 'Arteria hepática', 'Arteria coronaria estomáquica', 'Arteria esplénica',
    'A, B y C son correctas', 'B, C y D son correctas'], 5,
    'Sus tres ramas son la coronaria estomáquica (gástrica izquierda), la hepática común y la esplénica. La mesentérica superior nace por separado de la aorta, un poco más abajo.')
p1(RE, '¿Cuántas porciones tiene la endofaringe?', ['3', '4', '2', '5', 'Solo una'], 0, 'Nasofaringe, orofaringe o bucofaringe, y laringofaringe.')
p1(RE, '¿Cuántos cartílagos tiene la laringe?', ['2', '5', '3', '6', '9'], 4, 'Tres impares (tiroides, cricoides, epiglotis) y tres pares (aritenoides, corniculados y cuneiformes).')
p1(RE, '¿Dónde se realiza la hematosis?', ['Acino', 'Bronquiolo', 'Capilar', 'Entre alvéolo y capilar', 'Alvéolo'], 3, 'Es el intercambio gaseoso a través de la membrana alveolocapilar.')
p1(RE, 'Durante la deglución:', ['La epiglotis se cierra', 'La epiglotis se abre', 'La glotis se abre', 'La subglotis se abre', 'La subglotis se cierra'], 0,
    'La epiglotis desciende y cierra la entrada de la laringe para que el bolo pase al esófago.')
p1(RE, 'El pulmón izquierdo tiene:', ['Tres lóbulos y dos cisuras', 'Tres lóbulos y una cisura', 'Dos lóbulos y una cisura', 'Dos lóbulos y dos cisuras', 'Tres lóbulos y tres cisuras'], 2,
    'El derecho tiene tres lóbulos y dos cisuras. El izquierdo pierde un lóbulo por el espacio que ocupa el corazón.')
p1(RE, 'Por el hilio pulmonar pasan los siguientes elementos, excepto:', ['Vena yugular interna', 'Arteria pulmonar', 'Arteria bronquial', 'Vena pulmonar', 'Bronquio fuente'], 0,
    'La yugular interna es una vena del cuello.')
p1(RE, 'La pleura parietal está en relación con (hay más de una correcta):', ['El diafragma', 'El mediastino', 'La parrilla costal', 'El corazón', 'Los pulmones'], [0, 1, 2],
    'Sus porciones son costal, diafragmática, mediastínica y cervical (cúpula). Lo que está en contacto con el pulmón es la pleura visceral.')
p1(RE, 'Los elementos que conforman la membrana respiratoria son:', ['Epitelio bronquial', 'Capa intersticial', 'Epitelio bronquiolar', 'Endotelio capilar', 'Epitelio alveolar'], [1, 3, 4],
    'De la luz alveolar al capilar: epitelio alveolar con su membrana basal, intersticio y endotelio capilar con su membrana basal.')
p1(RE, 'Con respecto al diafragma (puede haber más de una correcta):', ['Asciende durante la inspiración', 'Desciende durante la espiración', 'Desciende durante la inspiración',
    'No se moviliza durante la respiración', 'Está inervado por el nervio neumogástrico', 'Está inervado por el nervio frénico'], [2, 5],
    'Al contraerse desciende y agranda la caja torácica: es el principal músculo inspiratorio. Lo inerva el frénico, que nace de C3 a C5.')
p1(DI, 'El esófago se relaciona con:', ['Columna vertebral', 'Tráquea', 'Aorta descendente', 'Ninguna', 'Todas'], 4)
p1(DI, '¿Qué esfínter se localiza entre el esófago y el estómago?', ['Cardias', 'Píloro', 'Esfínter de Oddi', 'Válvula ileocecal', 'Cricofaríngeo'], 0)
p1(DI, 'Indique cuál de las siguientes afirmaciones sobre el estómago es FALSA.', ['Tiene dos curvaturas o bordes', 'Se encuentra entre el esófago y el duodeno',
    'La curvatura mayor está irrigada por las arterias gastroepiploicas', 'La curvatura menor está irrigada por la arteria coronaria estomáquica', 'Presenta un pH alcalino'], 4,
    'El jugo gástrico es muy ácido, por el ácido clorhídrico de las células parietales.')
p1(DI, '¿Cuál de estas afirmaciones es falsa?', ['El estómago tiene dos curvaturas', 'El duodeno tiene 2 porciones', 'El conducto pancreático desemboca en la 2.ª porción del duodeno',
    'El ciego es una porción del intestino grueso', 'El yeyuno es la porción libre del intestino delgado'], 1, 'El duodeno tiene cuatro porciones.')
p1(DI, 'Indique cuál de las siguientes afirmaciones sobre el duodeno es falsa.', ['Tiene cuatro porciones', 'Se relaciona con la cabeza del páncreas', 'Es la porción inicial del intestino delgado',
    'Se encuentra entre el estómago y el yeyuno', 'La ampolla de Vater se encuentra en la primera porción'], 4,
    'La ampolla de Vater, donde desembocan el colédoco y el conducto pancreático principal, está en la segunda porción, la descendente.')
p1(DI, 'Indique cuál de las siguientes afirmaciones sobre el intestino grueso es FALSA.', ['Se extiende desde la válvula ileocecal hasta el ano', 'Presenta vellosidades y microvellosidades en la mucosa',
    'En casi todo su trayecto presenta tres cintas musculares', 'Presenta apéndices epiploicos', 'Forma un marco que rodea al intestino delgado'], 1,
    'Las vellosidades son propias del intestino delgado, donde se absorben los nutrientes.')
p1(DI, 'Señale el órgano que no es anexo del tubo digestivo.', ['Glándula submaxilar', 'Timo', 'Glándula parótida', 'Hígado', 'Páncreas'], 1, 'El timo es un órgano linfático primario del mediastino.')
p1(DI, 'Indique cuál de los siguientes detalles NO está en el recorrido de la bilis desde la vesícula hasta el duodeno.', ['Ampolla de Vater', 'Conducto cístico',
    'Papila duodenal menor (carúncula menor)', 'Conducto colédoco', 'Papila duodenal mayor (carúncula mayor)'], 2,
    'La bilis sale por el cístico, sigue por el colédoco y llega a la ampolla de Vater, que se abre en la papila mayor. En la papila menor desemboca el conducto pancreático accesorio (de Santorini).')
p1(DI, 'El recto se encuentra en:', ['Epigastrio', 'Hipocondrio derecho', 'Región umbilical', 'Flanco izquierdo', 'Hipogastrio'], 4)
p1(DI, 'El bazo se ubica topográficamente a nivel del:', ['Flanco derecho', 'Fosa ilíaca izquierda', 'Hipocondrio izquierdo', 'Fosa ilíaca derecha', 'Hipogastrio'], 2)
p1(DI, 'El meso es un repliegue peritoneal que une:', ['Pared posterior del abdomen y un órgano', 'Pared anterior y un órgano', 'Dos órganos vecinos', 'Diafragma y un órgano abdominal', 'A y C son correctas'], 0,
    'El meso lleva los vasos al órgano desde la pared posterior. Lo que une dos órganos es un epiplón u omento.')
p1(DI, 'Uno de los siguientes órganos es retroperitoneal; señálelo.', ['Hígado', 'Estómago', 'Bazo', 'Riñón', 'Intestino delgado'], 3)
p1(DI, 'Indique cuál de los siguientes órganos NO es retroperitoneal.', ['Glándulas suprarrenales', 'Riñón izquierdo', 'Uréteres', 'Aorta abdominal', 'Vena cava superior'], 4,
    'La cava superior está en el tórax. La que es retroperitoneal es la cava inferior.')
p1(UR, 'Indique cuál de los siguientes detalles anatómicos NO forma parte de la nefrona.', ['Papilas renales', 'Túbulo contorneado distal', 'Asa de Henle', 'Túbulo contorneado proximal', 'Glomérulo de Malpighi'], 0,
    'Las papilas son el vértice de las pirámides, donde desembocan los túbulos colectores hacia los cálices menores.')
p1(UR, 'Indique cuál de las siguientes afirmaciones sobre el riñón es falsa.', ['Elimina desechos metabólicos y regula el equilibrio ácido-base', 'Está rodeado por dos hojas que forman la celda renal',
    'Está rodeado por una cápsula fibrosa y brillante', 'Es un órgano retroperitoneal', 'Se ubica entre la 9.ª vértebra dorsal y la 1.ª lumbar'], 4,
    'Se ubica aproximadamente entre la 11.ª o 12.ª dorsal y la 2.ª o 3.ª lumbar; el derecho, algo más bajo por el hígado.')
p1(UR, 'El riñón izquierdo se relaciona con los siguientes elementos excepto uno:', ['Lóbulo derecho del hígado', 'Curvatura mayor del estómago', 'Cola del páncreas', 'Colon descendente', 'Bazo'], 0,
    'El hígado se relaciona con el riñón derecho.')
p1(UR, 'El uraco une el ombligo con:', ['Pubis', 'Vejiga', 'Útero', 'Recto', 'Ciego'], 1, 'Es el resto fibroso del alantoides.')
p1(UR, 'En la pelvis femenina, la vejiga se relaciona por delante con:', ['Útero', 'Vagina', 'Pubis', 'Recto', 'Uretra'], 2, 'Por detrás se relaciona con el útero y la vagina.')
p1(UR, 'Indique cuál de las siguientes afirmaciones sobre la uretra masculina es FALSA.', ['Se divide en tres porciones', 'Atraviesa la glándula prostática', 'Atraviesa el cuerpo esponjoso del pene',
    'Se origina del conducto deferente', 'Conduce la orina y el semen'], 3,
    'Se origina en el cuello de la vejiga. Sus porciones son prostática, membranosa y esponjosa.')
p1(GE, 'Identifique el órgano genital externo.', ['Trompas', 'Útero', 'Vagina', 'Ovarios', 'Vulva'], 4)
p1(GE, 'El óvulo se fecunda en:', ['Pabellón tubárico', 'Ampolla tubárica', 'Útero', 'Istmo de la tuba', 'Hocico de tenca'], 1)
p1(GE, 'El ovario produce:', ['Óvulos', 'Estrógenos', 'Progesterona', 'A, B y C son correctas', 'Solo A es correcta'], 3)
p1(GE, 'Indique el órgano eréctil del aparato genital femenino.', ['Labios mayores', 'Vagina', 'Clítoris', 'Labios menores', 'Solo a y d son correctas'], 2)

# ===== 2.º parcial (recopilación corregida) =====
p2(SNC, 'El cuerpo calloso comunica:', ['Los hemisferios cerebelosos', 'Mesencéfalo con cerebelo', 'Protuberancia con cerebelo', 'Los hemisferios cerebrales', 'Bulbo con cerebelo'], 3)
p2(SNC, 'El conducto del epéndimo se localiza:', ['En el cerebro', 'En la médula espinal', 'Por detrás del mesencéfalo', 'Por detrás del bulbo', 'Por detrás de la protuberancia'], 1)
p2(SNC, 'El 4.º ventrículo se relaciona por detrás con:', ['El cerebelo', 'La protuberancia', 'El bulbo', 'A y B son correctas', 'B y C son correctas'], 0,
    'Su piso lo forman la protuberancia y el bulbo; su techo, por detrás, el cerebelo.')
p2(SNC, 'La cisura de Rolando separa:', ['El lóbulo frontal del temporal', 'El lóbulo frontal del parietal', 'El lóbulo parietal del temporal', 'A y B son correctas', 'A y C son correctas'], 1)
p2(SNC, 'El área motora primaria se encuentra en el lóbulo:', ['Frontal', 'Parietal', 'Temporal', 'Ínsula'], 0, 'En la circunvolución frontal ascendente o precentral, por delante de la cisura de Rolando.')
p2(SNC, 'El área visual secundaria se encuentra en el lóbulo:', ['Frontal', 'Parietal', 'Temporal', 'Occipital', 'Ínsula'], 3)
p2(SNC, 'El área sensitiva del lenguaje (área de Wernicke) se encuentra en el lóbulo:', ['Frontal', 'Parietal', 'Temporal', 'Occipital', 'Ínsula'], 2,
    'Está en la parte posterior de la circunvolución temporal superior, en el límite con el parietal. La recopilación aclara que la cátedra aceptaba temporal o parietal.')
p2(SNC, 'El área auditiva primaria se encuentra en el lóbulo:', ['Frontal', 'Parietal', 'Temporal', 'Occipital', 'Ínsula'], 2)
p2(SNC, 'El área de Broca se encuentra en el lóbulo:', ['Frontal', 'Parietal', 'Occipital', 'Temporal', 'Ínsula'], 0, 'Es el área motora del lenguaje, en la circunvolución frontal inferior.')
p2(SNC, 'El lóbulo de la ínsula se encuentra en el fondo de la cisura:', ['Perpendicular externa', 'Perpendicular interna', 'De Silvio', 'De Rolando', 'Temporal'], 2)
p2(SNC, 'Indique cuál de las siguientes afirmaciones sobre la anatomía del cerebro es FALSA.', ['La cisura de Rolando separa el lóbulo frontal del parietal',
    'La cisura calcarina se encuentra en el lóbulo occipital', 'La cisura de Silvio separa el lóbulo temporal del frontal', 'El lóbulo de la ínsula se encuentra en el fondo de la cisura de Rolando',
    'El cuerpo calloso se encuentra en la cara medial del cerebro'], 3,
    'La ínsula está en el fondo de la cisura de Silvio. La recopilación marcaba además la de Silvio, pero esa afirmación es correcta: separa el temporal del frontal y del parietal.', corr=True)
p2(SNC, 'Las siguientes estructuras forman parte de los ganglios basales, menos una:', ['Putamen', 'Globo pálido', 'Caudado', 'Subtalámico de Luys', 'Núcleo rojo', 'Sustancia negra'], 4,
    'El núcleo rojo es un núcleo del mesencéfalo, de la vía motora extrapiramidal, pero no se cuenta entre los ganglios basales.')
p2(SNC, 'La cápsula interna separa:', ['Putamen de globo pálido', 'Putamen de antemuro', 'Globo pálido de tálamo', 'Caudado de sustancia negra', 'A y C son correctas'], 2,
    'La cápsula interna separa el núcleo lenticular (putamen y globo pálido) del caudado y del tálamo. La recopilación tenía esta pregunta marcada para consultar.', corr=True)
p2(SNC, 'La sustancia gris se encuentra en las siguientes estructuras excepto una:', ['Cápsula interna', 'Corteza cerebelosa', 'Corteza cerebral', 'Ganglios basales', 'Centro de la médula espinal'], 0,
    'La cápsula interna es sustancia blanca: un haz de fibras de proyección.')
p2(SNC, 'Uno de estos núcleos grises NO corresponde al cerebelo:', ['Caudado', 'Fastigio', 'Emboliforme', 'Dentado', 'Globoso'], 0)
p2(SNC, 'El cerebelo se relaciona con el bulbo a través del:', ['Pedúnculo cerebeloso superior', 'Pedúnculo cerebral derecho', 'Pedúnculo cerebral izquierdo', 'Pedúnculo cerebeloso medio', 'Pedúnculo cerebeloso inferior'], 4,
    'Superior con el mesencéfalo, medio con la protuberancia e inferior con el bulbo.')
p2(SNC, 'El cerebelo se relaciona con el mesencéfalo a través del:', ['Pedúnculo cerebeloso superior', 'Pedúnculo cerebral derecho', 'Pedúnculo cerebral izquierdo', 'Pedúnculo cerebeloso medio', 'Pedúnculo cerebeloso inferior'], 0)
p2(SNC, 'El cerebelo se relaciona por delante con (más de una correcta):', ['Médula espinal', 'Bulbo', 'Protuberancia', 'Mesencéfalo', 'Tálamo óptico'], [1, 2])
p2(SNC, 'Indique cuál de los siguientes detalles NO forma parte del sistema límbico.', ['Cuerpos mamilares', 'Núcleos amigdalinos', 'Hipocampo-parahipocampo', 'Globo pálido', 'Fórnix'], 3,
    'El globo pálido pertenece a los ganglios basales.')
p2(SNC, 'Indique cuál de los siguientes detalles NO forma parte del sistema límbico.', ['Núcleo rojo', 'Hipocampo', 'Cuerpos mamilares', 'Cuerpos amigdalinos', 'Fórnix'], 0)
p2(SNC, 'Indique el detalle anatómico que NO se encuentra en el mesencéfalo.', ['Núcleos de Goll y Burdach', 'Núcleo rojo', 'Sustancia negra', 'Acueducto de Silvio', 'Pedúnculos cerebrales'], 0,
    'Los núcleos de Goll y Burdach están en el bulbo.')
p2(SNC, 'Indique el detalle anatómico que se encuentra en el bulbo.', ['Sustancia negra', 'Núcleo rojo', 'Núcleo principal del trigémino', 'Pirámides', 'Núcleo del III par'], 3,
    'Las pirámides son los relieves anteriores del bulbo que forma la vía corticoespinal, donde se decusa.')
p2(SNC, 'El tronco encefálico está formado por:', ['Cerebro', 'Mesencéfalo', 'Protuberancia', 'Bulbo raquídeo', 'A, B y C son correctas', 'B, C y D son correctas'], 5)
p2(SNC, 'Señale las estructuras nerviosas que forman parte del encéfalo (más de una correcta):', ['Cerebro', 'Cerebelo', 'Médula espinal', 'Mesencéfalo', 'Bulbo'], [0, 1, 3, 4],
    'El encéfalo es todo el sistema nervioso central contenido en el cráneo. La médula espinal está en el conducto vertebral.')
p2(SNC, 'El LCR se forma en:', ['Plexos aracnoideos', 'Plexos coroideos', 'Espacio subdural', 'Espacio subaracnoideo', 'Plexos subcoroideos'], 1)
p2(SNC, 'El LCR recorre:', ['El espacio subaracnoideo', 'El espacio subdural', 'Entre la duramadre y la aracnoides', 'Entre la aracnoides y la piamadre', 'A y D son correctas', 'B y C son correctas'], 4,
    'El espacio subaracnoideo es justamente el que está entre la aracnoides y la piamadre.')
p2(SNC, 'El agujero de Monro comunica:', ['Los ventrículos laterales con el 4.º ventrículo', 'Los ventrículos laterales con el 3.er ventrículo', 'El 3.er ventrículo con el 4.º',
    'El 4.º ventrículo con el espacio subaracnoideo', 'El 4.º ventrículo con el epéndimo'], 1, 'El 3.º y el 4.º se comunican por el acueducto de Silvio.')
p2(SNC, 'El LCR pasa desde el 4.º ventrículo al:', ['3.er ventrículo', 'Espacio subaracnoideo', 'Conducto del epéndimo', 'A y C son correctas', 'B y C son correctas'], 4,
    'Sale al espacio subaracnoideo por los agujeros de Magendie y Luschka, y hacia abajo continúa por el conducto del epéndimo.')
p2(SNC, 'El LCR se reabsorbe a través de:', ['Granulaciones coroideas', 'Granulaciones de Pacchioni', 'Plexos arteriales', 'Plexos capilares', 'Granulaciones venosas'], 1,
    'Las granulaciones aracnoideas de Pacchioni lo vuelcan a los senos venosos de la duramadre.')
p2(SNC, 'Una de las siguientes estructuras NO corresponde a la duramadre:', ['Tienda del cerebelo', 'Hoz del cerebelo', 'Tienda del cerebro', 'Hoz del cerebro', 'Tienda de la hipófisis'], 2,
    'Los tabiques de la duramadre son la hoz del cerebro, la tienda del cerebelo, la hoz del cerebelo y la tienda de la hipófisis (diafragma selar). No existe una «tienda del cerebro».')
p2(SNC, 'El polígono de Willis está formado por la anastomosis de:', ['Carótidas externas', 'Carótidas internas', 'Subclavias', 'Cerebelosas', 'Meníngeas'], 1,
    'Las carótidas internas y el sistema vertebrobasilar, unidos por las comunicantes.')
p2(SNC, 'La irrigación del encéfalo proviene de dos sistemas:', ['Arterias carótidas externas', 'Arterias carótidas internas', 'Arterias vertebrales', 'Arterias yugulares', 'Arterias subclavias'], [1, 2])
p2(SNC, 'La estructura neuronal relacionada con la sinapsis es:', ['Botón sináptico (terminal nervioso)', 'Dendritas', 'Axón', 'Soma', 'Cono axonal'], 0)
p2(SNC, 'La estructura neuronal relacionada con la conducción del potencial de acción es:', ['Soma', 'Dendritas', 'Axón', 'Botón sináptico', 'Cono axonal'], 2)
p2(SNC, 'La célula de la glía con función fagocítica es:', ['Astrocitos', 'Células de Schwann', 'Oligodendrocitos', 'Microglía'], 3)
p2(SNC, 'Las células de la glía que forman la mielina del SNC son:', ['Astrocitos', 'Células de Schwann', 'Oligodendrocitos', 'Microglía', 'Ninguna es correcta'], 2,
    'En el sistema nervioso periférico la forman las células de Schwann.')
p2(SNP, 'Indique la estructura nerviosa que no corresponde al arco reflejo.', ['Vía aferente sensitiva', 'Órgano efector', 'Receptor sensitivo', 'Vía eferente motora', 'Corteza cerebral'], 4)
p2(SNP, 'El centro integrador del arco reflejo puede estar en las siguientes estructuras excepto una:', ['Médula espinal', 'Corteza cerebral', 'Mesencéfalo', 'Protuberancia', 'Bulbo'], 1)
p2(SNP, 'Con respecto al arco reflejo (más de una correcta):', ['La vía aferente es sensitiva', 'La vía eferente es motora', 'En el centro integrador la neurona sensitiva hace sinapsis con la motora',
    'El órgano efector está relacionado con la vía sensitiva', 'El receptor está relacionado con la vía motora'], [0, 1, 2])
p2(SNP, 'Los somas de las neuronas motoras de la vía eferente de los reflejos medulares se encuentran en:', ['Ganglio raquídeo', 'Asta posterior de la médula', 'Asta anterior de la médula', 'Órgano efector', 'Ninguna es correcta'], 2)
p2(SNP, 'Los somas de las neuronas sensitivas de la vía aferente de los reflejos medulares se encuentran en:', ['Ganglio raquídeo', 'Asta posterior de la médula', 'Asta anterior de la médula', 'Piel', 'Ninguna es correcta'], 0)
p2(SNP, 'Indique cuál de las siguientes afirmaciones sobre la anatomía interna de la médula espinal es FALSA.', ['Las astas posteriores son sensitivas', 'Las astas anteriores son motoras',
    'En el centro se encuentra el conducto del epéndimo', 'Las astas posteriores son motoras', 'El ganglio raquídeo está en la raíz posterior del nervio raquídeo'], 3)
p2(SNP, 'El número de nervios raquídeos lumbares es:', ['12', '8', '7', '5', '4'], 3, 'Son 31 pares: 8 cervicales, 12 dorsales, 5 lumbares, 5 sacros y 1 coccígeo.')
p2(SNP, 'La vía de Goll y Burdach lleva la:', ['Sensibilidad protopática o grosera', 'Sensibilidad profunda (propiocepción) y tacto fino', 'Sensibilidad inconsciente', 'Sensibilidad térmica', 'Sensibilidad dolorosa'], 1)
p2(SNP, 'La vía de Goll y Burdach se cruza en:', ['Tálamo óptico', 'Bulbo', 'Protuberancia', 'Médula espinal', 'Mesencéfalo'], 1)
p2(SNP, 'La vía espinotalámica anterolateral se cruza en:', ['Cerebelo', 'Médula espinal', 'Bulbo', 'Mesencéfalo', 'Protuberancia'], 1)
p2(SNP, 'El fascículo espinotalámico lateral transporta información de:', ['Temperatura y dolor', 'Tacto fino', 'Tacto grosero', 'Sensibilidad profunda', 'Actividad motora'], 0)
p2(SNP, 'El fascículo espinotalámico anterior transporta información de:', ['Dolor', 'Tacto fino o epicrítico', 'Tacto grosero o protopático', 'Temperatura', 'Actividad motora'], 2)
p2(SNP, 'La vía corticoespinal lleva información relacionada con la actividad:', ['Motora somática', 'Sensitiva profunda', 'Sensitiva fina', 'Sensitiva termoalgésica', 'Motora autonómica'], 0)
p2(SNP, '¿Cuál de las siguientes vías NO tiene su primera neurona en el ganglio raquídeo?', ['Haz de Goll y Burdach', 'Haz corticoespinal', 'Haz espinotalámico anterior', 'Haz espinotalámico lateral', 'Haz espinocerebeloso'], 1,
    'Es una vía motora descendente: su primera neurona está en la corteza motora. Las otras son sensitivas, con la primera neurona en el ganglio raquídeo.')
p2(SNP, 'Indique cuál de los siguientes núcleos del tronco encefálico es sensitivo.', ['Motor ocular común (III)', 'Patético (IV)', 'Motor (masticador) del trigémino (V)', 'Vestibular (VIII)', 'Hipogloso (XII)'], 3)
p2(SNP, 'Indique cuál de las siguientes correspondencias NO es correcta.', ['El nervio óptico es el II par', 'El nervio olfatorio es el I par', 'El motor ocular externo es el VI par',
    'El nervio vago (neumogástrico) es el XI par', 'El glosofaríngeo es el IX par'], 3, 'El vago es el X par. El XI es el espinal o accesorio.')
p2(SNP, 'Indique cuáles de las siguientes correspondencias NO son correctas (más de una).', ['El trigémino es el V par', 'El olfatorio es el III par', 'El facial es el V par', 'El vago es el X par', 'El hipogloso es el XII par'], [1, 2],
    'El olfatorio es el I y el facial el VII.')
p2(SNP, 'Las neuronas preganglionares del simpático se ubican en:', ['Núcleos de los pares III, VII, IX y X', 'Médula espinal (C1-C5)', 'Médula espinal (S2-S4)', 'Médula espinal (D1-L3)', 'Cadena simpática'], 3,
    'Es el sistema toracolumbar.')
p2(SNP, 'Las neuronas preganglionares del parasimpático se ubican en (más de una correcta):', ['Núcleos de los pares craneales III y VII', 'Médula espinal (C1-C5)', 'Médula espinal (S2-S4)',
    'Médula espinal (D1-L3)', 'Núcleos de los pares craneales IX y X'], [0, 2, 4], 'Es el sistema craneosacro.')
p2(SNP, 'Las neuronas posganglionares del parasimpático se encuentran en:', ['Ganglios de la cadena simpática', 'Ganglios lejos del órgano efector', 'Ganglios solo del abdomen',
    'Ganglios cerca del órgano efector (o en su pared)', 'Ganglios solo del tórax'], 3)
p2(SNP, 'Con respecto al simpático:', ['Las neuronas preganglionares son largas', 'Las posganglionares son cortas', 'Se ubican en la médula espinal (D1-L3)', 'Las preganglionares son cortas',
    'A y C son correctas', 'C y D son correctas'], 5,
    'En el simpático los ganglios están cerca de la médula, en la cadena paravertebral: preganglionar corta y posganglionar larga. En el parasimpático es al revés.')
p2(EN, 'El páncreas endocrino secreta (más de una correcta):', ['Glucagón', 'Cortisol', 'Somatostatina', 'Adrenalina', 'Insulina'], [0, 2, 4],
    'Desde los islotes de Langerhans: insulina (células β), glucagón (α) y somatostatina (δ).')
p2(EN, 'La glándula tiroides se ubica:', ['Sobre los primeros anillos traqueales', 'Sobre la laringe', 'Sobre los últimos anillos traqueales', 'Sobre el esófago', 'Delante del esternón'], 0)
p2(EN, 'La glándula tiroides secreta (más de una correcta):', ['PTH', 'Cortisol', 'Aldosterona', 'T3 y T4', 'Calcitonina'], [3, 4], 'La PTH la producen las paratiroides.')
p2(EN, 'Las paratiroides se ubican sobre la:', ['Cara posterior del timo', 'Cara anterior del timo', 'Cara anterior de la tiroides', 'Cara posterior de la tiroides', 'Cara lateral de la tiroides'], 3)
p2(EN, 'Indique cuál de las siguientes afirmaciones sobre la hipófisis es FALSA.', ['La neurohipófisis libera dos hormonas', 'Presenta dos lóbulos', 'La adenohipófisis sintetiza varias hormonas',
    'Se encuentra alojada en la silla turca', 'El sistema porta-hipofisario lleva hormonas desde el hipotálamo hasta la neurohipófisis'], 4,
    'El sistema porta lleva las hormonas liberadoras del hipotálamo a la adenohipófisis. A la neurohipófisis las hormonas llegan por los axones del tracto hipotálamo-hipofisario. La recopilación marcaba también «presenta dos lóbulos», pero anatómicamente es correcta (histológicamente se describe un tercero, intermedio).', corr=True)
p2(EN, 'La neurohipófisis libera:', ['TSH', 'ACTH', 'Oxitocina', 'LH', 'GH'], 2, 'Libera oxitocina y ADH (vasopresina), que se sintetizan en el hipotálamo.')
p2(EN, 'La neurohipófisis libera:', ['TSH', 'ADH', 'FSH', 'Calcitonina', 'PTH'], 1)
p2(EN, 'La adenohipófisis secreta las siguientes hormonas excepto una:', ['TSH', 'ACTH', 'Cortisol', 'LH', 'GH'], 2, 'El cortisol lo produce la corteza suprarrenal, bajo el estímulo de la ACTH.')
p2(EN, 'La adenohipófisis secreta las siguientes hormonas menos una:', ['TSH', 'ACTH', 'Oxitocina', 'LH', 'GH'], 2)
p2(EN, 'En la corteza suprarrenal se sintetizan:', ['Adrenalina', 'Cortisol', 'Aldosterona', 'Precursores de esteroides sexuales', 'Adrenocorticotrofina'], [1, 2, 3],
    'Por zonas: glomerular, aldosterona; fascicular, cortisol; reticular, andrógenos. La adrenalina es de la médula y la ACTH, de la hipófisis.')
p2(EN, 'La médula suprarrenal sintetiza (más de una correcta):', ['Adrenalina', 'Cortisol', 'Aldosterona', 'Precursores sexuales', 'Noradrenalina'], [0, 4])
p2(EN, 'Con respecto a las glándulas suprarrenales, señale las opciones correctas:', ['Están ubicadas sobre el riñón', 'Son glándulas intraperitoneales', 'Junto con el riñón son glándulas retroperitoneales',
    'Se dividen en corteza y médula', 'Están separadas del riñón por el tabique interrenal'], [0, 3, 4],
    'La tercera tiene la trampa: las suprarrenales son retroperitoneales, pero el riñón no es una glándula.')

# ===== Teoría =====
T = [
 {'t': OS, 'tit': 'Esqueleto axial, cráneo y articulaciones', 'p': [
   'El cráneo tiene ocho huesos: cuatro impares (frontal, etmoides, esfenoides y occipital) y dos pares (parietales y temporales). La cara tiene catorce: dos impares, el vómer y el maxilar inferior o mandíbula, y seis pares: maxilares superiores, malares o cigomáticos, nasales, unguis o lagrimales, palatinos y cornetes inferiores. El hioides es un hueso independiente del cuello.',
   'La columna vertebral tiene 7 vértebras cervicales, 12 dorsales o torácicas, 5 lumbares, el sacro (5 soldadas) y el cóccix. El tórax óseo lo forman el esternón, las 12 costillas con sus cartílagos costales y las vértebras dorsales; sus articulaciones son costovertebrales, costotransversas, costocondrales y condroesternales.',
   'Las articulaciones se clasifican por su movilidad. Sinartrosis: inmóviles, como las suturas del cráneo. Anfiartrosis: semimóviles, con fibrocartílago, como la sínfisis del pubis y los discos intervertebrales. Diartrosis: móviles, con cápsula y sinovial. Entre las diartrosis, según la forma de las superficies: enartrosis (esfera en cavidad, como el hombro y la cadera), condilartrosis, encaje recíproco (silla de montar, como la trapeciometacarpiana), trocleartrosis (polea, como el codo), trocoide (pivote) y artrodia (superficies planas).',
   'El hombro (escápulo-humeral) es una enartrosis entre la cavidad glenoidea del omóplato y la cabeza del húmero: la articulación más móvil del cuerpo y por eso la que más se luxa. La cavidad cotiloidea es la del coxal, en la cadera.']},
 {'t': CO, 'tit': 'Cavidades, válvulas, capas, conducción e irrigación', 'p': [
   'El corazón tiene cuatro cavidades. La aurícula derecha recibe la sangre venosa de las cavas superior e inferior y del seno coronario; pasa al ventrículo derecho por la válvula tricúspide, y de ahí a la arteria pulmonar por la sigmoidea pulmonar. La aurícula izquierda recibe las cuatro venas pulmonares, con sangre oxigenada; pasa al ventrículo izquierdo por la válvula mitral (bicúspide), y sale por la aorta a través de la sigmoidea aórtica.',
   'En los ventrículos, los músculos papilares o columnas carnosas de primer orden se continúan con las cuerdas tendinosas, que sujetan las valvas de las válvulas auriculoventriculares y evitan que se inviertan hacia la aurícula en la sístole.',
   'Capas, de adentro hacia afuera: endocardio, en contacto con la sangre; miocardio; y pericardio. El pericardio tiene una parte serosa, con una hoja visceral (epicardio) pegada al miocardio y una parietal, separadas por la cavidad pericárdica, y por fuera el pericardio fibroso, que lo fija y se relaciona con la pleura mediastínica y los pulmones.',
   'Sistema de conducción (aparato cardionector): el nódulo sinusal de Keith y Flack, en la aurícula derecha, es el marcapasos; el impulso pasa al nódulo auriculoventricular de Aschoff-Tawara, al haz de His, que se divide en ramas derecha e izquierda, y a la red de Purkinje.',
   'Irrigación: las coronarias nacen de la aorta ascendente, justo por encima de la válvula sigmoidea. La izquierda se divide en descendente anterior y circunfleja; la derecha da la descendente posterior en la mayoría de las personas. El drenaje venoso converge en el seno coronario, que desemboca en la aurícula derecha.']},
 {'t': VA, 'tit': 'Circulación mayor y menor, aorta y sistema porta', 'p': [
   'Circulación mayor o sistémica: empieza en el ventrículo izquierdo, se distribuye por la aorta y sus ramas, intercambia en los capilares de todos los tejidos y vuelve por las cavas a la aurícula derecha. Circulación menor o pulmonar: sale del ventrículo derecho por la arteria pulmonar, se oxigena en los capilares alveolares y vuelve por las venas pulmonares a la aurícula izquierda. Es el único lugar donde las arterias llevan sangre venosa y las venas, arterial.',
   'Ramas del cayado de la aorta, de derecha a izquierda: tronco braquiocefálico (que se divide en carótida primitiva derecha y subclavia derecha), carótida primitiva izquierda y subclavia izquierda.',
   'En la aorta abdominal, el tronco celíaco da tres ramas: coronaria estomáquica (gástrica izquierda), hepática común y esplénica. Por debajo salen la mesentérica superior, las renales y la mesentérica inferior.',
   'La vena porta lleva al hígado la sangre del tubo digestivo, del páncreas y del bazo. Se forma por la unión de la vena esplénica con la mesentérica superior, y la mesentérica inferior suele desembocar en la esplénica. Del hígado, la sangre sale por las venas suprahepáticas a la cava inferior.',
   'El encéfalo se irriga por dos sistemas: las carótidas internas, por delante, y las vertebrales, que se unen en la basilar, por detrás. Ambos se anastomosan en la base del cerebro formando el polígono de Willis.']},
 {'t': RE, 'tit': 'Vías aéreas, pulmones, pleura y mediastino', 'p': [
   'La faringe tiene tres porciones: nasofaringe, orofaringe y laringofaringe. La laringe tiene nueve cartílagos: tres impares (tiroides, cricoides y epiglotis) y tres pares (aritenoides, corniculados y cuneiformes). En la deglución la epiglotis desciende y cierra la entrada de la laringe.',
   'La tráquea se divide en los bronquios fuente, que entran al pulmón por el hilio junto con la arteria pulmonar, las venas pulmonares, las arterias y venas bronquiales, linfáticos y nervios. El pulmón derecho tiene tres lóbulos y dos cisuras; el izquierdo, dos lóbulos y una cisura.',
   'La hematosis ocurre a través de la membrana alveolocapilar: epitelio alveolar con su membrana basal, intersticio, y endotelio capilar con su membrana basal.',
   'La pleura tiene una hoja visceral, adherida al pulmón, y una parietal, con porciones costal, diafragmática, mediastínica y cervical (cúpula). Entre ambas está la cavidad pleural, con una fina capa de líquido.',
   'El diafragma separa tórax y abdomen; tiene tres orificios principales, para la aorta, el esófago y la vena cava inferior. Al contraerse desciende y produce la inspiración. Lo inerva el nervio frénico (C3-C5).',
   'El mediastino es el espacio entre ambas pleuras mediastínicas, del esternón a la columna. Contiene el corazón y los grandes vasos, la tráquea, el esófago, el timo y nervios.']},
 {'t': DI, 'tit': 'Tubo digestivo, glándulas anexas, peritoneo y topografía', 'p': [
   'El tubo digestivo: boca, faringe, esófago, estómago, intestino delgado (duodeno, yeyuno e íleon) e intestino grueso (ciego con apéndice, colon ascendente, transverso, descendente y sigmoides, recto y ano). Las glándulas anexas son las salivales (parótida, submaxilar y sublingual), el hígado y el páncreas.',
   'El esófago atraviesa cuello, tórax y abdomen, y se relaciona con la tráquea, la columna y la aorta descendente. Termina en el cardias, el esfínter con el estómago. El estómago tiene dos curvaturas: la menor, irrigada por la coronaria estomáquica, y la mayor, por las gastroepiploicas. Su contenido es muy ácido. Termina en el píloro.',
   'El duodeno tiene cuatro porciones y rodea la cabeza del páncreas. En la segunda porción está la papila mayor con la ampolla de Vater, donde desembocan el colédoco y el conducto pancreático principal (de Wirsung); en la papila menor desemboca el accesorio (de Santorini). La bilis sale de la vesícula por el cístico, que se une al hepático común para formar el colédoco.',
   'El intestino delgado tiene vellosidades y microvellosidades para la absorción. El grueso no las tiene; sus rasgos son las tres cintas musculares, las haustras y los apéndices epiploicos, y forma un marco alrededor del delgado.',
   'El páncreas es mixto: la parte exocrina, que es casi todo el órgano, vierte enzimas al duodeno; la endocrina, los islotes de Langerhans, secreta insulina, glucagón y somatostatina a la sangre. El hilio hepático contiene la vena porta, la arteria hepática y los conductos biliares.',
   'Peritoneo: el meso une un órgano con la pared posterior y le lleva los vasos; el epiplón u omento une dos órganos. Son retroperitoneales el páncreas (salvo la cola), el duodeno (salvo la primera porción), los riñones, las suprarrenales, los uréteres, la aorta y la cava inferior.',
   'Topografía abdominal en nueve regiones: hipocondrio derecho (hígado, vesícula), epigastrio (estómago, lóbulo izquierdo del hígado, páncreas), hipocondrio izquierdo (bazo, fondo gástrico), flancos, región umbilical, fosa ilíaca derecha (ciego, apéndice), hipogastrio (vejiga, recto, útero) y fosa ilíaca izquierda (sigmoides).']},
 {'t': UR, 'tit': 'Riñón, nefrona, vías urinarias', 'p': [
   'Los riñones son retroperitoneales, a ambos lados de la columna, aproximadamente entre la 12.ª vértebra dorsal y la 3.ª lumbar; el derecho, más bajo por el hígado. Tienen una cápsula fibrosa propia y están envueltos por grasa y por las dos hojas de la fascia renal, que forman la celda renal. Por encima de cada uno, separada por un tabique, está la glándula suprarrenal.',
   'Relaciones del riñón izquierdo: bazo, cola del páncreas, curvatura mayor del estómago y colon descendente. Del derecho: hígado, duodeno y colon ascendente.',
   'La unidad funcional es la nefrona: glomérulo con su cápsula de Bowman (corpúsculo de Malpighi), túbulo contorneado proximal, asa de Henle y túbulo contorneado distal, que desembocan en los colectores. Estos se abren en las papilas renales, en el vértice de las pirámides, hacia los cálices menores, mayores y la pelvis renal, que continúa en el uréter.',
   'La vejiga está detrás del pubis; en la mujer se relaciona por detrás con el útero y la vagina, y en el hombre con el recto, las vesículas seminales y, por debajo, la próstata. El uraco une la vejiga con el ombligo. La uretra masculina sale del cuello vesical y tiene tres porciones: prostática, membranosa y esponjosa; conduce orina y semen.']},
 {'t': GE, 'tit': 'Aparato genital femenino y masculino', 'p': [
   'Femenino. Órganos internos: ovarios, trompas uterinas (pabellón, ampolla, istmo e intramural), útero (cuerpo, istmo y cuello, cuyo extremo vaginal es el hocico de tenca) y vagina. Órganos externos: la vulva, con labios mayores y menores, clítoris (órgano eréctil), vestíbulo y glándulas. El ovario produce los óvulos y hormonas: estrógenos y progesterona. La fecundación ocurre en la ampolla de la trompa.',
   'El útero está en la pelvis, entre la vejiga, por delante, y el recto, por detrás. Su pared tiene tres capas: endometrio (la mucosa que se descama en la menstruación), miometrio (muscular) y perimetrio (serosa).',
   'Masculino. El testículo produce espermatozoides y testosterona. Las vías espermáticas son el epidídimo, el conducto deferente, el conducto eyaculador (que se forma al unirse el deferente con la vesícula seminal) y la uretra. Las glándulas anexas son las vesículas seminales, la próstata (por debajo de la vejiga, atravesada por la uretra) y las bulbouretrales.']},
 {'t': SNC, 'tit': 'Encéfalo, ventrículos, meninges y LCR', 'p': [
   'El sistema nervioso central tiene el encéfalo, dentro del cráneo (cerebro, cerebelo y tronco encefálico), y la médula espinal, en el conducto vertebral. El tronco encefálico está formado por mesencéfalo, protuberancia y bulbo.',
   'Cada hemisferio cerebral tiene cuatro lóbulos visibles y uno oculto. La cisura de Rolando separa el frontal del parietal; la de Silvio separa el temporal del frontal y parietal, y en su fondo está la ínsula; la perpendicular separa parietal y occipital; la calcarina está en la cara medial del occipital. El cuerpo calloso une ambos hemisferios.',
   'Áreas funcionales: motora primaria en la circunvolución frontal ascendente; área de Broca (motora del lenguaje) en el frontal inferior; somatosensitiva en la parietal ascendente; auditiva en el temporal; visual en el occipital; área de Wernicke (comprensión del lenguaje) en el temporal posterior, en el límite con el parietal.',
   'Ganglios basales: caudado, putamen y globo pálido (los dos últimos forman el núcleo lenticular), con el núcleo subtalámico y la sustancia negra como estructuras asociadas. La cápsula interna, de sustancia blanca, separa el lenticular del caudado y del tálamo. El sistema límbico: hipocampo, amígdala, fórnix, cuerpos mamilares y circunvolución del cíngulo.',
   'Mesencéfalo: pedúnculos cerebrales, núcleo rojo, sustancia negra y acueducto de Silvio. Bulbo: pirámides (donde se cruza la vía corticoespinal) y núcleos de Goll y Burdach. El cerebelo se une al tronco por tres pedúnculos: superior al mesencéfalo, medio a la protuberancia e inferior al bulbo. Sus núcleos son el dentado, emboliforme, globoso y fastigio.',
   'Sistema ventricular: los dos ventrículos laterales se comunican con el tercero por los agujeros de Monro; el tercero con el cuarto por el acueducto de Silvio; el cuarto, cuyo techo es el cerebelo, se abre al espacio subaracnoideo y se continúa hacia abajo con el conducto del epéndimo de la médula.',
   'El LCR se forma en los plexos coroideos, circula por los ventrículos y el espacio subaracnoideo (entre aracnoides y piamadre) y se reabsorbe en las granulaciones de Pacchioni hacia los senos venosos. Las meninges son duramadre, aracnoides y piamadre. La duramadre forma tabiques: hoz del cerebro, tienda del cerebelo, hoz del cerebelo y tienda de la hipófisis.',
   'Neurona y glía: las dendritas reciben, el axón conduce el potencial de acción y el botón sináptico transmite. La mielina la forman los oligodendrocitos en el SNC y las células de Schwann en el periférico; la microglía es fagocítica y los astrocitos sostienen y forman parte de la barrera hematoencefálica.']},
 {'t': SNP, 'tit': 'Médula espinal, vías, pares craneales y SNA', 'p': [
   'Hay 31 pares de nervios raquídeos: 8 cervicales, 12 dorsales, 5 lumbares, 5 sacros y 1 coccígeo. En la médula la sustancia gris está en el centro, en forma de H, alrededor del conducto del epéndimo: las astas anteriores son motoras y las posteriores, sensitivas. La raíz posterior lleva el ganglio raquídeo, donde están los somas de las neuronas sensitivas.',
   'Arco reflejo: receptor, vía aferente sensitiva (soma en el ganglio raquídeo), centro integrador (médula o tronco encefálico, nunca la corteza en el reflejo simple), vía eferente motora (soma en el asta anterior) y órgano efector.',
   'Vías ascendentes: la de Goll y Burdach (cordón posterior) lleva sensibilidad profunda consciente y tacto fino, y se cruza en el bulbo; la espinotalámica lateral lleva dolor y temperatura, y la anterior tacto grosero, y ambas se cruzan en la médula; las espinocerebelosas llevan sensibilidad profunda inconsciente al cerebelo. Todas tienen la primera neurona en el ganglio raquídeo. La vía descendente corticoespinal (piramidal) lleva la motricidad voluntaria; su primera neurona está en la corteza motora y se cruza en las pirámides del bulbo.',
   'Pares craneales: I olfatorio, II óptico, III motor ocular común, IV patético, V trigémino, VI motor ocular externo, VII facial, VIII auditivo o vestibulococlear, IX glosofaríngeo, X vago o neumogástrico, XI espinal, XII hipogloso. Los núcleos de los pares III, IV, VI y XII son motores; el del VIII es sensitivo.',
   'Sistema nervioso autónomo. Simpático (toracolumbar): las neuronas preganglionares están en la médula de D1 a L3, son cortas y hacen sinapsis en la cadena paravertebral; las posganglionares son largas. Parasimpático (craneosacro): preganglionares en los núcleos de los pares III, VII, IX y X y en la médula sacra (S2-S4), largas, con ganglios cerca o dentro del órgano efector y posganglionares cortas.']},
 {'t': EN, 'tit': 'Hipófisis, tiroides, paratiroides, suprarrenales y páncreas endocrino', 'p': [
   'La hipófisis está en la silla turca del esfenoides y tiene dos lóbulos. La adenohipófisis (anterior) sintetiza GH, prolactina, TSH, ACTH, FSH y LH, bajo el control de las hormonas hipotalámicas que le llegan por el sistema porta hipofisario. La neurohipófisis (posterior) no sintetiza: libera la oxitocina y la ADH (vasopresina) que el hipotálamo produce y le envía por los axones.',
   'La tiroides está en el cuello, por delante de los primeros anillos traqueales, y secreta T3, T4 y calcitonina. Las paratiroides, generalmente cuatro, están en la cara posterior de la tiroides y secretan PTH.',
   'Las suprarrenales son retroperitoneales, sobre el polo superior de cada riñón, separadas de él por un tabique. La corteza produce aldosterona (zona glomerular), cortisol (fascicular) y precursores de andrógenos (reticular). La médula produce adrenalina y noradrenalina.',
   'El páncreas endocrino son los islotes de Langerhans: insulina, glucagón y somatostatina, que vuelcan a la sangre.']},
]
data = {'items': items, 'teoria': T}
json.dump(data, open(f'site/data/{K}.json', 'w'), ensure_ascii=False)
b = json.load(open('site/bank.json'))
b['materias'] = [m for m in b['materias'] if m['key'] != K]
for _p in b['plan']:
    if _p['n'] == 8: _p['key'] = K
b['materias'].append({'key': K, 'nombre': 'Anatomía', 'corto': 'Anatomía', 'color': '#b23a48', 'n': len(items), 'nt': len(T), 'anio': 1, 'nplan': 8})
json.dump(b, open('site/bank.json', 'w'), ensure_ascii=False)
p = json.load(open('site/pref.json')); p['an'] = K; json.dump(p, open('site/pref.json', 'w'), ensure_ascii=False)
tt = [t['t'] for t in T]; assert all(i['t'] in tt for i in items)
for i in items:
    if i['k'] == 'mc': assert 0 <= i['c'] < len(i['o'])
    else: assert max(i['c']) < len(i['o'])
print(len(items), 'preguntas ·', len(T), 'temas')
