# -*- coding: utf-8 -*-
# Inmunología: cuestionarios de la cátedra (clases 1 a 6, inmunización e integrador) y seis temas nuevos.
# Fuente: carpeta «28.Inmunologia» leída desde el disco sincronizado (subcarpetas «Archivos Canvas» y «Loli»).
import json
K = 'inmuno'
d = json.load(open(f'site/data/{K}.json'))
items = d['items']
GEN, INN, IG, LT, HS, VAC = ('Inmunología general', 'Inmunidad innata e inflamación', 'Inmunoglobulinas y linfocitos B',
    'Linfocitos T y presentación antigénica', 'Hipersensibilidad y autoinmunidad', 'Vacunas, trasplante e inmunodiagnóstico')
CO, ID, TR, TU, MO, IZ = ('Sistema del complemento', 'Inmunodeficiencias', 'Inmunología de trasplantes',
    'Inmunidad antitumoral', 'Anticuerpos monoclonales y biológicos', 'Inmunización activa y pasiva')
SR = 'Cuestionarios de la cátedra (clases 1 a 6 e Inmunización), carpeta «28.Inmunologia/Archivos Canvas» y resoluciones de «Loli»'
OJ = 'Consigna textual de la cátedra. La resolución parte de la de una alumna (carpeta «Loli») y la revisó Claude: no es una clave oficial.'
OJC = 'Consigna textual de la cátedra. La resolución del archivo de la alumna tenía un error en este punto; acá va corregida.'
n0 = len(items)
def it(k, t, q, a, ojo=OJ, **kw):
    o = {'id': f'inm-{len(items)+1:03d}', 'm': K, 'k': k, 't': t, 'q': q, 'a': a, 'src': SR, 'ojo': ojo}
    o.update(kw); o['t0'] = t; items.append(o)
def mc(t, q, ops, c, x, ojo=OJ):
    it('mc', t, q, ops[c], ojo, o=ops, c=c, x=x)
def vf(t, q, c, x, ojo=OJ):
    it('vf', t, q, ('Verdadero. ' if c else 'Falso. ') + x, ojo, c=c)

# ---------- Clases 1 y 2 ----------
it('open', GEN, 'Definí antígeno, inmunógeno y hapteno.',
   'Antígeno: toda sustancia que puede ser reconocida específicamente por un anticuerpo, un BCR o un TCR. Los anticuerpos reconocen casi cualquier tipo de molécula (proteínas, polisacáridos, lípidos, ácidos nucleicos, metabolitos pequeños); los linfocitos T reconocen solo péptidos presentados en el MHC. '
   'Inmunógeno: el antígeno que además es capaz de desencadenar por sí mismo una respuesta inmune adaptativa. Todo inmunógeno es antígeno, pero no al revés. '
   'Hapteno: molécula pequeña que puede ser reconocida por un anticuerpo pero que sola no induce respuesta; se vuelve inmunógena cuando se une a una proteína transportadora (carrier). Es el mecanismo de muchas alergias a fármacos, como la penicilina.')
it('open', GEN, 'Definí respuesta innata y adaptativa, y respuesta primaria y secundaria.',
   'La innata está presente antes de la infección, actúa en minutos a horas, reconoce estructuras compartidas por grupos de microorganismos (PAMP) y responde igual cada vez: no tiene memoria. La adaptativa tarda días la primera vez, es altamente específica, tiene enorme diversidad de receptores y genera memoria, de modo que mejora con cada exposición. '
   'Respuesta primaria: la del primer contacto con el antígeno. Tiene una fase de latencia larga, título bajo de anticuerpos y predominio de IgM. Respuesta secundaria: la de un nuevo contacto con el mismo antígeno; gracias a las células de memoria es más rápida, más intensa y más duradera, con predominio de IgG de mayor afinidad.')
it('open', INN, 'Describí los principales componentes de la inmunidad innata.',
   'Barreras físicas y químicas: piel y epitelios de mucosas, con sus péptidos antimicrobianos (defensinas), el moco y el pH. '
   'Células: fagocitos (neutrófilos y macrófagos), células dendríticas, linfocitos NK, mastocitos, eosinófilos y basófilos, y las células linfoides innatas. '
   'Proteínas plasmáticas: el sistema del complemento, las proteínas de fase aguda (proteína C reactiva, colectinas como la MBL, pentraxinas, ficolinas). '
   'Citoquinas: TNF, IL-1, IL-6, IL-12 e interferones de tipo I, que coordinan la inflamación y avisan a la respuesta adaptativa.')
it('open', INN, '¿Qué son los PAMP y qué células tienen receptores capaces de reconocerlos?',
   'Los patrones moleculares asociados a patógenos son estructuras compartidas por grupos de microorganismos, esenciales para su supervivencia y ausentes en las células del huésped: LPS de gram negativas, peptidoglicano, flagelina, ARN de doble cadena, motivos CpG del ADN, residuos de manosa terminal. A ellos se suman los DAMP, patrones asociados a daño, que liberan las células propias muertas o lesionadas. '
   'Se reconocen con los receptores de reconocimiento de patrones (PRR): receptores tipo Toll, lectinas tipo C, NOD y RIG. Los expresan sobre todo macrófagos, neutrófilos y células dendríticas, pero también células epiteliales y endoteliales.')
it('ms', INN, 'Indicá cuáles de los siguientes enunciados corresponden a características de la inmunidad innata.',
   'Responde igual ante infecciones repetidas; es la primera línea de defensa; es específica para estructuras comunes a grupos de microorganismos.',
   o=['Responde esencialmente de la misma manera ante infecciones repetidas', 'Proporciona las primeras líneas de defensa frente a microorganismos',
      'Aumenta en magnitud y capacidad con cada exposición al antígeno', 'Es específica para estructuras que son comunes a grupos de microorganismos relacionados',
      'Dentro de sus componentes se encuentran los fagocitos y los linfocitos T y B', 'Produce células de memoria para una siguiente respuesta'],
   c=[0, 1, 3], x='Los otros tres son rasgos de la adaptativa: crecer con cada exposición, tener linfocitos T y B y generar memoria.')
it('open', INN, 'Explicá cómo se vinculan la inmunidad innata y la adaptativa en una respuesta inmune.',
   'La innata no solo actúa primero: es la que decide si la adaptativa arranca y hacia dónde va. '
   'Las células dendríticas capturan el antígeno en el tejido y, al reconocer PAMP con sus receptores tipo Toll, maduran: expresan moléculas coestimuladoras (B7) y migran al ganglio. Un linfocito T virgen necesita esas dos señales, el antígeno en el MHC y la coestimulación, para activarse; sin la alarma innata, el encuentro termina en tolerancia. '
   'Además, las citoquinas innatas orientan la respuesta: la IL-12 de macrófagos y dendríticas lleva a perfil Th1. Y el complemento conecta con la respuesta B: el C3d unido al antígeno se une al CR2 (CD21) del linfocito B y actúa como segunda señal. '
   'La relación es recíproca: los anticuerpos activan el complemento por vía clásica y opsonizan para los fagocitos, y el IFN-γ de los Th1 potencia a los macrófagos.')
it('open', GEN, 'Definí respuesta humoral y respuesta celular. ¿Contra qué antígenos es la principal defensa la humoral, y por qué frente a virus o bacterias intracelulares es efectiva la celular?',
   'La humoral está mediada por anticuerpos que producen los linfocitos B y que circulan en sangre y secreciones. Es la defensa principal frente a microorganismos extracelulares y sus toxinas: los anticuerpos neutralizan, opsonizan y activan el complemento. '
   'La celular está mediada por linfocitos T. Los anticuerpos no pueden llegar a un microorganismo que vive dentro de una célula; los linfocitos T sí, porque reconocen los péptidos del patógeno que la propia célula expone en su MHC. '
   'Así, los CD8+ citotóxicos matan a la célula infectada y eliminan el reservorio, y los CD4+ Th1 activan al macrófago para que destruya lo que fagocitó y no pudo matar.')
it('open', GEN, 'Definí recombinación somática: finalidad, qué células la realizan y dónde ocurre.',
   'Es el reordenamiento al azar de los segmentos génicos V, D y J que codifican la región variable de los receptores de antígeno, catalizado por las recombinasas RAG-1 y RAG-2. A eso se suma la adición o eliminación de nucleótidos en las uniones. '
   'Su finalidad es generar la diversidad del repertorio: a partir de pocos cientos de segmentos se obtienen millones de especificidades distintas, cada una en un clon. '
   'Solo la realizan los linfocitos en desarrollo: los B en la médula ósea y los T en el timo.')
