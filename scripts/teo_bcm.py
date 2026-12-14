T = []
def add(t, tit, p, tb=None):
    d = {"t": t, "tit": tit, "p": p}
    if tb: d["tb"] = tb
    T.append(d)

add("Organelas", "La célula: procariotas, eucariotas y sistema de endomembranas", [
 "La teoría celular sostiene que todos los seres vivos están formados por células, que la célula es la unidad estructural y funcional de la vida y que toda célula proviene de otra preexistente.",
 "Las procariotas (bacterias y arqueas) no tienen núcleo: su ADN circular está en el nucleoide, carecen de organelas membranosas, tienen ribosomas 70S y pared celular; transcripción y traducción ocurren a la vez en el citoplasma. Las eucariotas tienen núcleo con envoltura, endomembranas, citoesqueleto y ribosomas 80S.",
 "Sistema de endomembranas: el retículo endoplasmático rugoso (con ribosomas) sintetiza proteínas de secreción, de membrana y de lisosomas e inicia su glicosilación; el liso sintetiza lípidos, detoxifica y almacena calcio. El aparato de Golgi modifica (glicosilación), clasifica y empaqueta proteínas desde la cara cis a la trans. Los lisosomas (enzimas hidrolíticas, pH ácido) digieren material endocitado (heterofagia) y organelas propias (autofagia); el lisosoma primario aún no se fusionó con su sustrato, el secundario sí.",
 "Los peroxisomas oxidan ácidos grasos de cadena muy larga y degradan peróxido de hidrógeno con catalasa. Las mitocondrias, con doble membrana, crestas y ADN propio circular, hacen la respiración celular (ciclo de Krebs en la matriz, cadena respiratoria en la membrana interna). Los plastos (cloroplastos) hacen la fotosíntesis en las plantas. Mitocondrias y cloroplastos tienen origen endosimbiótico.",
 "El citoesqueleto tiene microfilamentos de actina (forma, movimiento, contracción, citocinesis animal), filamentos intermedios (resistencia mecánica: queratinas, vimentina, láminas nucleares) y microtúbulos de tubulina (huso mitótico, transporte de vesículas con quinesinas y dineínas, cilios y flagelos, centríolos)."
], [{"t": "Procariota vs eucariota", "h": ["Característica", "Procariota", "Eucariota"], "rows": [
 ["Núcleo", "No (nucleoide)", "Sí, con envoltura"], ["ADN", "Circular, sin histonas", "Lineal, con histonas (cromatina)"], ["Ribosomas", "70S", "80S (70S en mitocondrias)"],
 ["Organelas membranosas", "No", "Sí"], ["Transcripción y traducción", "Acopladas en el citoplasma", "Separadas: núcleo y citoplasma"], ["Genes", "Sin intrones; operones", "Con intrones; monocistrónicos"]]}])

add("Membrana", "Membrana plasmática y transporte", [
 "La membrana es un mosaico fluido: una bicapa de fosfolípidos anfipáticos con colesterol, proteínas integrales y periféricas, y glúcidos del lado externo (glucocálix). Es asimétrica.",
 "La fluidez aumenta con la temperatura, con ácidos grasos insaturados y de cadena corta; el colesterol amortigua los cambios (reduce la fluidez a temperatura alta y evita el congelamiento a baja).",
 "Es selectivamente permeable: pasan libremente gases y moléculas pequeñas no polares; agua y moléculas polares pequeñas con dificultad (el agua usa acuaporinas); iones y moléculas grandes polares necesitan proteínas.",
 "Transporte pasivo (a favor del gradiente, sin gasto de ATP): difusión simple, ósmosis (movimiento de agua hacia el lado de mayor concentración de solutos) y difusión facilitada por canales (iónicos, regulados por voltaje, ligando o estímulo mecánico) o por carriers (saturables y específicos, como el GLUT).",
 "Transporte activo (en contra del gradiente): primario, con ATP directo (bomba Na⁺/K⁺ ATPasa, que saca 3 Na⁺ y entra 2 K⁺), o secundario, que aprovecha el gradiente de Na⁺ (simporte Na⁺-glucosa, antiporte Na⁺/Ca²⁺). Los carriers pueden ser uniporte, simporte o antiporte.",
 "Transporte en masa: endocitosis (fagocitosis, pinocitosis y endocitosis mediada por receptor con vesículas de clatrina) y exocitosis (constitutiva o regulada por señales)."
])

