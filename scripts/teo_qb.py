T = []
def add(t, tit, p, tb=None):
    d = {"t": t, "tit": tit, "p": p}
    if tb: d["tb"] = tb
    T.append(d)

add("Compuestos de interés biológico", "Agua, pH y biomoléculas", [
 "Los seres vivos están formados sobre todo por C, H, O, N, P y S. Las biomoléculas orgánicas son glúcidos, lípidos, proteínas y ácidos nucleicos; las inorgánicas, agua, sales y gases.",
 "El agua es polar y forma puentes de hidrógeno: por eso tiene alto calor específico y de vaporización (regula la temperatura), alta constante dieléctrica (disuelve sales y moléculas polares), cohesión y tensión superficial. Las moléculas anfipáticas forman micelas y bicapas en agua (efecto hidrofóbico).",
 "pH = −log[H⁺]. Un ácido débil se disocia parcialmente (Ka, pKa). La ecuación de Henderson-Hasselbalch, pH = pKa + log [A⁻]/[HA], muestra que un buffer amortigua mejor cuando pH ≈ pKa (± 1). Buffers biológicos: bicarbonato/CO₂ (plasma, pKa 6,1), fosfato (intracelular, pKa 6,8) y proteínas (hemoglobina, por la histidina).",
 "Grupos funcionales frecuentes: hidroxilo, carbonilo (aldehído, cetona), carboxilo, amino, fosfato, sulfhidrilo. Los enlaces de alta energía (anhídridos fosfóricos del ATP, tioésteres de la acetil-CoA) liberan mucha energía al hidrolizarse."
])

add("Hidratos de carbono", "Glúcidos: estructura, clasificación y reacciones", [
 "Los glúcidos son polihidroxialdehídos (aldosas) o polihidroxicetonas (cetosas) y sus derivados. Se clasifican en monosacáridos (triosas a hexosas: gliceraldehído, ribosa, glucosa, fructosa, galactosa), disacáridos, oligosacáridos y polisacáridos.",
 "Los monosacáridos tienen carbonos asimétricos: la serie D o L la define el carbono quiral más alejado del carbonilo (los naturales son D). En solución se ciclan formando hemiacetales (piranosas, furanosas) con un nuevo carbono anomérico (α o β); la interconversión entre anómeros en solución es la mutarrotación. Los epímeros difieren en un solo carbono (glucosa y galactosa en C4, glucosa y manosa en C2).",
 "Azúcares reductores: los que tienen el carbono anomérico libre reducen el Cu²⁺ (Fehling, Benedict). Todos los monosacáridos y la maltosa y la lactosa son reductores; la sacarosa no (glucosa α1→β2 fructosa, une los dos carbonos anoméricos).",
 "Disacáridos: maltosa (glucosa α1→4 glucosa), lactosa (galactosa β1→4 glucosa), sacarosa (glucosa α1→β2 fructosa). Polisacáridos: almidón (amilosa lineal α1→4 y amilopectina ramificada α1→6) y glucógeno (más ramificado) son de reserva; la celulosa (β1→4) es estructural y no la digerimos; quitina, glicosaminoglicanos (ácido hialurónico, heparina) y glicoproteínas.",
 "Derivados: azúcares ácidos (ácido glucurónico), alcoholes (sorbitol), aminoazúcares (glucosamina), desoxiazúcares (desoxirribosa) y ésteres fosfóricos (glucosa-6-fosfato)."
], [{"t": "Disacáridos", "h": ["Disacárido", "Unión", "Reductor"], "rows": [
 ["Maltosa", "Glc α1→4 Glc", "Sí"], ["Lactosa", "Gal β1→4 Glc", "Sí"], ["Sacarosa", "Glc α1→β2 Fru", "No"], ["Celobiosa", "Glc β1→4 Glc", "Sí"]]}])