it('open', GEN, 'Detallá las principales características de la respuesta adaptativa. ¿De qué células dependen?',
   'Especificidad: cada clon reconoce un epitope. Diversidad: el repertorio total reconoce una variedad enorme de antígenos. Memoria: la segunda exposición genera una respuesta más rápida e intensa. Expansión clonal: los clones que reconocen el antígeno proliferan. Especialización: la respuesta se adapta al tipo de microorganismo. Contracción y homeostasis: terminada la infección, la mayoría de las células efectoras mueren. Tolerancia: no reacciona contra lo propio. '
   'Dependen de los linfocitos T y B, que son los únicos con receptores específicos de antígeno generados por recombinación somática, con la colaboración de las células presentadoras.')
it('open', GEN, 'Definí expansión clonal: finalidad, qué células la realizan y dónde ocurre.',
   'Es la proliferación de un linfocito que reconoció su antígeno específico, que da lugar a miles de células hijas con el mismo receptor, es decir a un clon. '
   'Su finalidad es que la respuesta pueda alcanzar a un patógeno que se multiplica rápidamente: en estado basal hay muy pocas células por especificidad. '
   'La realizan los linfocitos T y B tras activarse, y ocurre en los órganos linfoides secundarios: ganglios, bazo y MALT.')
it('open', LT, '¿Cuáles y cuántas son las moléculas presentadoras de antígeno clásicas? ¿Qué presentan, a qué células y qué células las expresan?',
   'Son dos: el MHC de clase I y el de clase II (en humanos, HLA). '
   'El MHC I presenta péptidos de proteínas sintetizadas en el citosol de la célula, propias o virales, a los linfocitos T CD8+. Lo expresan todas las células nucleadas, de modo que cualquier célula infectada por un virus puede ser reconocida. '
   'El MHC II presenta péptidos de proteínas captadas del exterior y degradadas en endosomas a los linfocitos T CD4+. Lo expresan las presentadoras profesionales: células dendríticas, macrófagos y linfocitos B. '
   'Ojo con una confusión frecuente: las moléculas presentadoras no son lo mismo que las células presentadoras.', ojo=OJC)
it('open', LT, '¿Qué es una célula presentadora de antígeno, cuál es su función y qué células pueden cumplirla?',
   'Es la célula que captura un antígeno, lo procesa en péptidos y los expone en su MHC junto con las moléculas coestimuladoras necesarias para activar a un linfocito T. '
   'Las profesionales son tres. Las células dendríticas son las únicas capaces de activar linfocitos T vírgenes y las que inician la respuesta. Los macrófagos presentan a linfocitos T efectores, que a cambio los activan para destruir lo que fagocitaron. Los linfocitos B presentan el antígeno que capturaron con su BCR a los T helper, para recibir su ayuda.')
it('open', LT, 'Mencioná las funciones principales de los linfocitos T helper, T citotóxicos, B y NK.',
   'T helper (CD4+): secretan citoquinas que orquestan la respuesta. Ayudan a los linfocitos B a producir anticuerpos y cambiar de isotipo, activan macrófagos (Th1), reclutan eosinófilos (Th2) o neutrófilos (Th17). '
   'T citotóxicos (CD8+): reconocen células infectadas o tumorales por su MHC I y las matan por perforinas y granzimas o por la vía Fas-FasL. '
   'B: reconocen antígeno nativo con su BCR y se diferencian en plasmocitos productores de anticuerpos y en células de memoria; también presentan antígeno. '
   'NK: linfocitos de la inmunidad innata que matan células infectadas o tumorales sin necesidad de reconocimiento específico, sobre todo las que perdieron el MHC I, y secretan IFN-γ.')
it('open', IG, '¿Cuál es la función del TCR y del BCR? Describí brevemente su estructura y cómo reconocen al antígeno.',
   'Ambos son los receptores de antígeno de los linfocitos y dan la especificidad de la respuesta. '
   'El BCR es una inmunoglobulina de membrana, IgM o IgD, con dos cadenas pesadas y dos livianas, asociada a Igα e Igβ, que son las que transmiten la señal porque la Ig tiene una cola citoplasmática muy corta. Reconoce al antígeno nativo, en su forma original, y puede unir proteínas, polisacáridos, lípidos o ácidos nucleicos. '
   'El TCR es un heterodímero de cadenas α y β (en una minoría de células, γ y δ), asociado al complejo CD3 que transmite la señal. Reconoce solo péptidos procesados y presentados en el MHC de otra célula. '
   'Esa diferencia es la clave: el linfocito B ve la forma del antígeno; el T ve un fragmento lineal dentro de un MHC.')
it('open', LT, '¿A qué se denomina inmunofenotipo? ¿Qué utilidad tienen los distintos marcadores de membrana?',
   'Es el perfil de moléculas de superficie que identifica a un tipo celular, nombradas con el sistema CD («cluster of differentiation»). Se determina con anticuerpos monoclonales marcados, habitualmente por citometría de flujo. '
   'Permite identificar y contar poblaciones: CD3 para todos los linfocitos T, CD4 para helpers, CD8 para citotóxicos, CD19 y CD20 para B, CD16 y CD56 para NK. '
   'Sus usos son clínicos: el recuento de CD4 para seguir la infección por VIH, la clasificación de leucemias y linfomas, el diagnóstico de inmunodeficiencias, y la elección de dianas para terapias, como el rituximab contra CD20.')
mc(LT, 'Los linfocitos T colaboradores son:', ['CD3+, CD8+, CD4+', 'CD3+, CD8−, CD4+', 'CD3+, CD8+, CD4−', 'CD3−, CD8−, CD4+'], 1,
   'Todo linfocito T expresa CD3, y los helpers maduros son CD4+ y CD8−. Las células doble positivas existen solo como etapa intermedia en el timo.')
# ---------- Clases 3 y 4 ----------
it('open', IG, '¿A qué se denomina gammaglobulina? ¿Son sinónimos inmunoglobulina y anticuerpo? Justificá.',
   'Gammaglobulina es el nombre que viene de la electroforesis de proteínas séricas: la mayoría de los anticuerpos migran en la fracción gamma. En farmacia, además, se llama así al preparado de inmunoglobulinas humanas que se usa en inmunización pasiva. '
   'No son estrictamente sinónimos. Inmunoglobulina es la familia de moléculas por su estructura, incluida la que está de receptor en la membrana del linfocito B; anticuerpo es la inmunoglobulina considerada por su función, es decir la que se une específicamente a un antígeno. En la práctica se usan como equivalentes, pero toda Ig secretada contra un antígeno es un anticuerpo, y una Ig de membrana es un receptor, no un anticuerpo circulante.')
it('open', IG, '¿Qué porciones de las inmunoglobulinas participan en el reconocimiento antigénico y cuáles median las funciones efectoras?',
   'El reconocimiento lo hace el fragmento Fab, y dentro de él los dominios variables de la cadena pesada y la liviana, en particular las regiones hipervariables (CDR), que forman el sitio de unión al antígeno. '
   'Las funciones efectoras dependen del fragmento Fc, formado por los dominios constantes de las cadenas pesadas: es lo que se une a los receptores Fc de fagocitos, NK y mastocitos, lo que activa el complemento por C1q y lo que permite atravesar la placenta. '
   'Por eso el isotipo, que lo define la región constante de la cadena pesada, decide qué hace el anticuerpo una vez que se unió.')
it('open', IG, 'Indicá a qué isotipo corresponde cada función: inmunidad de mucosas, receptor de B vírgenes, hipersensibilidad inmediata, activación del complemento, opsonización, inmunidad neonatal y citotoxicidad dependiente de anticuerpos.',
   'Inmunidad de mucosas: IgA secretora. '
   'Receptor antigénico de linfocitos B vírgenes: IgM e IgD de membrana. '
   'Hipersensibilidad inmediata: IgE, unida a los receptores FcεRI de mastocitos y basófilos. '
   'Activación del complemento: IgM, la más eficiente por ser pentamérica, e IgG. '
   'Opsonización: IgG. '
   'Inmunidad neonatal: IgG, que atraviesa la placenta, y la IgA de la leche materna. '
   'Citotoxicidad celular dependiente de anticuerpos (ADCC): IgG, reconocida por el CD16 de las NK.')