add("Proteínas", "Estructura y función de las proteínas", [
 "Las proteínas son polímeros de aminoácidos unidos por enlaces peptídicos (entre el carboxilo de uno y el amino del siguiente, con pérdida de agua). Los aminoácidos son anfóteros: según el pH tienen carga neta positiva, negativa o nula (punto isoeléctrico).",
 "Niveles de estructura: primaria (secuencia, determinada por el gen), secundaria (hélice α y lámina β, por puentes de hidrógeno del esqueleto), terciaria (plegamiento tridimensional por interacciones entre cadenas laterales, puentes disulfuro) y cuaternaria (asociación de varias cadenas, como la hemoglobina).",
 "La desnaturalización es la pérdida de la estructura espacial sin romper enlaces peptídicos (por calor, pH extremos, urea, detergentes, solventes); se pierde la función. A veces es reversible (renaturalización), lo que muestra que la información para plegarse está en la secuencia. Las chaperonas ayudan al plegamiento.",
 "Los dominios son regiones que se pliegan de forma independiente y cumplen una función. Funciones de las proteínas: estructural, enzimática, transporte, defensa, hormonal, receptora, contráctil, reserva.",
 "Las enzimas aceleran las reacciones bajando la energía de activación, sin consumirse ni cambiar el equilibrio. Son específicas; su actividad depende de temperatura, pH, concentración de sustrato y de inhibidores. Se regulan por alosterismo, modificación covalente (fosforilación) y control de su cantidad."
])

add("Núcleo y cromatina", "Núcleo, cromatina, cromosomas y organización del genoma", [
 "El núcleo tiene una envoltura doble continua con el RE, con poros nucleares que regulan el tránsito: entran proteínas con señal de localización nuclear (histonas, factores de transcripción, polimerasas, proteínas ribosomales) y salen ARNm, ARNt y subunidades ribosomales. Por dentro, la lámina nuclear (filamentos intermedios) sostiene la envoltura y ancla la cromatina.",
 "El nucléolo no tiene membrana: allí se transcriben los genes de ARNr (región fibrilar) y se ensamblan las subunidades ribosomales con las proteínas que vienen del citoplasma (región granular).",
 "La cromatina es ADN + histonas + proteínas no histónicas. Su unidad es el nucleosoma: unos 146 pb de ADN enrollados alrededor de un octámero de histonas (H2A, H2B, H3, H4 ×2), con la H1 en el ADN de unión. Sigue la fibra de 30 nm, los bucles y el cromosoma metafásico, de máxima condensación.",
 "La eucromatina está laxa y es transcripcionalmente activa; la heterocromatina está condensada y silenciada (constitutiva, como centrómeros y telómeros, o facultativa, como el X inactivo).",
 "Un cromosoma tiene centrómero (donde se forma el cinetocoro que une el huso) y telómeros (secuencias repetidas en los extremos, mantenidas por la telomerasa). Después de la fase S cada cromosoma tiene dos cromátidas hermanas idénticas. Los cromosomas homólogos son el par de origen materno y paterno: igual forma, tamaño y genes (aunque pueden tener alelos distintos).",
 "El genoma eucariota tiene secuencias de copia única (la mayoría de los genes que codifican proteínas), medianamente repetidas (genes de ARNr, histonas, transposones) y altamente repetidas (satélites, mini y microsatélites, en centrómeros y telómeros). Los transposones son secuencias capaces de moverse en el genoma. El cariotipo es el ordenamiento de los cromosomas metafásicos por tamaño y forma; permite ver número, estructura y sexo."
])