add("Lípidos", "Lípidos: clasificación y propiedades", [
 "Los lípidos son insolubles en agua y solubles en solventes orgánicos. Saponificables (con ácidos grasos): acilgliceroles, fosfoglicéridos, esfingolípidos y ceras. Insaponificables: esteroides (colesterol, hormonas, sales biliares), terpenos (vitaminas A, E, K) y eicosanoides.",
 "Ácidos grasos: cadenas de número par de carbonos; saturados (palmítico C16, esteárico C18) o insaturados con dobles enlaces cis (oleico 18:1, linoleico 18:2 y linolénico 18:3, estos dos esenciales). Más insaturaciones y cadenas más cortas bajan el punto de fusión.",
 "Los triacilgliceroles son la reserva energética (tejido adiposo). Su hidrólisis alcalina es la saponificación (jabones). Los fosfoglicéridos (fosfatidilcolina, etanolamina, serina, inositol) y esfingolípidos (esfingomielina, cerebrósidos, gangliósidos) son anfipáticos y forman las membranas.",
 "El colesterol estabiliza las membranas y es precursor de hormonas esteroideas, ácidos biliares y vitamina D. Las lipoproteínas transportan lípidos en sangre: quilomicrones (lípidos de la dieta), VLDL (triglicéridos del hígado), LDL (colesterol a los tejidos) y HDL (transporte reverso de colesterol al hígado)."
])

add("Aminoácidos y proteínas", "Aminoácidos, péptidos y proteínas", [
 "Los 20 aminoácidos proteicos son α-aminoácidos L con un carbono α unido a amino, carboxilo, H y cadena lateral R (la glicina no es quiral). Se clasifican por su R en no polares, polares sin carga, ácidos (aspartato, glutamato) y básicos (lisina, arginina, histidina). Los esenciales son los que debemos ingerir.",
 "Son anfóteros: en solución forman iones dipolares (zwitterion). El punto isoeléctrico (pI) es el pH en que la carga neta es cero; para un aminoácido neutro es el promedio de los dos pKa. Por encima del pI tienen carga negativa, por debajo positiva (base de la electroforesis).",
 "El enlace peptídico es plano y rígido (carácter parcial de doble enlace). Niveles de estructura: primaria, secundaria (hélice α, lámina β), terciaria y cuaternaria. La desnaturalización destruye las estructuras superiores sin romper uniones peptídicas.",
 "Proteínas fibrosas (colágeno con triple hélice rica en glicina, prolina e hidroxiprolina, que requiere vitamina C; queratina) y globulares (enzimas, hemoglobina, albúmina). Hemoglobina y mioglobina unen O₂ al Fe²⁺ del hemo; la Hb muestra curva sigmoidea por cooperatividad, y su afinidad baja con H⁺, CO₂, 2,3-BPG y temperatura (efecto Bohr).",
 "Reacciones de identificación: ninhidrina (aminoácidos, violeta), biuret (dos o más uniones peptídicas), xantoproteica (anillos aromáticos), Millon (tirosina), Sakaguchi (arginina)."
])

add("Ácidos nucleicos y biosíntesis de proteínas", "Ácidos nucleicos, replicación, transcripción y traducción", [
 "Los nucleótidos tienen base nitrogenada (purinas: adenina y guanina; pirimidinas: citosina, timina y uracilo), pentosa (ribosa o desoxirribosa) y fosfato. Se unen por enlaces fosfodiéster 3'→5'.",
 "El ADN es una doble hélice antiparalela con apareamiento A=T (2 puentes de H) y G≡C (3): por eso más GC eleva la temperatura de fusión. El ARN es de cadena simple: ARNm, ARNt (con anticodón y extremo CCA donde se une el aminoácido), ARNr y ARN pequeños.",
 "La replicación es semiconservativa, bidireccional y semidiscontinua; usa helicasa, topoisomerasa, primasa, ADN polimerasas (5'→3', con corrección 3'→5') y ligasa. Cada desoxinucleótido incorporado consume dos enlaces de alta energía (se libera pirofosfato que luego se hidroliza).",
 "La transcripción la hace la ARN polimerasa sin cebador; en eucariotas el transcripto se procesa (capuchón, poli-A, splicing). La traducción usa ribosomas, ARNt cargados por las aminoacil-ARNt sintetasas (1 ATP → AMP + PPi, equivale a 2 enlaces), factores y GTP: iniciación, elongación (2 GTP por aminoácido) y terminación. En total, unos 4 enlaces de alta energía por aminoácido incorporado.",
 "El código genético tiene 64 codones: 61 para aminoácidos y 3 de terminación; es degenerado, universal y no ambiguo. Las chaperonas asisten el plegamiento de las proteínas recién sintetizadas."
])