it('open', IG, 'Definí determinante antigénico o epitope. ¿En qué se diferencian los conformacionales, los lineales y los neoantigénicos?',
   'El epitope es la porción concreta del antígeno que se une al sitio de combinación de un anticuerpo o a un TCR. Una misma proteína tiene muchos epitopes. '
   'Lineal o secuencial: aminoácidos contiguos en la secuencia; se conserva aunque la proteína se desnaturalice, y es el tipo que ven los linfocitos T. '
   'Conformacional o tridimensional: aminoácidos alejados en la secuencia pero próximos por el plegamiento; se pierde al desnaturalizar, y solo lo reconocen los anticuerpos. '
   'Neoantigénico: aparece por un cambio en la molécula, como la proteólisis, una modificación postraduccional o una mutación, y no existía en la proteína nativa.')
vf(IG, 'Los dominios N-terminales de las cadenas pesadas y livianas forman regiones variables, que difieren entre anticuerpos de distinta especificidad.', True,
   'Esos dominios variables forman el sitio de unión, y su secuencia es lo que distingue un anticuerpo de otro.')
vf(IG, 'Los anticuerpos se clasifican en distintos isotipos según las diferencias en las regiones constantes de las cadenas pesadas.', True,
   'La región constante de la pesada define IgM, IgD, IgG, IgA e IgE, y con eso las funciones efectoras.')
vf(IG, 'Los antígenos son sustancias que se unen de forma específica a anticuerpos (y BCR) o a receptores antigénicos de los linfocitos T.', True,
   'Es la definición de antígeno, que no exige capacidad de inducir respuesta: esa es la del inmunógeno.')
vf(IG, 'Las funciones efectoras de los anticuerpos las desencadenan los que tienen antígeno unido, no las Ig libres.', True,
   'Al unirse al antígeno los anticuerpos se agrupan y exponen varios Fc juntos, que es lo que activa C1q y los receptores Fc. Así se evita que las Ig circulantes activen el complemento todo el tiempo.')
it('open', MO, '¿Qué es un anticuerpo monoclonal? Indicá algunas aplicaciones.',
   'Es un anticuerpo homogéneo, todas sus moléculas idénticas y dirigidas contra un único epitope, producido por un solo clon. Clásicamente se obtiene con la técnica del hibridoma: se fusiona un linfocito B productor con una célula de mieloma, que lo vuelve inmortal. '
   'Aplicaciones: diagnóstico (inmunoensayos, tests de embarazo, citometría, inmunohistoquímica), investigación y, sobre todo, terapéutica: oncología (trastuzumab, rituximab), enfermedades autoinmunes (anti-TNF como infliximab y adalimumab), inmunosupresión en trasplante (basiliximab) y profilaxis antiinfecciosa (palivizumab contra el virus sincicial respiratorio).')
it('open', IG, '¿Por qué las proteínas se clasifican como antígenos T dependientes?',
   'Porque pueden procesarse y presentarse en el MHC II. El linfocito B que reconoció la proteína con su BCR la endocita, la degrada y presenta sus péptidos a un linfocito T helper que reconoce ese mismo antígeno. El T le devuelve ayuda, a través de CD40L y citoquinas. '
   'Sin esa ayuda no hay cambio de isotipo, maduración de afinidad ni memoria duradera. Los polisacáridos y lípidos no pueden presentarse en el MHC II, y por eso dan respuestas T independientes, de predominio IgM y sin memoria.')
it('ms', IG, 'Indicá cuáles de los siguientes enunciados corresponden a una respuesta T dependiente.',
   'Cambio de isotipo; requiere T CD4+; genera B de memoria; el antígeno debe poder procesarse y presentarse.',
   o=['Son generadas por antígenos no proteicos como polisacáridos y lípidos', 'Genera una respuesta de anticuerpos con cambio de isotipo',
      'Se requieren linfocitos T CD4+ que desempeñan una función esencial en la activación de los linfocitos B', 'Se produce la generación de linfocitos B de memoria',
      'Los antígenos que la producen deben poder ser degradados y sus fragmentos presentados a los linfocitos T'],
   c=[1, 2, 3, 4], x='El primero describe justamente la respuesta T independiente.')
it('open', GEN, 'Los órganos linfáticos se clasifican en primarios y secundarios. Indicá cuáles son y qué ocurre en cada grupo.',
   'Primarios o centrales: la médula ósea y el timo. Ahí se generan y maduran los linfocitos: los B en la médula, los T en el timo. Ocurren la recombinación somática y la selección, que elimina o inactiva los clones autorreactivos, y los linfocitos salen vírgenes. '
   'Secundarios o periféricos: ganglios linfáticos, bazo y tejido linfoide asociado a mucosas (MALT: amígdalas, placas de Peyer). Ahí llegan los antígenos y los linfocitos vírgenes los encuentran: ocurren la activación, la expansión clonal, la diferenciación en efectores y memoria, el cambio de isotipo y la maduración de la afinidad en los centros germinales.')
it('open', HS, '¿Por qué pueden generarse clones autorreactivos durante la maduración de los linfocitos en los órganos linfáticos centrales?',
   'Porque la recombinación somática es aleatoria: el mecanismo que produce la diversidad no sabe qué es propio y qué es ajeno, así que inevitablemente genera receptores capaces de reconocer autoantígenos. '
   'Por eso existe la tolerancia central: en el timo y la médula se presentan autoantígenos, y los clones que los reconocen con alta afinidad se eliminan por apoptosis (selección negativa), editan su receptor o, en el caso de los T, se desvían a T reguladores. El factor AIRE permite que el timo exprese proteínas de otros tejidos. '
   'La selección no es perfecta y algunos clones escapan; para eso está la tolerancia periférica, con anergia por falta de coestimulación, supresión por T reguladores y deleción.')
it('open', LT, '¿A qué se denomina procesamiento antigénico? ¿Cuál es su finalidad, cuántos tipos hay y qué células realizan cada uno?',
   'Es la degradación de las proteínas antigénicas en péptidos y su carga en las moléculas del MHC, para que puedan ser reconocidos por los linfocitos T. '
   'Hay dos vías principales. La citosólica o endógena: las proteínas del citosol, por ejemplo virales, se degradan en el proteasoma, los péptidos entran al retículo por los transportadores TAP y se cargan en el MHC I. La hacen todas las células nucleadas, y lleva a la activación de los CD8+. '
   'La endocítica o exógena: las proteínas captadas del exterior se degradan en endosomas y lisosomas y se cargan en el MHC II, después de que se libera la cadena invariante (Ii). La hacen las presentadoras profesionales y lleva a los CD4+. '
   'Existe además la presentación cruzada: las células dendríticas pueden cargar en MHC I antígenos que captaron del exterior, lo que permite activar CD8+ contra virus o tumores que no infectan a la propia dendrítica.')
# ---------- Clase 5 ----------
it('open', IG, 'Describí brevemente la activación de los linfocitos B mediada por los linfocitos T helper.',
   'El linfocito B reconoce el antígeno proteico nativo con su BCR, lo endocita, lo degrada y presenta sus péptidos en el MHC II. '
   'Un T helper, activado previamente por una célula dendrítica contra el mismo antígeno, reconoce ese complejo péptido-MHC II con su TCR en el borde entre la zona T y el folículo del ganglio. '
   'El T helper le da al B dos señales: el contacto CD40L–CD40 y citoquinas. Con eso el B prolifera, cambia de isotipo según la citoquina (por ejemplo, IL-4 hacia IgE), forma centros germinales donde madura la afinidad por hipermutación somática, y se diferencia en plasmocitos de vida larga y en linfocitos B de memoria. '
   'El punto fino es que el B y el T reconocen el mismo antígeno pero distintos epitopes: el B un epitope nativo, el T un péptido. Es el principio de las vacunas conjugadas.')
vf(LT, 'Los linfocitos T vírgenes se activan en los tejidos linfáticos periféricos y se diferencian en linfocitos efectores y de memoria.', True,
   'Circulan entre sangre y órganos linfoides secundarios, donde las dendríticas les presentan el antígeno.')