add("Replicación", "Replicación del ADN", [
 "La replicación es semiconservativa (cada molécula hija tiene una hebra vieja y una nueva), bidireccional (dos horquillas por origen) y semidiscontinua. Ocurre en la fase S. En procariotas hay un único origen; en eucariotas, muchos orígenes por cromosoma.",
 "Las ADN polimerasas solo agregan nucleótidos en sentido 5'→3' sobre un extremo 3'-OH libre, por eso necesitan un cebador de ARN que sintetiza la primasa. La hebra adelantada (líder) se sintetiza en forma continua con un solo cebador; la retrasada, en fragmentos de Okazaki, cada uno con su cebador.",
 "Enzimas: la helicasa abre la doble hélice rompiendo puentes de hidrógeno; las proteínas SSB estabilizan las hebras simples; la topoisomerasa alivia el superenrollamiento por delante de la horquilla; la primasa hace los cebadores; la ADN pol III (procariotas) elonga; la ADN pol I quita los cebadores y rellena; la ligasa une los fragmentos.",
 "La ADN pol III tiene actividad exonucleasa 3'→5' (corrección de pruebas): retira un nucleótido mal apareado inmediatamente. La energía la aportan los desoxirribonucleótidos trifosfato al liberar pirofosfato (que luego se hidroliza): el proceso es anabólico y endergónico en su conjunto.",
 "En eucariotas el acortamiento de los extremos (la última porción de la hebra retrasada no puede completarse) se compensa en células germinales y madre con la telomerasa, una transcriptasa inversa con su propio molde de ARN. La retrotranscripción en general es la síntesis de ADN a partir de un molde de ARN (retrovirus)."
], [{"t": "Enzimas de la horquilla", "h": ["Enzima", "Función"], "rows": [
 ["Helicasa", "Separa las hebras"], ["SSB", "Estabilizan la hebra simple"], ["Topoisomerasa", "Alivia la supertorsión"], ["Primasa", "Sintetiza el cebador de ARN"],
 ["ADN pol III", "Elonga 5'→3' y corrige 3'→5'"], ["ADN pol I", "Quita cebadores (exonucleasa 5'→3') y rellena"], ["Ligasa", "Une fragmentos de Okazaki"]]}])

add("Transcripción", "Transcripción y procesamiento del ARN", [
 "La transcripción sintetiza ARN a partir de una hebra de ADN molde, leída 3'→5'; el ARN crece 5'→3' y es igual a la hebra codificante (antimolde) cambiando T por U. Requiere ARN polimerasa, ribonucleótidos trifosfato (que aportan la energía) y no necesita cebador.",
 "El promotor es la secuencia de ADN, por delante del gen, donde se une la ARN polimerasa (directamente o mediante factores). En procariotas hay una sola ARN polimerasa: su factor σ reconoce el promotor (sin σ la enzima transcribe sin selectividad). La terminación puede depender de la proteína ρ o de estructuras en horquilla del ARN.",
 "En eucariotas hay tres ARN polimerasas: la I hace los ARNr grandes (en el nucléolo), la II los ARNm (y la mayoría de los ARNpn) y la III los ARNt y el ARNr 5S. No reconocen el promotor por sí mismas: necesitan factores basales de transcripción (como TFIID, que reconoce la caja TATA). Los factores específicos, que se unen a intensificadores y silenciadores, regulan cuánto se transcribe.",
 "El transcripto primario eucariota se procesa en el núcleo: capuchón de 7-metilguanosina en 5' (protege y permite que el ribosoma lo reconozca), cola de poli-A en 3' y corte y empalme (splicing) por el espliceosoma, que quita intrones y une exones. El ARNm maduro es más corto que el transcripto primario y sale al citoplasma.",
 "El splicing alternativo combina exones de distintas maneras y permite obtener varias proteínas de un mismo gen. Los ARNm procariotas no se procesan, suelen ser policistrónicos (varios genes en un ARNm) y se traducen mientras se transcriben."
], [{"t": "ARN polimerasas", "h": ["Organismo", "Polimerasa", "Productos"], "rows": [
 ["Procariota", "Una sola (con σ)", "Todos los ARN"], ["Eucariota", "ARN pol I", "ARNr 28S, 18S, 5,8S"], ["Eucariota", "ARN pol II", "ARNm, la mayoría de ARNpn, microARN"], ["Eucariota", "ARN pol III", "ARNt, ARNr 5S"]]},
 {"t": "Tipos de ARN", "h": ["ARN", "Función"], "rows": [
 ["ARNm", "Lleva la información para la proteína"], ["ARNr", "Forma los ribosomas; actividad peptidil transferasa (ribozima)"], ["ARNt", "Lleva el aminoácido y tiene el anticodón"], ["ARNpn", "Forma el espliceosoma"]]}])