add("Enzimas y cinética enzimática", "Enzimas, cinética de Michaelis-Menten e inhibición", [
 "Las enzimas son catalizadores biológicos (casi siempre proteínas) que bajan la energía de activación sin modificar el ΔG ni el equilibrio. Son específicas y regulables. Muchas necesitan cofactores: iones metálicos o coenzimas (derivadas de vitaminas: NAD⁺, FAD, CoA, TPP, PLP).",
 "Clasificación: oxidorreductasas, transferasas, hidrolasas, liasas, isomerasas y ligasas. Las isoenzimas catalizan la misma reacción con distinta estructura y cinética (LDH, CK).",
 "Michaelis-Menten: v = Vmax[S]/(Km + [S]). Km es la [S] a la que v = Vmax/2 e indica afinidad (Km baja = alta afinidad). Vmax es la velocidad con la enzima saturada y es proporcional a la cantidad de enzima. La gráfica de Lineweaver-Burk (1/v vs 1/[S]) es una recta: ordenada al origen 1/Vmax, corte con el eje x −1/Km.",
 "Inhibición competitiva (se une al sitio activo): sube la Km aparente, Vmax igual; se revierte con más sustrato. No competitiva: baja la Vmax, Km igual. Acompetitiva: bajan ambas. La irreversible inactiva la enzima en forma covalente.",
 "Factores: temperatura y pH tienen un óptimo. Regulación: alosterismo (curvas sigmoideas, efectores positivos y negativos, retroalimentación), modificación covalente (fosforilación), activación de zimógenos por proteólisis y control de la síntesis de la enzima."
], [{"t": "Tipos de inhibición", "h": ["Tipo", "Km aparente", "Vmax"], "rows": [
 ["Competitiva", "Aumenta", "Igual"], ["No competitiva", "Igual", "Disminuye"], ["Acompetitiva", "Disminuye", "Disminuye"]]}])

add("Bioenergética", "Bioenergética: termodinámica, cadena respiratoria y fosforilación oxidativa", [
 "ΔG = ΔH − TΔS. Una reacción es espontánea (exergónica) si ΔG < 0. ΔG = ΔG°′ + RT ln([productos]/[reactivos]); en el equilibrio ΔG = 0 y ΔG°′ = −RT ln K′eq. Las reacciones endergónicas ocurren acopladas a otras exergónicas, típicamente la hidrólisis del ATP (ΔG°′ ≈ −30,5 kJ/mol).",
 "Las reacciones redox transfieren electrones; el potencial de reducción E°′ mide la tendencia a aceptarlos. ΔG°′ = −nFΔE°′: los electrones fluyen espontáneamente hacia el par de mayor E°′ (hasta el O₂).",
 "La cadena respiratoria, en la membrana mitocondrial interna, tiene el complejo I (NADH deshidrogenasa), II (succinato deshidrogenasa, recibe del FADH₂), la ubiquinona, el complejo III (citocromo bc₁), el citocromo c y el complejo IV (citocromo oxidasa, reduce O₂ a agua). I, III y IV bombean protones al espacio intermembrana.",
 "Teoría quimiosmótica (Mitchell): el gradiente de protones (fuerza protón-motriz) impulsa la ATP sintasa (complejo V) al volver a la matriz. Rendimiento aproximado: 2,5 ATP por NADH y 1,5 por FADH₂.",
 "Inhibidores: rotenona (complejo I), antimicina A (III), cianuro, CO y azida (IV), oligomicina (ATP sintasa). Los desacoplantes (2,4-dinitrofenol, termogenina del tejido adiposo pardo) disipan el gradiente: se consume O₂ y se libera calor sin sintetizar ATP. El control respiratorio hace que la velocidad de la cadena dependa de la disponibilidad de ADP."
], [{"t": "Inhibidores de la cadena", "h": ["Sitio", "Inhibidor"], "rows": [
 ["Complejo I", "Rotenona, amital"], ["Complejo III", "Antimicina A"], ["Complejo IV", "Cianuro, monóxido de carbono, azida"], ["ATP sintasa", "Oligomicina"], ["Desacoplantes", "2,4-dinitrofenol, termogenina (UCP1)"]]}])