vf(LT, 'Los linfocitos T vírgenes necesitan ser activados por células dendríticas.', True,
   'Son las únicas presentadoras con suficiente coestimulación para activar un T virgen; macrófagos y linfocitos B activan a T ya diferenciados.')
vf(LT, 'El CD28 emite señales que potencian varias respuestas, como la diferenciación de los linfocitos T en células efectoras y de memoria.', True,
   'Es la segunda señal: el CD28 del T se une a B7 (CD80/CD86) de la presentadora. Sin ella el T queda anérgico.')
vf(IG, 'Una respuesta humoral requiere de los linfocitos T CD8+, que desempeñan una función esencial en la activación de los linfocitos B.', False,
   'Los que ayudan al B son los T CD4+ helper. Los CD8+ son citotóxicos y se encargan de las células infectadas.')
it('open', LT, 'Completá qué linfocito interviene: (a) potenciar a los fagocitos para que destruyan lo ingerido; (b) la respuesta a microorganismos que se replican en el citoplasma; (c) la respuesta a helmintos con IgE y eosinófilos.',
   '(a) Linfocitos T CD4+ Th1, por el IFN-γ que activa al macrófago. '
   '(b) Linfocitos T CD8+ citotóxicos, que reconocen los péptidos del patógeno en el MHC I de la célula infectada. '
   '(c) Linfocitos T CD4+ Th2: la IL-4 induce el cambio de isotipo a IgE y la IL-5 activa a los eosinófilos.')
it('open', LT, 'La diferenciación de los T CD4+ vírgenes en Th1 y Th2 está controlada por citoquinas. Detallá cuáles.',
   'Hacia Th1: la IL-12 de macrófagos y células dendríticas, reforzada por el IFN-γ. El factor de transcripción es T-bet. Los Th1 producen IFN-γ y combaten patógenos intracelulares. '
   'Hacia Th2: la IL-4. El factor de transcripción es GATA-3. Los Th2 producen IL-4, IL-5 e IL-13 y combaten helmintos; también median la alergia. '
   'Cada perfil se refuerza a sí mismo e inhibe al otro: el IFN-γ frena a los Th2 y la IL-4 frena a los Th1.')
it('ms', IG, 'Marcá cuáles de los siguientes ítems ocurren en una respuesta humoral contra antígenos T dependientes.',
   'La dendrítica presenta al T virgen; el Th activado reconoce el péptido en el B; la colaboración genera memoria, cambio de isotipo y mayor afinidad.',
   o=['Una célula dendrítica presenta un péptido antigénico al linfocito T virgen', 'El linfocito Th1 secreta interferón gamma',
      'El linfocito Th2 activado reconoce con su TCR al péptido antigénico presentado por el linfocito B',
      'La colaboración del Th2 permite la generación de B de memoria, el cambio de isotipo y la producción de anticuerpos de mayor afinidad'],
   c=[0, 2, 3], x='Que el Th1 secrete IFN-γ es cierto, pero es parte de la respuesta celular, no de la cooperación T-B.')
mc(IG, 'Las respuestas humorales son útiles para:', ['Eliminación de bacterias de vida extracelular', 'Neutralización de virus', 'Neutralización de toxinas bacterianas', 'Todas son correctas'], 3,
   'Las tres son correctas. Los anticuerpos neutralizan al virus libre, antes de que entre a la célula, impidiendo que se una a su receptor; lo que no pueden hacer es alcanzar al virus una vez que está dentro de la célula. El archivo de la alumna marcaba como falsa la neutralización de virus, y es un error.', ojo=OJC)
mc(LT, '¿Cuál de los siguientes eventos NO ocurre durante una respuesta adaptativa T dependiente?', ['Expansión clonal', 'Diferenciación en células efectoras y de memoria', 'Maduración de la afinidad de los anticuerpos', 'Diferenciación de linfocitos T citotóxicos'], 3,
   'La «respuesta T dependiente» se refiere a la producción de anticuerpos con ayuda de los T helper; la diferenciación de citotóxicos pertenece a la respuesta celular.')
mc(LT, 'Frente a una infección viral aguda, la inmunidad celular permite:', ['Prevenir la infección del virus a la célula', 'Neutralizar al virus libre', 'Eliminar a la célula infectada'], 2,
   'Prevenir la infección y neutralizar el virus libre es tarea de los anticuerpos. La celular actúa cuando el virus ya está adentro, matando a la célula infectada.')
mc(LT, 'La citotoxicidad por apoptosis vía perforinas y granzimas la realizan:', ['Células NK y linfocitos T CD8+', 'Células NK y linfocitos Th1', 'Fagocitos'], 0,
   'Las perforinas forman poros en la membrana de la célula blanco y las granzimas entran y activan las caspasas. Es el mecanismo común de NK y CD8+.')
# ---------- Clase 6 ----------
vf(CO, 'Las proteínas del complemento son proteínas plasmáticas que normalmente están inactivas.', True,
   'Circulan como cimógenos, precursores inactivos que se activan por proteólisis en cascada.')
vf(CO, 'En la activación del complemento, la proteólisis secuencial de proteínas genera enzimas con actividad proteolítica.', True,
   'Cada paso activa a la enzima siguiente, y eso amplifica la señal: pocas moléculas iniciales generan muchísimo C3b.')
vf(CO, 'La vía de las lectinas se activa por ciertos isotipos de anticuerpos unidos a antígenos.', False,
   'La activa la MBL (lectina ligadora de manosa) al unirse a manosas terminales de la superficie microbiana. La que depende de anticuerpos es la vía clásica.')
vf(CO, 'La vía clásica se activa sobre la superficie de las células microbianas en ausencia de anticuerpos.', False,
   'La vía clásica empieza cuando C1q se une a la porción Fc de anticuerpos (IgM o IgG) que ya están unidos al antígeno. La que se activa sin anticuerpos sobre la superficie microbiana es la alternativa.')
vf(CO, 'Las vías alternativa y de las lectinas son mecanismos efectores de la inmunidad innata, y la vía clásica es un mecanismo efector de la inmunidad humoral adaptativa.', True,
   'La clásica es la única que necesita anticuerpos para activarse.')
mc(CO, 'Las tres vías de activación del complemento se diferencian en:', ['La composición del complejo de ataque a la membrana', 'El tipo de anafilotoxinas que se generan', 'El tipo de opsoninas que se generan', 'Cómo se activan y se llega a formar la C3 convertasa'], 3,
   'Las tres convergen en el C3: desde ahí todo es común, con el mismo C3b como opsonina, las mismas C3a y C5a como anafilotoxinas y el mismo MAC (C5b-C9). Lo único que cambia es el disparo inicial y la C3 convertasa: C4b2a en la clásica y la de lectinas, C3bBb en la alternativa.')
it('open', CO, 'Describí cómo interviene el complemento en: eliminación de complejos inmunes, fagocitosis, activación de linfocitos B, activación de mastocitos, inflamación y lisis de microorganismos.',
   'Complejos inmunes: el C3b se une a los complejos antígeno-anticuerpo y los mantiene solubles; los eritrocitos los capturan por su receptor CR1 y los llevan al hígado y el bazo para su eliminación. '
   'Fagocitosis: el C3b actúa como opsonina; los fagocitos lo reconocen con CR1 y lo ingieren mucho más eficientemente. '
   'Linfocitos B: el C3d, fragmento del C3b, queda unido al antígeno y se une al CR2 (CD21) del linfocito B, que funciona como correceptor y baja el umbral de activación. '
   'Mastocitos e inflamación: las anafilotoxinas C3a y C5a activan a los mastocitos, que liberan histamina, aumentan la permeabilidad vascular y, la C5a sobre todo, atraen neutrófilos. '
   'Lisis: el C5b inicia el ensamble de C6, C7, C8 y C9 en el complejo de ataque a la membrana, un poro que causa la lisis osmótica. Es especialmente importante contra Neisseria.')