add("Traducción y código genético", "Código genético y síntesis de proteínas", [
 "La información genética es el orden de los nucleótidos del ADN; el código genético es la equivalencia entre tripletes (codones) y aminoácidos. Hay 64 codones: 61 codifican los 20 aminoácidos y 3 son de terminación (UAA, UAG, UGA). AUG es el codón de inicio (metionina).",
 "Propiedades del código: es universal (casi el mismo en todos los seres vivos, lo que permite producir insulina humana en bacterias), degenerado (varios codones para un mismo aminoácido), no ambiguo (cada codón, un solo aminoácido), sin solapamiento y sin comas; se lee 5'→3' desde el AUG en un marco de lectura.",
 "Requisitos: ARNm, ribosomas, ARNt cargados, aminoácidos, enzimas aminoacil-ARNt sintetasas, factores proteicos de iniciación, elongación y terminación, y energía (ATP y GTP).",
 "Etapas: activación de los aminoácidos (la aminoacil-ARNt sintetasa une cada aminoácido a su ARNt gastando ATP); iniciación (la subunidad menor reconoce el capuchón en eucariotas o la secuencia Shine-Dalgarno en procariotas, ubica el AUG con el ARNt iniciador y se une la subunidad mayor); elongación (ingreso del aminoacil-ARNt al sitio A, unión peptídica por la peptidil transferasa del ARNr de la subunidad mayor y translocación); terminación (un factor de liberación reconoce el codón stop y se libera la proteína).",
 "La fidelidad depende de dos pasos: la carga correcta del aminoácido en su ARNt y el apareamiento codón-anticodón. Varios ribosomas pueden traducir el mismo ARNm (polirribosoma).",
 "Mutaciones puntuales: una sustitución puede ser silenciosa (por la degeneración), de sentido equivocado o sin sentido (aparece un stop: proteína más corta). Una inserción o deleción de uno o dos nucleótidos corre el marco de lectura y cambia todos los aminoácidos siguientes."
])

add("Expresión génica", "Regulación de la expresión génica", [
 "Todas las células de un organismo tienen los mismos genes; se diferencian porque expresan conjuntos distintos (diferenciación celular por expresión diferencial). Algunos genes se expresan en todas (constitutivos o de mantenimiento) y otros son propios de cada tipo celular.",
 "En procariotas los genes de una misma vía se agrupan en operones: varios genes estructurales bajo un mismo promotor y operador, transcriptos en un ARNm policistrónico. El operón lac es inducible: el gen regulador produce un represor que se une al operador; la lactosa (alolactosa) se une al represor y lo inactiva, y la transcripción se activa si además falta glucosa (CAP-AMPc). El operón trp es reprimible: el triptófano activa al represor.",
 "Mutaciones en el operón lac: si el represor no puede unir lactosa queda pegado al operador y el operón nunca se expresa; si el represor no puede unir el operador, el operón se transcribe siempre.",
 "En eucariotas la regulación ocurre en varios niveles: estructura de la cromatina (heterocromatina, acetilación de histonas y metilación del ADN), transcripción (factores específicos que se unen a intensificadores y silenciadores), procesamiento (splicing alternativo), transporte del ARNm al citoplasma, estabilidad del ARNm y microARN, traducción y modificaciones postraduccionales de la proteína.",
 "La regulación por proteínas que se unen al ADN existe en ambos tipos celulares; la heterocromatización, el splicing alternativo y el control del pasaje por el poro nuclear son exclusivos de eucariotas."
])