add("Metabolismo terminal y de glúcidos", "Glucólisis, gluconeogénesis, glucógeno, vía de las pentosas y ciclo de Krebs", [
 "Glucólisis (citosol): glucosa → 2 piruvato, con ganancia neta de 2 ATP y 2 NADH. Enzimas reguladoras (irreversibles): hexoquinasa (o glucoquinasa hepática), fosfofructoquinasa-1 (paso clave; activada por AMP y fructosa-2,6-bisfosfato, inhibida por ATP y citrato) y piruvato quinasa. En anaerobiosis el piruvato pasa a lactato (regenera NAD⁺); en levaduras, a etanol.",
 "Gluconeogénesis (hígado y riñón): forma glucosa desde lactato, glicerol y aminoácidos glucogénicos. Saltea los tres pasos irreversibles con piruvato carboxilasa + PEP carboxiquinasa, fructosa-1,6-bisfosfatasa y glucosa-6-fosfatasa. Cuesta 6 enlaces de alta energía por glucosa. El ciclo de Cori lleva el lactato del músculo al hígado. Los ácidos grasos de cadena par no pueden dar glucosa (la acetil-CoA no se convierte en piruvato).",
 "Glucógeno: la glucógeno sintasa agrega glucosas desde UDP-glucosa en uniones α1→4 al extremo no reductor (la enzima ramificante hace las α1→6). La glucógeno fosforilasa libera glucosa-1-fosfato. El glucagón y la adrenalina (AMPc, fosforilación) activan la degradación e inhiben la síntesis; la insulina hace lo contrario. El glucógeno muscular no da glucosa a la sangre (falta glucosa-6-fosfatasa).",
 "La vía de las pentosas fosfato produce NADPH (síntesis de ácidos grasos y esteroides, glutatión reducido en el eritrocito) y ribosa-5-fosfato. Su enzima clave es la glucosa-6-fosfato deshidrogenasa.",
 "La piruvato deshidrogenasa (mitocondria; TPP, lipoato, CoA, FAD, NAD⁺) convierte el piruvato en acetil-CoA en forma irreversible. Ciclo de Krebs: acetil-CoA + oxalacetato → citrato → isocitrato → α-cetoglutarato → succinil-CoA → succinato → fumarato → malato → oxalacetato. Por vuelta: 3 NADH, 1 FADH₂, 1 GTP y 2 CO₂ (≈ 10 ATP). Se regula en la citrato sintasa, isocitrato deshidrogenasa y α-cetoglutarato deshidrogenasa (inhibidas por NADH y ATP). Es anfibólico: provee intermediarios para síntesis y se repone por reacciones anapleróticas (piruvato carboxilasa).",
 "Lanzaderas: el NADH citosólico entra a la mitocondria por la del malato-aspartato (hígado, corazón; da 2,5 ATP) o la del glicerol-fosfato (músculo, cerebro; da 1,5). Rendimiento total aeróbico ≈ 30-32 ATP por glucosa."
], [{"t": "Enzimas reguladoras", "h": ["Vía", "Enzima", "Activan", "Inhiben"], "rows": [
 ["Glucólisis", "Fosfofructoquinasa-1", "AMP, fructosa-2,6-bisfosfato", "ATP, citrato"],
 ["Gluconeogénesis", "Fructosa-1,6-bisfosfatasa", "Citrato", "AMP, fructosa-2,6-bisfosfato"],
 ["Gluconeogénesis", "Piruvato carboxilasa", "Acetil-CoA", "—"],
 ["Glucógeno", "Glucógeno fosforilasa", "Glucagón/adrenalina (fosforilación), AMP en músculo", "Insulina, glucosa"],
 ["Krebs", "Isocitrato deshidrogenasa", "ADP", "NADH, ATP"]]}])