it('open', CO, '¿Cuál es la finalidad de que exista una regulación de la activación del complemento? ¿Cuáles son los mecanismos reguladores?',
   'Que el complemento ataque al microorganismo y no a las células propias: el C3b se une a cualquier superficie cercana, y sin control la cascada destruiría los tejidos del huésped. Por eso las células propias expresan proteínas reguladoras que los microbios no tienen. '
   'Los mecanismos actúan en los tres niveles, y todos son reguladores. En el inicio, el inhibidor de C1 (C1-INH) frena la activación de C1r y C1s. En las convertasas, el DAF (CD55), el CR1, la MCP y el factor H aceleran la disociación de las C3 y C5 convertasas, y el factor I degrada C3b y C4b. En el final, el CD59 impide que se forme el complejo de ataque a la membrana. '
   'Su déficit enferma: la falta de C1-INH da el angioedema hereditario, y la de CD55 y CD59, la hemoglobinuria paroxística nocturna.')
it('open', INN, 'Describí la función de las citoquinas proinflamatorias, quimioquinas, anafilotoxinas y moléculas de adhesión durante un proceso inflamatorio.',
   'Citoquinas proinflamatorias (TNF, IL-1, IL-6): las liberan macrófagos y mastocitos ante los PAMP. Activan el endotelio para que exprese moléculas de adhesión, inducen fiebre y la síntesis hepática de proteínas de fase aguda. '
   'Quimioquinas (como la IL-8): forman un gradiente que guía la migración de los leucocitos desde la sangre al foco, y activan las integrinas del leucocito para que se adhiera firmemente. '
   'Anafilotoxinas (C3a, C5a): aumentan la permeabilidad vascular y contraen el músculo liso, activan mastocitos y la C5a es quimiotáctica para neutrófilos. '
   'Moléculas de adhesión: las selectinas median el rodamiento del leucocito sobre el endotelio, y las integrinas, al unirse a ICAM y VCAM, la adhesión firme previa a la transmigración.')
it('ms', INN, 'Relacioná cada función con su mediador: dirigir la migración leucocitaria; aumentar la permeabilidad vascular y contraer el músculo liso; aumentar la expresión de moléculas de adhesión endotelial; aumentar la eficiencia de la fagocitosis.',
   'Quimioquinas; anafilotoxinas; citoquinas proinflamatorias; opsoninas.',
   o=['Migración leucocitaria → quimioquinas', 'Permeabilidad vascular y contracción del músculo liso → anafilotoxinas',
      'Expresión de moléculas de adhesión endotelial → citoquinas proinflamatorias', 'Eficiencia de la fagocitosis → opsoninas',
      'Migración leucocitaria → opsoninas'], c=[0, 1, 2, 3], x='La única asociación incorrecta es la última: las opsoninas marcan al microbio para la fagocitosis, no guían la migración.')
mc(INN, 'En la destrucción de los microbios fagocitados está implicada:', ['La acción de enzimas lisosomales', 'La producción de especies reactivas del oxígeno (estallido respiratorio)', 'La generación de intermediarios reactivos del nitrógeno, en especial óxido nítrico', 'Todos los ítems anteriores'], 3,
   'Las tres actúan en el fagolisosoma. El estallido respiratorio depende de la NADPH oxidasa, cuyo déficit causa la enfermedad granulomatosa crónica.')
mc(INN, 'Las moléculas de adhesión intervienen en:', ['Tránsito leucocitario', 'Respuesta inflamatoria', 'Ingreso de linfocitos a ganglios linfáticos y bazo', 'Activación celular', 'Todas las anteriores son correctas'], 4,
   'También estabilizan la sinapsis inmunológica entre el linfocito T y la presentadora: por ejemplo LFA-1 con ICAM-1.')
it('open', INN, '¿Qué componentes de la inmunidad innata y adaptativa responden ante una exotoxina proteica, un virus, una bacteria extracelular, una bacteria intracelular y un helminto?',
   'Exotoxina proteica: lo decisivo son los anticuerpos neutralizantes (IgG), con ayuda de los T helper; la innata aporta poco. Es el fundamento de los toxoides. '
   'Virus: en la innata, interferones de tipo I y células NK; en la adaptativa, anticuerpos que neutralizan al virus libre y linfocitos T CD8+ que matan a la célula infectada. '
   'Bacteria extracelular: en la innata, complemento, neutrófilos y macrófagos; en la adaptativa, anticuerpos opsonizantes y activadores del complemento y Th17 que reclutan neutrófilos. '
   'Bacteria intracelular: en la innata, macrófagos y NK, que producen IFN-γ; en la adaptativa, Th1 que activan al macrófago y CD8+. '
   'Helminto: en la innata, eosinófilos y mastocitos; en la adaptativa, Th2, IgE y la IL-5 que activa a los eosinófilos.')
# ---------- Inmunización (integrador) ----------
it('open', IZ, '¿Qué diferencias hay entre inmunización activa y pasiva? ¿Cómo se logra cada una?',
   'En la activa el propio sistema inmune produce la respuesta: tarda días a semanas en instalarse pero genera memoria y dura años. Es natural cuando se padece la infección y artificial cuando se aplica una vacuna. '
   'En la pasiva se transfieren anticuerpos ya formados: la protección es inmediata pero dura semanas, hasta que se degradan, y no genera memoria. Es natural cuando pasan de la madre al hijo (IgG por la placenta, IgA por el calostro y la leche) y artificial cuando se administra una gammaglobulina o un suero.')
it('open', IZ, '¿Qué diferencia hay entre una gammaglobulina hiperinmune y una estándar? ¿Cómo se obtiene cada una y para qué se usan?',
   'Las dos son preparados de IgG obtenidos del plasma de donantes. La estándar o polivalente sale de un pool de miles de donantes sanos: tiene el repertorio de anticuerpos de la población general y se usa como reemplazo en inmunodeficiencias humorales, en ciertas enfermedades autoinmunes y en la profilaxis de hepatitis A y sarampión. '
   'La hiperinmune o específica sale de donantes seleccionados por tener títulos altos contra un agente determinado, porque se vacunaron o tuvieron la infección. Se usa en la profilaxis posexposición: antitetánica, antirrábica, anti hepatitis B y antivaricela.')
it('open', IZ, '¿Qué diferencias hay entre primovacunación, refuerzo y revacunación?',
   'Primovacunación: la dosis o serie de dosis inicial que se aplica a una persona susceptible para lograr la inmunidad. '
   'Refuerzo: una dosis adicional, tiempo después, para reactivar la memoria y prolongar la protección, como la dT cada diez años. '
   'Revacunación: volver a aplicar una vacuna a quien ya la recibió, porque la primera no generó respuesta suficiente o porque la inmunidad se perdió.')
it('open', IZ, '¿Qué es un adyuvante, cuáles se usan en humanos y cómo se relaciona con la vía de administración?',
   'Es una sustancia que se administra con el antígeno para potenciar de manera inespecífica la respuesta. Actúa por dos mecanismos: forma un depósito que libera el antígeno lentamente y mantiene la exposición, y activa la inmunidad innata, lo que aumenta la captación por las presentadoras y la coestimulación. Permite usar menos antígeno y menos dosis, y es indispensable en las vacunas de subunidades o recombinantes, que son poco inmunógenas solas. '
   'En humanos el clásico son las sales de aluminio (hidróxido y fosfato); también hay emulsiones (MF59), el AS04, que combina aluminio con MPL, saponinas y liposomas. '
   'Relación con la vía: las vacunas con adyuvante de aluminio se aplican por vía intramuscular profunda. En el tejido subcutáneo o en la dermis provocan irritación, granulomas o abscesos estériles.')
it('open', IZ, '¿Qué es una vacuna combinada y una conjugada? ¿Qué ventajas tiene cada una? Dá ejemplos del calendario.',
   'Combinada: reúne en una sola aplicación antígenos de varios agentes o de varios serotipos. Ventajas: menos pinchazos, más adherencia al calendario, menos visitas. Ejemplos: quíntuple o pentavalente (DTP + Hib + hepatitis B), triple viral (sarampión, rubéola, paperas), triple bacteriana. '
   'Conjugada: el polisacárido capsular de la bacteria se une covalentemente a una proteína transportadora. Ventaja: los polisacáridos solos dan una respuesta T independiente, sin memoria y que no funciona en menores de 2 años; al conjugarlos, el linfocito B que reconoce el polisacárido presenta los péptidos de la proteína al T helper y obtiene su ayuda, con lo que la respuesta pasa a ser T dependiente, con IgG y memoria, incluso en lactantes. Ejemplos: Hib, antineumocócica conjugada y antimeningocócica conjugada. '
   'Ojo: la antigripal no es una vacuna conjugada.', ojo=OJC)