add("Mutaciones y epigenética", "Mutaciones, reparación y epigenética", [
 "Una mutación es un cambio heredable en la secuencia del ADN. Puede ser génica (puntual: sustitución, inserción, deleción) o cromosómica, estructural (deleción, duplicación, inversión, translocación) o numérica (aneuploidías como trisomías; poliploidías). Se producen por errores de replicación o por agentes mutágenos físicos y químicos, y son la fuente de nuevas variantes alélicas.",
 "Las células tienen sistemas de reparación: corrección de pruebas de la polimerasa, reparación de apareamientos erróneos, por escisión de bases y de nucleótidos, y reparación de cortes de doble hebra.",
 "La epigenética estudia cambios heredables en la expresión sin cambios en la secuencia: metilación de citosinas en islas CpG (silencia), modificación de histonas (la acetilación abre la cromatina y activa; la desacetilación la cierra) y ARN no codificantes. El conjunto de marcas es el epigenoma."
])

add("Tráfico de proteínas", "Distribución de proteínas (sorting)", [
 "El destino de una proteína lo indica una señal en su secuencia. Las que se sintetizan en ribosomas libres quedan en el citosol o van al núcleo (señal de localización nuclear), mitocondrias o peroxisomas (transporte postraduccional).",
 "Las que tienen péptido señal en el extremo amino son reconocidas por la partícula de reconocimiento de la señal (PRS/SRP), que lleva el ribosoma al RE: entran mientras se sintetizan (transporte cotraduccional). Siguen la vía secretora: RE rugoso → vesículas → Golgi cis → trans → membrana plasmática, secreción (constitutiva o regulada) o lisosomas (marca de manosa-6-fosfato).",
 "En el RE se pliegan con ayuda de chaperonas, se forman puentes disulfuro y comienza la N-glicosilación; en el Golgi se modifican los oligosacáridos y se agrega la O-glicosilación. Las proteínas residentes del RE tienen la señal KDEL que las devuelve desde el Golgi."
])

add("Señalización", "Comunicación celular", [
 "La comunicación celular involucra una molécula señal (ligando), un receptor específico y una respuesta. Según la distancia puede ser endocrina, paracrina, autocrina, por contacto o a través de uniones comunicantes.",
 "Los ligandos hidrofílicos (péptidos, catecolaminas) no atraviesan la membrana y usan receptores de membrana: acoplados a proteína G, receptores con actividad enzimática (tirosina quinasa) y canales iónicos operados por ligando. Los ligandos liposolubles (esteroides, hormonas tiroideas) atraviesan la membrana y se unen a receptores intracelulares que, como factores de transcripción, cambian la expresión de genes específicos.",
 "La proteína G es una proteína asociada al receptor (trimérica, unida a GDP en reposo). Al activarse cambia GDP por GTP y su subunidad α activa o inhibe enzimas: la adenilato ciclasa produce AMPc (segundo mensajero) que activa la proteína quinasa A; la fosfolipasa C genera IP₃ (libera Ca²⁺) y DAG (activa la PKC). La adrenalina sobre receptores β aumenta el AMPc.",
 "La señal se amplifica en cascada y se apaga por hidrólisis del GTP, degradación del AMPc (fosfodiesterasa) y desfosforilación."
])