add("Metabolismo de lípidos", "β-oxidación, cuerpos cetónicos, síntesis de ácidos grasos y colesterol", [
 "La lipólisis en el tejido adiposo (lipasa sensible a hormonas, activada por glucagón y adrenalina, inhibida por insulina) libera ácidos grasos que viajan unidos a albúmina.",
 "Los ácidos grasos se activan a acil-CoA en el citosol (gasto de 2 enlaces) y entran a la mitocondria con la lanzadera de carnitina (carnitina palmitoil transferasa I, inhibida por malonil-CoA). La β-oxidación repite cuatro pasos (oxidación con FAD, hidratación, oxidación con NAD⁺ y tiólisis) y libera acetil-CoA. Palmitato (C16): 7 vueltas, 8 acetil-CoA, 7 NADH y 7 FADH₂ → 106 ATP netos.",
 "En ayuno prolongado o diabetes descompensada el hígado convierte el exceso de acetil-CoA en cuerpos cetónicos (acetoacetato, β-hidroxibutirato y acetona), que usan músculo, corazón y cerebro. El hígado los fabrica pero no los usa.",
 "La síntesis de ácidos grasos ocurre en el citosol: la acetil-CoA sale de la mitocondria como citrato; la acetil-CoA carboxilasa (paso regulador, biotina; activada por citrato e insulina, inhibida por palmitoil-CoA y glucagón) forma malonil-CoA; la ácido graso sintasa usa NADPH y produce palmitato.",
 "El colesterol se sintetiza desde acetil-CoA; la HMG-CoA reductasa es el paso limitante (inhibida por colesterol y estatinas). Los triacilgliceroles y fosfolípidos se arman sobre glicerol-3-fosfato."
])

add("Metabolismo de compuestos nitrogenados", "Aminoácidos, ciclo de la urea y nucleótidos", [
 "Las transaminasas (con piridoxal fosfato, vitamina B6) pasan el grupo amino de los aminoácidos al α-cetoglutarato formando glutamato (ALT/GPT: alanina ⇄ piruvato; AST/GOT: aspartato ⇄ oxalacetato). La glutamato deshidrogenasa mitocondrial libera el amonio (desaminación oxidativa).",
 "El amonio es tóxico: en los tejidos se fija como glutamina (glutamina sintetasa, gasta ATP) y en el músculo como alanina (ciclo glucosa-alanina), que llevan el nitrógeno al hígado.",
 "Ciclo de la urea (hígado, parte en mitocondria y parte en citosol): carbamoil fosfato (carbamoil fosfato sintetasa I, activada por N-acetilglutamato) + ornitina → citrulina; + aspartato → argininosuccinato → arginina + fumarato; la arginasa libera urea y ornitina. Un nitrógeno viene del NH₄⁺ y el otro del aspartato. Cuesta 3 ATP (4 enlaces).",
 "Los esqueletos carbonados son glucogénicos (dan piruvato o intermediarios de Krebs) o cetogénicos (acetil-CoA o acetoacetato; leucina y lisina son exclusivamente cetogénicos).",
 "Derivados de aminoácidos: catecolaminas y hormonas tiroideas (tirosina), serotonina (triptófano), histamina (histidina), GABA (glutamato), creatina, hemo (glicina + succinil-CoA, por el ácido δ-aminolevulínico).",
 "Nucleótidos: se sintetizan de novo (purinas sobre ribosa-5-fosfato a partir del PRPP; pirimidinas armando primero el anillo) o por vías de recuperación. Las purinas se degradan a ácido úrico (xantina oxidasa; su exceso causa gota) y las pirimidinas a compuestos solubles. La nitrogenasa de bacterias fija N₂ a NH₃ con gran gasto de ATP."
])

add("Digestión", "Digestión y absorción de los nutrientes", [
 "La digestión es un proceso extracelular que hidroliza los alimentos en moléculas absorbibles con ayuda de procesos mecánicos y enzimas.",
 "Glúcidos: la α-amilasa salival y pancreática corta las uniones α1→4 del almidón; las disacaridasas del borde en cepillo (maltasa, sacarasa-isomaltasa, lactasa) dan monosacáridos. Glucosa y galactosa entran con SGLT1 (cotransporte con Na⁺); la fructosa, con GLUT5; salen a la sangre por GLUT2.",
 "Proteínas: la pepsina gástrica (activada por el HCl desde pepsinógeno) inicia la digestión; las proteasas pancreáticas (tripsina, activada por la enteroquinasa, que luego activa quimotripsina, elastasa y carboxipeptidasas) y las peptidasas del borde en cepillo terminan. Se absorben aminoácidos (cotransporte con Na⁺), di y tripéptidos.",
 "Lípidos: las sales biliares los emulsionan; la lipasa pancreática con colipasa da 2-monoacilglicerol y ácidos grasos, que forman micelas, entran al enterocito, se reesterifican y salen en quilomicrones por la linfa. Los de cadena corta y media van directo a la porta.",
 "La lactosa no digerida (déficit de lactasa) fermenta en el colon. La celulosa no se digiere y actúa como fibra."
])