it('open', IZ, '¿Cuál es el intervalo mínimo entre la administración de dos vacunas? ¿Y entre una inmunoglobulina y una vacuna? ¿De qué depende?',
   'Entre vacunas depende de si son inactivadas o vivas atenuadas. Las inactivadas se pueden aplicar juntas o con cualquier intervalo, en sitios distintos. Una inactivada con una viva, también. Dos vivas atenuadas parenterales se dan el mismo día o separadas al menos cuatro semanas, porque la primera puede inducir interferones que interfieran con la replicación de la segunda. '
   'Entre inmunoglobulina y vacuna el problema es solo con las vivas atenuadas, que necesitan replicarse: los anticuerpos administrados las neutralizarían. Si va primero la vacuna viva, se espera al menos dos semanas para dar la gammaglobulina; si va primero la gammaglobulina, hay que esperar unos tres meses o más según la dosis para la vacuna viva. '
   'Con las inactivadas no hay interferencia, y de hecho se aplican juntas en la profilaxis posexposición: hepatitis B, tétanos, rabia.')
it('open', IZ, '¿Cómo se procede cuando un esquema de vacunación fue interrumpido?',
   'Se continúa con las dosis que faltan, sin importar el tiempo que pasó desde la última: el esquema no se reinicia. '
   'El motivo es inmunológico: las dosis recibidas ya generaron memoria, y la dosis siguiente actúa como refuerzo de esa memoria aunque llegue tarde. Lo que sí importa es que estén documentadas; si no hay registro, se considera a la persona no vacunada.')
it('open', IZ, '¿Por qué la triple viral no está indicada antes de los 6 meses? ¿Por qué esa restricción no rige para las vacunas contra hepatitis A y B?',
   'Porque el lactante pequeño tiene IgG materna que pasó por la placenta, y esos anticuerpos neutralizan a los virus vivos atenuados de la vacuna antes de que puedan replicarse, de modo que la vacuna fracasa. Por eso la triple viral se da al año, cuando los anticuerpos maternos ya desaparecieron. '
   'La de hepatitis B es recombinante, de un antígeno proteico de superficie, y la de hepatitis A es de virus inactivado: no necesitan replicarse, así que los anticuerpos maternos no las anulan. De hecho, la de hepatitis B se aplica en las primeras doce horas de vida.')
it('open', IZ, '¿Qué diferencia hay entre una toxina y un toxoide? ¿Por qué la toxina tetánica no genera inmunidad natural?',
   'La toxina es la proteína que produce la bacteria y que causa la enfermedad. El toxoide es esa misma toxina inactivada por tratamiento químico o físico, típicamente con formaldehído: pierde la toxicidad pero conserva la inmunogenicidad, de modo que induce anticuerpos que neutralizan la toxina verdadera. Así son las vacunas antitetánica y antidiftérica. '
   'La toxina tetánica es tan potente que la cantidad que causa la enfermedad es menor que la necesaria para inducir una respuesta inmune protectora. Por eso haber tenido tétanos no protege, y quien se recupera debe vacunarse igual.')
it('open', IZ, '¿Qué diferencias hay entre la vacuna antipoliomielítica oral (Sabin) y la inactivada (Salk)?',
   'La Sabin u OPV es de virus vivos atenuados y se da por vía oral. Se replica en el intestino, así que además de IgG genera IgA secretora local, que bloquea la infección y la transmisión. Contras: es una vacuna viva, contraindicada en inmunocomprometidos y sus convivientes, y muy raramente puede revertir a la forma virulenta. '
   'La Salk o IPV es de virus inactivados y se da por vía intramuscular. Genera anticuerpos circulantes que protegen de la parálisis pero con poca inmunidad de mucosas. Es segura en inmunocomprometidos. '
   'Argentina pasó a un esquema solo con IPV. Ojo: la Sabin es una vacuna de virus, no de bacteria, como dice por error el archivo de la alumna.', ojo=OJC)
it('open', IZ, '¿Qué diferencias hay entre la triple bacteriana (DTP) y la doble bacteriana (dT)? ¿Cuándo se aplica cada una?',
   'La DTP protege contra difteria, tétanos y tos convulsa, y se usa en la infancia: como parte de la quíntuple, en refuerzos y al ingreso escolar. La versión acelular (dTpa) se usa en adolescentes, embarazadas y personal de salud. '
   'La dT protege solo contra difteria y tétanos, y se usa en adultos: un refuerzo cada diez años de por vida, y en el manejo de heridas con riesgo de tétanos. '
   'La razón de sacar el componente pertussis celular en mayores de siete años es que da más efectos adversos con la edad.')
it('open', IZ, 'Las vacunas de gérmenes vivos atenuados están contraindicadas en embarazadas e inmunocomprometidos. Del calendario, ¿cuáles son?',
   'BCG (bacteria viva atenuada), triple viral y doble viral (sarampión, rubéola, paperas), varicela, fiebre amarilla, fiebre hemorrágica argentina (Candid#1), rotavirus y la Sabin oral donde todavía se usa. '
   'El archivo de la alumna respondía solo la Sabin, y es incompleto: es la pregunta donde más fácil se pierden puntos.', ojo=OJC)
it('open', IZ, '¿Por qué es importante generar inmunidad de mucosas en vacunas como la de rotavirus o la antipoliomielítica oral?',
   'Porque la puerta de entrada de esos agentes es la mucosa intestinal, y la defensa más eficaz ahí es la IgA secretora, que neutraliza al microorganismo en la luz antes de que invada. '
   'Las vacunas que se dan por mucosa y se replican en ella, como la de rotavirus o la Sabin, generan esa IgA local. Las parenterales generan sobre todo IgG circulante, que protege de la enfermedad invasiva pero frena poco la colonización y la transmisión.')

n_items = len(items) - n0