add("Ciclo celular", "Ciclo celular, mitosis y su control", [
 "El ciclo tiene interfase (G1, S, G2) y fase M (mitosis + citocinesis). En G1 la célula crece y sintetiza ARN y proteínas con su ADN laxo; en S replica el ADN y sintetiza histonas; en G2 se prepara para dividirse. Las proteínas se sintetizan durante toda la interfase. G0 es un estado fuera del ciclo (neuronas).",
 "Contenido de ADN: una célula 2n en G1 tiene 2n moléculas (una por cromosoma, valor 2C); después de S tiene el doble (4C) con cada cromosoma formado por dos cromátidas. La mitosis devuelve dos células 2n con el mismo contenido que la madre en G1.",
 "Fases de la mitosis: profase (condensación, se forma el huso, desaparece el nucléolo), prometafase (se rompe la envoltura, los cinetocoros se unen a microtúbulos), metafase (cromosomas en el plano ecuatorial: máxima condensación, momento para el cariotipo), anafase (se separan las cromátidas hermanas) y telofase (se reforman las envolturas). En animales la citocinesis es por estrangulamiento con un anillo de actina; en vegetales, por placa celular. Las plantas forman huso sin centríolos.",
 "El control lo hacen quinasas dependientes de ciclinas (CDK, de concentración constante) unidas a ciclinas (subunidades reguladoras, de concentración variable): FPS para entrar en S y FPM para entrar en mitosis. Hay puntos de control en G1/S (daño en el ADN, p53), G2/M y en metafase (todos los cinetocoros unidos). La colchicina impide formar el huso y detiene la división en metafase.",
 "Muerte celular: la apoptosis es programada, ordenada y sin inflamación (caspasas, cuerpos apoptóticos); la necrosis es accidental, con hinchazón, ruptura e inflamación."
])

add("Ciclo celular y cáncer", "Cáncer como enfermedad del ciclo celular", [
 "El cáncer surge por acumulación de mutaciones en genes que controlan el ciclo: protooncogenes (estimulan la división; mutados se vuelven oncogenes con ganancia de función, basta un alelo) y genes supresores de tumores (frenan la división o inducen apoptosis, como p53 y Rb; hace falta perder ambos alelos).",
 "Las células tumorales proliferan sin control, evaden la apoptosis, tienen telomerasa activa (inmortalidad), inducen angiogénesis y pueden invadir y dar metástasis."
])

add("Meiosis y gametogénesis", "Meiosis, variabilidad y formación de gametas", [
 "La meiosis produce, a partir de una célula 2n, cuatro células n con la mitad de ADN que la madre en G1. Tiene una sola replicación y dos divisiones.",
 "Meiosis I (reduccional): en la profase I los homólogos se aparean (bivalentes o tétradas) y hacen entrecruzamiento (crossing-over), que intercambia segmentos entre cromátidas no hermanas y separa genes ligados; en metafase I los bivalentes van al ecuador; en anafase I se separan los homólogos (cada par de alelos se separa aquí); cada célula queda con n cromosomas de dos cromátidas (2C).",
 "Meiosis II (ecuacional, como una mitosis): en metafase II hay n cromosomas duplicados en el ecuador; en anafase II se separan las cromátidas hermanas (recombinantes). Resultan cuatro células n con una cromátida por cromosoma (C).",
 "Fuentes de variabilidad: entrecruzamiento, segregación al azar de los homólogos (2ⁿ combinaciones) y fecundación al azar.",
 "Espermatogénesis: espermatogonia (2n) → espermatocito I (2n, 4C) → meiosis I → dos espermatocitos II (n, 2C) → meiosis II → cuatro espermátides (n, C) → diferenciación (espermiogénesis) → espermatozoides. Ovogénesis: ovogonia → ovocito I (detenido en profase I) → ovocito II + primer cuerpo polar → (con la fecundación) óvulo + segundo cuerpo polar: un solo óvulo por meiosis."
], [{"t": "Cromosomas y ADN en una especie 2n = 46", "h": ["Célula / momento", "Cromosomas", "Cromátidas por cromosoma", "Moléculas de ADN"], "rows": [
 ["Somática en G1", "46", "1", "46"], ["Somática en G2 / metafase mitótica", "46", "2", "92"], ["Espermatocito I / ovocito I", "46", "2", "92"],
 ["Telofase I, cada polo / espermatocito II / ovocito II", "23", "2", "46"], ["Gameta", "23", "1", "23"]]}])