add("Hormonas e integración metabólica", "Regulación hormonal e integración del metabolismo", [
 "Las hormonas hidrosolubles (insulina, glucagón, adrenalina) actúan sobre receptores de membrana y segundos mensajeros: el glucagón y la adrenalina (β) activan la adenilato ciclasa → AMPc → proteína quinasa A, que fosforila enzimas; la insulina activa un receptor tirosina quinasa que promueve desfosforilaciones. Las liposolubles (esteroides, tiroideas) regulan la transcripción.",
 "Estado alimentado (insulina alta): captación de glucosa en músculo y tejido adiposo (GLUT4), glucólisis, síntesis de glucógeno, lipogénesis y síntesis proteica.",
 "Ayuno (glucagón alto): glucogenólisis hepática las primeras horas; luego gluconeogénesis a partir de aminoácidos, lactato y glicerol; lipólisis y β-oxidación; en ayuno prolongado, cetogénesis, y el cerebro usa cuerpos cetónicos ahorrando proteínas.",
 "Cada órgano tiene su perfil: el hígado reparte (glucógeno, gluconeogénesis, cetogénesis, urea), el músculo usa glucosa, ácidos grasos y cuerpos cetónicos, el cerebro depende de glucosa (y cetonas en ayuno), el eritrocito solo de glucólisis anaeróbica, y el tejido adiposo almacena triglicéridos.",
 "Diabetes tipo 1 descompensada: sin insulina hay hiperglucemia, lipólisis y cetogénesis excesivas (cetoacidosis) y catabolismo proteico."
])

add("Vitaminas, minerales y xenobióticos", "Vitaminas, minerales, hemo y metabolismo de xenobióticos", [
 "Vitaminas hidrosolubles y su coenzima: B1 tiamina (TPP, descarboxilaciones como piruvato deshidrogenasa), B2 riboflavina (FAD, FMN), B3 niacina (NAD⁺, NADP⁺), B5 pantotenato (CoA), B6 piridoxina (PLP, transaminación), B8 biotina (carboxilaciones), B9 ácido fólico (transferencia de un carbono), B12 cobalamina (metilmalonil-CoA mutasa, metionina sintasa) y C ascórbico (hidroxilación del colágeno, antioxidante).",
 "Liposolubles: A (visión, diferenciación), D (absorción de calcio), E (antioxidante de membranas) y K (carboxilación de factores de coagulación II, VII, IX y X).",
 "El hemo se sintetiza desde glicina y succinil-CoA (δ-aminolevulínico sintasa, paso regulador) y se degrada a biliverdina y bilirrubina, que el hígado conjuga con ácido glucurónico.",
 "Los xenobióticos son compuestos extraños (fármacos, tóxicos), generalmente lipofílicos y con tendencia a acumularse. El hígado los vuelve más hidrosolubles en dos fases: fase I (funcionalización: oxidación por citocromo P450, reducción, hidrólisis) y fase II (conjugación con ácido glucurónico, sulfato, glutatión, acetilo, glicina o metilo). Luego se excretan por orina o bilis (a veces una fase III de transportadores)."
])

add("Fotosíntesis", "Fotosíntesis", [
 "La fotosíntesis ocurre en los cloroplastos: la fase luminosa en las membranas de los tilacoides y la fase oscura (ciclo de Calvin) en el estroma.",
 "Fase luminosa: la clorofila (pigmento principal, con Mg²⁺) y pigmentos accesorios captan la luz. En la fotofosforilación no cíclica el fotosistema II oxida el agua (fotólisis: el O₂ liberado proviene del agua), los electrones pasan por plastoquinona, citocromo b₆f y plastocianina al fotosistema I y reducen NADP⁺ a NADPH; el gradiente de protones genera ATP. La fotofosforilación cíclica solo produce ATP.",
 "Ciclo de Calvin: la rubisco fija CO₂ sobre ribulosa-1,5-bisfosfato; con ATP y NADPH se forma gliceraldehído-3-fosfato, que da glucosa y regenera la ribulosa. Por cada CO₂ fijado se gastan 3 ATP y 2 NADPH. La coenzima de óxido-reducción del ciclo es el NADPH."
])