# ---------- Temas nuevos ----------
T = [
 {'t': CO, 'tit': 'Vías de activación, convertasas, funciones y regulación',
  'p': ['El complemento es un conjunto de proteínas plasmáticas que circulan como cimógenos inactivos y se activan en cascada: cada enzima activa a la siguiente, y eso amplifica enormemente la señal. Sus funciones son opsonizar, inflamar y lisar, y es a la vez un mecanismo innato y un efector de los anticuerpos.',
        'Hay tres vías de activación, que difieren solo en el disparo inicial. La clásica empieza cuando el C1q se une al Fc de anticuerpos IgM o IgG que ya están unidos al antígeno; sus proteasas C1r y C1s cortan C4 y C2, y se forma la C3 convertasa C4b2a. La de las lectinas la dispara la MBL al unirse a manosas microbianas; sus proteasas MASP-1 y MASP-2 hacen lo mismo que C1, y desemboca en la misma C4b2a. La alternativa empieza cuando el C3, que se hidroliza espontáneamente a baja tasa, se deposita sobre una superficie microbiana; con el factor B forma la convertasa C3bBb.',
        'Desde el C3 las tres vías son idénticas. La C3 convertasa corta el C3 en C3a, que es una anafilotoxina, y C3b, que es la opsonina principal. El C3b que se suma a la C3 convertasa la transforma en C5 convertasa, que corta el C5 en C5a, la anafilotoxina más potente y quimiotáctica para neutrófilos, y C5b.',
        'El C5b inicia la vía terminal: reúne C6, C7, C8 y varias moléculas de C9 en el complejo de ataque a la membrana, un poro que lisa la célula por entrada de agua. Es la vía clave contra Neisseria, y por eso los déficits de los componentes terminales predisponen a meningococcemia recurrente.',
        'Funciones: opsonización por C3b, reconocido por CR1 de los fagocitos; inflamación por C3a y C5a, que activan mastocitos y aumentan la permeabilidad vascular; quimiotaxis de neutrófilos por C5a; lisis por el complejo de ataque; eliminación de complejos inmunes, que el C3b mantiene solubles y los eritrocitos transportan por CR1; y coestimulación del linfocito B, por el C3d unido al antígeno que se une al CR2 (CD21).',
        'Regulación: las células propias expresan proteínas que los microbios no tienen. El C1-INH inhibe C1r, C1s y las MASP; el DAF (CD55), la MCP (CD46), el CR1 y el factor H desarman las convertasas; el factor I degrada C3b y C4b; el CD59 impide que se forme el complejo de ataque. Su déficit enferma: sin C1-INH aparece el angioedema hereditario; sin CD55 y CD59, la hemoglobinuria paroxística nocturna.',
        'Los déficits de los componentes tempranos de la vía clásica (C1q, C2, C4) se asocian a lupus, porque fallan en eliminar complejos inmunes y células apoptóticas. Los de C3 dan infecciones bacterianas piógenas graves y recurrentes.']},
 {'t': ID, 'tit': 'Primarias y secundarias: clasificación, ejemplos y tratamiento',
  'p': ['Una inmunodeficiencia es un estado en que el sistema inmune no cumple su función protectora. El signo cardinal son las infecciones: más frecuentes, más graves, más prolongadas, por gérmenes poco habituales u oportunistas, y que responden mal al tratamiento. También aumentan el riesgo de cáncer y, paradójicamente, de autoinmunidad.',
        'Se clasifican en primarias, que son congénitas y en general hereditarias (hoy se llaman errores innatos de la inmunidad), y secundarias o adquiridas, que son mucho más frecuentes.',
        'Las primarias se manifiestan temprano: alrededor del 40 % se diagnostica en el primer año de vida. Son más frecuentes en varones en la infancia porque varias se heredan ligadas al X. El tipo de infección orienta al componente afectado: los déficits de anticuerpos dan infecciones bacterianas respiratorias recurrentes por gérmenes encapsulados; los de linfocitos T, infecciones virales, fúngicas y oportunistas; los de fagocitos, abscesos por estafilococo y hongos; los del complemento terminal, infecciones por Neisseria.',
        'Ejemplos que conviene saber. La inmunodeficiencia combinada severa afecta a los linfocitos T y, por falta de ayuda, también a los B: es una urgencia inmunológica, mortal sin trasplante de médula. La agammaglobulinemia ligada al X (de Bruton), por un defecto de la tirosina quinasa BTK, impide la maduración de los linfocitos B: no hay anticuerpos. El síndrome de hiper IgM, por defecto del CD40L del linfocito T: el B no recibe la señal para cambiar de isotipo, y hay IgM normal o alta con IgG, IgA e IgE muy bajas. La inmunodeficiencia común variable da hipogammaglobulinemia que suele aparecer en el adulto joven. La enfermedad granulomatosa crónica es un defecto de la NADPH oxidasa: los fagocitos ingieren pero no matan. El síndrome de Wiskott-Aldrich combina eccema, plaquetas bajas y pequeñas, e infecciones.',
        'Las secundarias se deben a causas externas: infección por VIH, que destruye los T CD4+; desnutrición, la causa más frecuente en el mundo; fármacos inmunosupresores, corticoides y quimioterapia; neoplasias hematológicas; esplenectomía; diabetes, insuficiencia renal, quemaduras extensas y edades extremas.',
        'Tratamiento: prevenir y tratar las infecciones; reponer lo que falta, como las gammaglobulinas humanas intravenosas o subcutáneas en los déficits de anticuerpos, cada tres a cuatro semanas; trasplante de células progenitoras hematopoyéticas en los defectos graves; y en algunos casos terapia génica. En toda inmunodeficiencia celular o combinada están contraindicadas las vacunas vivas atenuadas.']},
 {'t': TR, 'tit': 'Reconocimiento de aloantígenos, tipos de rechazo e inmunosupresión',
  'p': ['Un trasplante es la transferencia de células, tejidos u órganos (el injerto) de un donante a un receptor. Según la relación genética: autotrasplante, del mismo individuo; isotrasplante, entre gemelos idénticos; alotrasplante, entre individuos de la misma especie con distinta composición genética, que es el caso habitual; y xenotrasplante, entre especies. Según la ubicación, ortotópico, en el sitio anatómico normal, o heterotópico, como el riñón en la fosa ilíaca.',
        'El rechazo es una respuesta adaptativa: tiene especificidad y memoria y está mediado por linfocitos. Lo provocan los aloantígenos, sobre todo las moléculas del MHC (HLA), que son muy polimórficas y de expresión codominante. Por eso se tipifica el HLA del donante y el receptor, y se hace la prueba cruzada para descartar anticuerpos preformados.',
        'Los linfocitos T del receptor reconocen los aloantígenos de dos maneras. En el reconocimiento directo, las presentadoras del donante que viajan con el injerto exponen su MHC intacto, y el T del receptor lo reconoce como si fuera un MHC propio con un péptido extraño: lo hace una fracción muy grande de los linfocitos, y por eso domina el rechazo agudo temprano. En el indirecto, las presentadoras del receptor captan moléculas de MHC del donante, las procesan y presentan sus péptidos en su propio MHC: es la forma habitual de presentar un antígeno, y pesa en el rechazo crónico.',
        'Rechazo hiperagudo: ocurre en minutos a horas, en cuanto se conectan los vasos. Lo causan anticuerpos preformados en el receptor (por grupo ABO, transfusiones, embarazos o trasplantes previos) que se unen al endotelio del injerto, activan el complemento y desencadenan trombosis: el órgano se infarta. Se previene con la prueba cruzada.',
        'Rechazo agudo: a los días o semanas, aunque puede aparecer años después si se reduce la inmunosupresión. Tiene un componente celular, por linfocitos T citotóxicos que matan las células del injerto y helpers que generan inflamación, y uno humoral, por aloanticuerpos contra el endotelio. Responde al tratamiento.',
        'Rechazo crónico: a lo largo de meses o años. Su lesión característica es la oclusión progresiva de las arterias del injerto por proliferación de la íntima, que lleva a la isquemia y la fibrosis. Hoy es la principal causa de pérdida de los injertos, justamente porque el agudo se controla bien.',
        'La enfermedad de injerto contra huésped es el problema inverso: los linfocitos T del donante, presentes en un trasplante de médula ósea, atacan los tejidos del receptor, sobre todo piel, intestino e hígado.',
        'Inmunosupresión. Inhibidores de la calcineurina, ciclosporina y tacrolimus: bloquean la activación del factor de transcripción NFAT y con ello la síntesis de IL-2. Inhibidores de mTOR, sirolimus y everolimus: bloquean la proliferación en respuesta a la IL-2. Antiproliferativos, azatioprina y micofenolato: impiden la expansión clonal. Corticoides: antiinflamatorios y supresores de citoquinas. Y anticuerpos para la inducción, como las globulinas antitimocíticas y el basiliximab, anti receptor de IL-2 (CD25). El tratamiento es de por vida y trae el riesgo de infecciones oportunistas y de tumores.']},
 {'t': TU, 'tit': 'Antígenos tumorales, respuesta inmune, evasión e inmunoterapia',
  'p': ['La idea de vigilancia inmunológica sostiene que el sistema inmune reconoce y elimina continuamente células transformadas antes de que formen un tumor. La prueba clásica viene de ratones: un tumor inducido químicamente, extirpado y reimplantado en el mismo animal, es rechazado, y los linfocitos T de ese animal protegen a otros. Hay especificidad, memoria y linfocitos: es una respuesta adaptativa.',
        'Antígenos tumorales. Los específicos de tumor solo están en las células malignas: productos de genes mutados (neoantígenos), proteínas de virus oncogénicos, como las E6 y E7 del papiloma. Los asociados a tumor también están en células normales, pero en otra cantidad, momento o tejido: antígenos oncofetales como el CEA y la alfafetoproteína, que se usan como marcadores, o proteínas sobreexpresadas como el HER2.',
        'Respuesta. El efector principal son los linfocitos T CD8+, que matan células tumorales que presentan los antígenos en su MHC I; para activarlos hace falta que las dendríticas hagan presentación cruzada. Las NK matan a las células tumorales que bajaron su MHC I, que es justamente una forma de escaparse de los CD8+. Los macrófagos tienen un papel doble: activados por vía clásica matan tumores, pero los asociados al tumor pueden favorecer su crecimiento y la angiogénesis. Los anticuerpos actúan sobre todo por ADCC y complemento.',
        'Por qué los tumores crecen igual: son células propias poco inmunógenas, crecen más rápido de lo que responde el sistema, y desarrollan mecanismos de evasión. Pierden la expresión del MHC I o del antígeno; secretan citoquinas inmunosupresoras como el TGF-β y la IL-10; reclutan T reguladores y células mieloides supresoras; y expresan PD-L1, que se une al receptor inhibitorio PD-1 del linfocito T y lo agota.',
        'Inmunoterapia. Anticuerpos monoclonales contra antígenos del tumor (trastuzumab contra HER2, rituximab contra CD20) o contra su irrigación (bevacizumab, anti VEGF). Inhibidores de puntos de control, que liberan el freno del linfocito T: anti CTLA-4 (ipilimumab) y anti PD-1 o PD-L1 (nivolumab, pembrolizumab, atezolizumab). Células CAR-T: linfocitos del propio paciente modificados genéticamente con un receptor que reconoce al tumor. Y vacunas: profilácticas contra virus oncogénicos, como la del papiloma y la de hepatitis B, y terapéuticas contra antígenos tumorales.']},
 {'t': MO, 'tit': 'Origen, nomenclatura, ejemplos y otros biológicos',
  'p': ['Un anticuerpo monoclonal es un anticuerpo homogéneo, producido por un único clon y dirigido contra un único epitope. La técnica original es el hibridoma: se fusiona un linfocito B de un ratón inmunizado con una célula de mieloma, que aporta la inmortalidad, y se selecciona el clon que produce el anticuerpo buscado. Hoy se producen en cultivos de células de mamífero, como las CHO, por tecnología recombinante.',
        'Según su origen se clasifican en murinos, enteramente de ratón; quiméricos, con región variable murina y constante humana; humanizados, donde solo las regiones hipervariables (CDR) son murinas; y humanos. Cuanto más humano, menos inmunógeno: los murinos generan anticuerpos humanos antirratón, que los neutralizan y pueden dar reacciones por complejos inmunes.',
        'El nombre dice el origen. En la nomenclatura clásica, el sufijo -momab es murino, -ximab quimérico, -zumab humanizado y -umab humano. Antes del sufijo va una sílaba para la diana: -li(m)- para el sistema inmune, -tu(m)- para tumores, -ci(r)- para el sistema cardiovascular, -vi(r)- para virus. Así, infliximab es quimérico e inmunomodulador; trastuzumab, humanizado y antitumoral. Desde 2022 la OMS cambió los sufijos por -tug, -bart, -mig y -ment, pero los que estudiamos tienen la nomenclatura anterior.',
        'Ejemplos de la cátedra, por diana. Muromonab, anti CD3, murino, inmunosupresor en trasplante: fue el primero. Abciximab, anti GPIIb/IIIa, antiagregante. Rituximab, anti CD20, en linfomas y leucemias de linfocitos B. Basiliximab, anti receptor de IL-2, en la inducción del trasplante. Trastuzumab, anti HER2, en cáncer de mama. Palivizumab, contra la proteína F del virus sincicial respiratorio, para prevenir la infección en prematuros. Infliximab y adalimumab, anti TNF-α, en artritis reumatoidea, enfermedad de Crohn, colitis ulcerosa y psoriasis. Bevacizumab, anti VEGF; cetuximab y panitumumab, anti EGFR, en cáncer colorrectal. Tocilizumab, anti receptor de IL-6, en artritis reumatoidea. Denosumab, anti RANKL, en osteoporosis.',
        'Proteínas de fusión: unen la porción extracelular de un receptor a la región Fc de una IgG humana, lo que les da la vida media larga de un anticuerpo. Su nombre termina en -cept. El etanercept es el receptor del TNF fusionado al Fc: secuestra el TNF. El abatacept y el belatacept usan el CTLA-4 para bloquear la coestimulación del linfocito T, en artritis reumatoidea y trasplante.',
        'Pegilación: es la unión covalente de cadenas de polietilenglicol a una proteína terapéutica. Aumenta su tamaño, con lo que disminuye la filtración renal y alarga la vida media; reduce la inmunogenicidad y la degradación por proteasas. Permite espaciar las dosis, como en el peginterferón alfa, que se aplica una vez por semana.',
        'Otros inmunomoduladores de uso clínico: los interferones (alfa en hepatitis y algunos tumores, beta en esclerosis múltiple, gamma en enfermedad granulomatosa crónica), los factores estimulantes de colonias, como el filgrastim, para la neutropenia, y la anakinra, antagonista del receptor de la IL-1.']},
 {'t': IZ, 'tit': 'Tipos de inmunización, vacunas y calendario',
  'p': ['La inmunización activa hace que el propio organismo genere la respuesta: tarda en instalarse pero deja memoria duradera. Es natural cuando se padece la infección y artificial con una vacuna. La pasiva transfiere anticuerpos ya formados: protege de inmediato pero por semanas y sin memoria. Es natural de madre a hijo, IgG por la placenta e IgA por la leche, y artificial con gammaglobulinas o sueros.',
        'Las gammaglobulinas estándar o polivalentes salen del plasma de miles de donantes y se usan como reemplazo en inmunodeficiencias humorales. Las hiperinmunes salen de donantes con títulos altos contra un agente y se usan en la profilaxis posexposición: antitetánica, antirrábica, anti hepatitis B, antivaricela. Los sueros heterólogos, de origen equino, se usan en antivenenos y antitoxinas, con riesgo de enfermedad del suero.',
        'Tipos de vacuna. Vivas atenuadas: el agente se replica sin causar enfermedad. Dan respuestas intensas y duraderas, con inmunidad celular y a veces de mucosas, con pocas dosis; pero están contraindicadas en embarazadas e inmunocomprometidos. Ejemplos: BCG, triple viral, varicela, fiebre amarilla, rotavirus, Sabin. Inactivadas: el agente entero muerto, como la Salk o la de hepatitis A. De subunidades: solo el antígeno protector, sea un toxoide (tetánico, diftérico), una proteína recombinante (hepatitis B, papiloma) o un polisacárido, solo o conjugado. Las inactivadas y de subunidades son seguras en cualquier paciente pero necesitan varias dosis, refuerzos y en general adyuvante. A eso se suman las de vectores virales y las de ARNm.',
        'El problema de los polisacáridos: generan una respuesta T independiente, de IgM, sin memoria y que no funciona en menores de dos años. Al conjugarlos a una proteína transportadora, la respuesta pasa a ser T dependiente, con IgG y memoria, también en lactantes. Así son las vacunas contra Hib, neumococo y meningococo conjugadas.',
        'Los adyuvantes potencian la respuesta porque forman un depósito del antígeno y activan la inmunidad innata. El clásico es el aluminio; las vacunas que lo llevan se aplican por vía intramuscular profunda, porque en el tejido subcutáneo dan granulomas y abscesos estériles.',
        'Reglas de aplicación. Las vacunas inactivadas se pueden combinar sin restricción de intervalo. Dos vivas parenterales se aplican el mismo día o separadas cuatro semanas. Una gammaglobulina interfiere con las vivas, no con las inactivadas: por eso en la profilaxis posexposición de tétanos, hepatitis B y rabia se dan juntas la vacuna y la gammaglobulina, en sitios distintos. Un esquema interrumpido nunca se reinicia: se completan las dosis faltantes.',
        'Las vacunas de virus vivos se dan desde el año, porque la IgG materna neutraliza al virus de la vacuna en el lactante. Las de antígenos no replicativos, como la de hepatitis B, se pueden dar desde el nacimiento.',
        'Calendario argentino, a grandes rasgos: al nacer, hepatitis B y BCG; a los 2, 4 y 6 meses, quíntuple, IPV, neumococo conjugada y rotavirus, además de meningococo; al año, triple viral, hepatitis A y refuerzo de neumococo; a los 15 a 18 meses, varicela y refuerzos; al ingreso escolar, triple viral, triple bacteriana e IPV; a los 11 años, papiloma, dTpa y meningococo; en adultos, dT cada diez años, y antigripal y dTpa en el embarazo. El calendario cambia con los años: para el examen conviene chequear la versión vigente de la cátedra.']},
]
d['teoria'].extend(T)
json.dump(d, open(f'site/data/{K}.json', 'w'), ensure_ascii=False)
b = json.load(open('site/bank.json'))
for m in b['materias']:
    if m['key'] == K: m['n'] = len(items); m['nt'] = len(d['teoria'])
json.dump(b, open('site/bank.json', 'w'), ensure_ascii=False)
print(f'+{n_items} preguntas → {len(items)} · temas {len(d["teoria"])}')