add("Genética mendeliana y ligada al sexo", "Herencia: leyes de Mendel, grupos sanguíneos y herencia ligada al X", [
 "Gen: segmento de ADN con información para un producto; locus: su lugar en el cromosoma; alelos: variantes de un gen en el mismo locus de los homólogos. Homocigota tiene dos alelos iguales; heterocigota, dos distintos. Genotipo es la constitución genética; fenotipo, el carácter que se manifiesta.",
 "Primera ley (segregación): los dos alelos de un gen se separan en la formación de gametas (anafase I). Cruce de heterocigotas Aa × Aa: 1 AA : 2 Aa : 1 aa, fenotipo 3:1. El cruce de prueba (retrocruza) con el homocigota recesivo revela el genotipo de un dominante: si sale 1:1 era heterocigota.",
 "Segunda ley (distribución independiente): genes en distintos pares de cromosomas se reparten en forma independiente. Dihíbrido AaBb × AaBb: 9:3:3:1 (9/16 doble dominante). AaBb × aabb: 1:1:1:1. Genes ligados (en el mismo cromosoma) no cumplen esta ley salvo que el entrecruzamiento los separe.",
 "Grupos ABO: alelos A y B codominantes, 0 recesivo. Grupo A puede ser AA o A0; B, BB o B0; AB y 00. El grupo A tiene antígeno A en el eritrocito y anticuerpos anti-B en el plasma; el 0 no tiene antígenos y tiene ambos anticuerpos. Factor Rh: Rh+ dominante sobre Rh−.",
 "Herencia ligada al X (daltonismo, hemofilia): el varón es hemicigota (un solo X), así que si hereda el alelo recesivo lo manifiesta; lo recibe siempre de la madre. Madre portadora × padre sano: 1/2 de los hijos varones afectados, 0 hijas afectadas (1/2 portadoras). Un padre afectado transmite el alelo a todas sus hijas y a ningún hijo varón."
], [{"t": "Proporciones clásicas", "h": ["Cruce", "Genotipos", "Fenotipos"], "rows": [
 ["Aa × Aa", "1 AA : 2 Aa : 1 aa", "3 : 1"], ["Aa × aa", "1 Aa : 1 aa", "1 : 1"], ["AaBb × AaBb", "9 combinaciones", "9 : 3 : 3 : 1"], ["AaBb × aabb", "1 : 1 : 1 : 1", "1 : 1 : 1 : 1"],
 ["XᴬXᵃ × XᴬY", "Hijas: XᴬXᴬ, XᴬXᵃ; hijos: XᴬY, XᵃY", "Hijas sanas; 1/2 de los hijos afectados"]]}])

add("Evolución", "Teorías y mecanismos de la evolución", [
 "Lamarck propuso la herencia de los caracteres adquiridos por uso y desuso (hoy descartada). Darwin explicó la evolución por selección natural: hay variabilidad heredable, se producen más descendientes de los que sobreviven y se reproducen más los mejor adaptados (reproducción diferencial).",
 "La teoría sintética integra a Darwin con la genética: la evolución es el cambio gradual de las frecuencias alélicas del pool génico de una población; las mutaciones y la recombinación generan variabilidad y la selección natural es el principal agente de cambio, junto con deriva génica y flujo génico.",
 "La teoría neutralista sostiene que muchas mutaciones son neutras y se fijan por azar (deriva). La teoría saltacional (equilibrio puntuado) propone cambios rápidos alternando con estasis: la macroevolución no sería simple suma de microevolución.",
 "Mecanismos: mutación (fuente de nuevos alelos), selección natural (actúa sobre individuos de una población con variabilidad), deriva génica (cambio por azar, fuerte en poblaciones pequeñas; incluye efecto fundador y cuello de botella) y flujo génico (migración de individuos reproductivos). La eficacia biológica es el número relativo de descendientes que deja un individuo en la generación siguiente.",
 "Hardy-Weinberg: las frecuencias alélicas se mantienen constantes si la población es grande, hay apareamiento al azar y no hay mutación, selección ni migración. Una población con más variabilidad tiene más potencial adaptativo; la reproducción sexual aumenta la variabilidad.",
 "El reloj molecular compara secuencias de dos especies para estimar cuándo divergieron. El ADN mitocondrial, de herencia materna y que acumula cambios más rápido, sirve para estudiar la evolución humana reciente. El concepto de raza no se aplica a los humanos porque cada grupo tiene casi tanta variabilidad como la especie entera."
])
