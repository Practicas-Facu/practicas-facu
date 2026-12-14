T = []
def add(t, tit, p, tb=None):
    d = {"t": t, "tit": tit, "p": p}
    if tb: d["tb"] = tb
    T.append(d)

add("Metodos de diseño", "Métodos de diseño de fármacos", [
 "El diseño de fármacos parte de un compuesto cabeza de serie (líder), obtenido de productos naturales, del azar (serendipia), de cribado masivo, del estudio de metabolitos o efectos secundarios, o del diseño racional basado en el blanco.",
 "Relación estructura-actividad (REA/SAR): se modifican partes de la molécula para identificar el farmacóforo (los grupos indispensables y su disposición espacial) y mejorar potencia, selectividad y farmacocinética.",
 "Estrategias de modificación: simplificación molecular (eliminar partes no esenciales de una molécula compleja, como de la cocaína a los anestésicos locales sintéticos o de la morfina a series más simples), disjunción, conjunción o hibridación molecular, homología (agregar o quitar CH₂), ramificación, ciclación o apertura de anillos, restricción conformacional, isosterismo y bioisosterismo (reemplazar grupos por otros de propiedades físicas o químicas parecidas: –OH/–NH₂, –COOH/tetrazol, H/F), introducción de grupos que modulan la lipofilia o el carácter electrónico.",
 "QSAR: relaciona cuantitativamente la actividad con descriptores fisicoquímicos (lipofilia log P o π, efectos electrónicos σ de Hammett, estéricos Es) mediante ecuaciones de Hansch. El diseño asistido por computadora usa la estructura del receptor (docking) o modelos del farmacóforo.",
 "Prodrogas y análogos rígidos son otras herramientas para mejorar las propiedades de un líder."
])
add("Métodos de diseño de fármacos", "Métodos de diseño de fármacos (resumen)", [
 "Ver el tema «Metodos de diseño»: cabeza de serie, relación estructura-actividad, simplificación y hibridación molecular, homología, bioisosterismo, QSAR y diseño asistido por computadora."])
add("Lipofilicidad y Anestesia General", "Lipofilia, coeficiente de partición y anestésicos generales", [
 "La lipofilia se expresa con el coeficiente de partición P (concentración en octanol / concentración en agua) o log P. Influye en absorción, distribución (paso de la barrera hematoencefálica), unión a proteínas, metabolismo y toxicidad. El log D considera la ionización a un pH dado. La regla de Lipinski sugiere log P ≤ 5 para buena absorción oral.",
 "Los grupos polares (OH, NH₂, COOH) bajan el log P; las cadenas carbonadas, halógenos y anillos aromáticos lo suben. La contribución de cada grupo se estima con la constante π de Hansch.",
 "Anestésicos generales inhalatorios (halotano, isoflurano, sevoflurano, desflurano, óxido nitroso) e intravenosos (tiopental, propofol, ketamina, etomidato). Teoría de Meyer-Overton: la potencia de los anestésicos inhalatorios se correlaciona con su liposolubilidad (coeficiente aceite/gas): a mayor liposolubilidad, menor concentración alveolar mínima (CAM) y más potencia. Hoy se sabe que actúan sobre proteínas (receptores GABA-A, NMDA, canales de potasio).",
 "La solubilidad en sangre (coeficiente sangre/gas) determina la velocidad de inducción y recuperación: los poco solubles (desflurano, óxido nitroso, sevoflurano) inducen y se eliminan rápido. Los halogenados con flúor son menos inflamables y más estables."
])
add("Anestesicos Fijos y Locales", "Anestésicos locales y fijos", [
 "Los anestésicos locales bloquean los canales de sodio voltaje dependientes desde el interior de la membrana e impiden la conducción nerviosa. Estructura típica: porción lipofílica (anillo aromático) – cadena intermedia con unión éster o amida – amina terciaria hidrofílica (ionizable, pKa 7,5-9).",
 "Ésteres (cocaína, procaína, tetracaína, benzocaína): se hidrolizan por pseudocolinesterasas plasmáticas, duración más corta, más alergias (metabolito ácido para-aminobenzoico). Amidas (lidocaína, bupivacaína, mepivacaína, ropivacaína, prilocaína): metabolismo hepático, más estables y de mayor duración. Truco: las amidas tienen dos «i» en el nombre.",
 "La forma no ionizada (base) atraviesa la membrana y la ionizada bloquea el canal desde adentro; en tejidos inflamados (pH ácido) predomina la forma ionizada y el efecto es menor. Mayor lipofilia da más potencia y duración; la unión a proteínas prolonga el efecto. Se asocian a vasoconstrictores (adrenalina) para prolongar la acción y reducir la toxicidad sistémica.",
 "La simplificación molecular de la cocaína llevó a la procaína: se mantuvo el éster aromático y la amina, eliminando el sistema tropánico. Se preparan como sales clorhidrato solubles en agua."
])
add("Antiepilépticos", "Antiepilépticos: mecanismos y estructura", [
 "Mecanismos: bloqueo de canales de sodio (fenitoína, carbamazepina, oxcarbazepina, lamotrigina, valproato), bloqueo de canales de calcio tipo T (etosuximida, valproato; útiles en ausencias), potenciación del GABA (benzodiazepinas y barbitúricos sobre el receptor GABA-A; vigabatrina inhibe la GABA-transaminasa; tiagabina inhibe la recaptación), reducción de la liberación de neurotransmisores (gabapentina, pregabalina sobre la subunidad α2δ; levetiracetam sobre SV2A) y antagonismo glutamatérgico (topiramato, perampanel).",
 "Muchos clásicos comparten un núcleo de ureido cíclico (–CO–NH–CO–) en anillos de 5 o 6 átomos: barbitúricos (pirimidintriona), hidantoínas (fenitoína), succinimidas (etosuximida) y oxazolidinedionas. Los sustituyentes en la posición 5 (fenilo, etilo) determinan la actividad y lipofilia.",
 "Interacciones: carbamazepina, fenitoína y fenobarbital son inductores enzimáticos; el valproato es inhibidor. La fenitoína tiene cinética saturable (no lineal)."
])
add("Antihistamínicos", "Antihistamínicos H1 y H2", [
 "La histamina actúa sobre receptores H1 (contracción de músculo liso bronquial e intestinal, vasodilatación, aumento de permeabilidad, prurito), H2 (secreción ácida gástrica), H3 y H4.",
 "Antihistamínicos H1 clásicos (primera generación): estructura general Ar₂X–C–C–N(CH₃)₂, con dos anillos aromáticos unidos a un átomo X (O en etanolaminas como difenhidramina; N en etilendiaminas; C en alquilaminas como clorfeniramina; y ciclos en fenotiazinas como prometazina y piperazinas). Son lipofílicos, atraviesan la barrera hematoencefálica: sedación y efectos anticolinérgicos.",
 "Segunda generación (loratadina, desloratadina, cetirizina, fexofenadina): más polares o sustratos de glicoproteína P, casi no pasan al SNC, menos sedantes. La cetirizina es metabolito ácido de la hidroxizina; la fexofenadina, de la terfenadina (retirada por arritmias).",
 "Antagonistas H2 (cimetidina, ranitidina, famotidina): conservan un anillo heterocíclico y una cadena flexible con un grupo polar no básico (cianoguanidina, nitroetenodiamina); la cimetidina inhibe el citocromo P450."
])
add("Antihistamínicos H1 y simplificación molecular", "Antihistamínicos H1 y simplificación molecular", [
 "Ver el tema «Antihistamínicos»: estructura Ar₂X–C–C–NR₂ y familias derivadas por modificación molecular."])
add("Antihistamínicos H1 y lipofilicidad", "Antihistamínicos H1 y lipofilicidad", [
 "La lipofilia de los antihistamínicos de primera generación explica su paso al SNC y la sedación; los de segunda generación son más polares (grupos carboxilo) y menos sedantes. Ver «Antihistamínicos»."])
add("Anestésicos locales", "Anestésicos locales (resumen)", ["Ver el tema «Anestesicos Fijos y Locales»: estructura aromático-intermedio-amina, ésteres frente a amidas, pKa y forma ionizada."])
add("Cannabinoides", "Cannabinoides", [
 "El sistema endocannabinoide incluye los receptores CB1 (SNC: efectos psicoactivos, analgesia, apetito) y CB2 (sistema inmune), ambos acoplados a proteína Gi, y los endocannabinoides anandamida y 2-araquidonilglicerol, sintetizados a demanda a partir de lípidos de membrana y degradados por FAAH y MAGL.",
 "Fitocannabinoides: Δ⁹-tetrahidrocannabinol (THC, agonista parcial CB1, psicoactivo) y cannabidiol (CBD, no psicoactivo, con efecto anticonvulsivante en epilepsias refractarias). Son muy lipofílicos (tricíclicos tipo dibenzopirano con cadena pentilo), se distribuyen en tejido graso y se metabolizan en el hígado (11-hidroxi-THC activo).",
 "Fármacos: dronabinol y nabilona (antieméticos, estimulantes del apetito), nabiximols (espasticidad en esclerosis múltiple), cannabidiol purificado (síndromes de Dravet y Lennox-Gastaut). En la Argentina el uso medicinal está regulado por la Ley 27.350."
])
add("Vías del dolor I (AINEs)", "AINE: mecanismo y relación estructura-actividad", [
 "Los AINE inhiben la ciclooxigenasa (COX), que transforma el ácido araquidónico en prostaglandinas y tromboxanos. COX-1 es constitutiva (protección gástrica, función renal, agregación plaquetaria); COX-2 es inducible en la inflamación. Efectos: analgésico, antipirético, antiinflamatorio y antiagregante (aspirina, irreversible por acetilación de la serina de la COX).",
 "Familias químicas: salicilatos (aspirina), derivados del ácido acético (indometacina, diclofenac, ketorolac), propiónico (ibuprofeno, naproxeno, ketoprofeno; el enantiómero S es el activo), fenámicos (ácido mefenámico), enólicos u oxicams (piroxicam, meloxicam), pirazolonas (dipirona) y coxibs selectivos de COX-2 (celecoxib, con un grupo sulfonamida que entra en el bolsillo lateral más amplio de la COX-2). El paracetamol es analgésico y antipirético con escasa acción antiinflamatoria.",
 "La mayoría son ácidos débiles (pKa 3-5) con un grupo ácido unido a un sistema aromático plano; están muy unidos a albúmina. Efectos adversos: gastrolesividad, toxicidad renal, riesgo cardiovascular (sobre todo coxibs), síndrome de Reye por aspirina en niños con infecciones virales."
])
add("Corticoides", "Corticoides: estructura y relación estructura-actividad", [
 "Derivan del pregnano (núcleo esteroide de 21 carbonos). Requisitos para actividad glucocorticoide: cetona en C3 y doble enlace Δ4, cetona en C20, OH en C11β (la cortisona es una prodroga que se reduce a cortisol) y OH en C21.",
 "Modificaciones: un doble enlace Δ1 (prednisona, prednisolona) aumenta la potencia glucocorticoide sobre la mineralocorticoide; el flúor en 9α aumenta ambas actividades (fludrocortisona, potente mineralocorticoide); la combinación 9α-F con sustituyentes en 16 (metilo o hidroxilo) anula el efecto mineralocorticoide (dexametasona, betametasona, triamcinolona). La esterificación en C21 o C17 modifica la solubilidad y la acción tópica o de depósito.",
 "Actúan sobre receptores intracelulares que regulan la transcripción (inhiben fosfolipasa A2 por lipocortinas, citoquinas y COX-2)."
])
add("Sulfonamidas", "Sulfonamidas antibacterianas y otros derivados", [
 "Las sulfonamidas son análogos estructurales del ácido para-aminobenzoico (PABA) e inhiben competitivamente la dihidropteroato sintetasa bacteriana, bloqueando la síntesis de ácido fólico; son bacteriostáticas. El trimetoprim inhibe la dihidrofolato reductasa: juntos (cotrimoxazol) bloquean dos pasos secuenciales y son sinérgicos.",
 "Requisitos estructurales: amino aromático libre en para (N4; si está sustituido debe liberarse in vivo, como en las prodrogas sulfasalazina o succinilsulfatiazol), el anillo bencénico para-disustituido y el grupo sulfonamida (N1). Sustituir N1 con heterociclos (sulfadiazina, sulfametoxazol) baja el pKa (≈ 6-7), aumenta la potencia y la solubilidad en orina (menos cristaluria).",
 "El grupo sulfonamida aparece también en diuréticos (tiazidas, furosemida, acetazolamida como inhibidor de la anhidrasa carbónica), hipoglucemiantes (sulfonilureas) y coxibs. Prontosil fue la primera sulfonamida: una prodroga azoica que libera sulfanilamida."
])
add("Antihipertensivos y grupo guanidino", "Antihipertensivos y el grupo guanidino", [
 "El grupo guanidino (–NH–C(=NH)–NH₂) es muy básico (pKa ≈ 13), está protonado a pH fisiológico y forma interacciones iónicas y puentes de hidrógeno fuertes. Aparece en la arginina, en antihipertensivos como la guanetidina (bloqueante adrenérgico neuronal), clonidina (agonista α2 central, con un imidazolina relacionada), en la metformina (biguanida) y en la cimetidina (cianoguanidina, modificada para bajar la basicidad).",
 "Grupos de antihipertensivos: diuréticos, β-bloqueantes (ariloxipropanolaminas como propranolol, atenolol), IECA (captopril, enalapril, que imitan el sustrato de la enzima: grupo que quela el zinc –SH o –COOH), ARA II (losartán, con un tetrazol bioisóstero del carboxilo), bloqueantes cálcicos (dihidropiridinas como nifedipina, amlodipina; verapamilo, diltiazem), α1-bloqueantes (prazosina) y agonistas α2 centrales."
])
add("Prodrogas", "Prodrogas", [
 "Una prodroga es un compuesto inactivo (o poco activo) que se transforma en el organismo, química o enzimáticamente, en el fármaco activo. Objetivos: mejorar absorción o solubilidad, prolongar la acción, aumentar la selectividad por un tejido, disminuir efectos adversos o irritación, enmascarar sabores y mejorar la estabilidad.",
 "Tipos: prodrogas transportadoras (el fármaco unido a un grupo transportador por un enlace lábil, como ésteres hidrolizados por esterasas: enalapril → enalaprilato, valaciclovir, ésteres de corticoides o de cloranfenicol palmitato para enmascarar sabor) y bioprecursores (se activan por una transformación metabólica de la molécula: cortisona → cortisol, prontosil → sulfanilamida por azorreducción, omeprazol activado en medio ácido, clopidogrel por el citocromo P450).",
 "Ejemplos de selectividad: sulfasalazina liberada en el colon por azorreductasas bacterianas; levodopa, que cruza la barrera hematoencefálica por un transportador de aminoácidos y se convierte en dopamina."
])
add("Cuestionario 1 (desarrollado)", "Conceptos generales de química medicinal", [
 "La química medicinal diseña, sintetiza y estudia fármacos, relacionando su estructura con la actividad, el mecanismo de acción y la farmacocinética.",
 "La acción de un fármaco depende de su interacción con un blanco (receptor, enzima, canal, transportador) mediante uniones iónicas, puentes de hidrógeno, interacciones dipolares, hidrofóbicas y de van der Waals; las covalentes son raras e irreversibles. La estereoquímica importa: los enantiómeros pueden diferir en actividad (eutómero y distómero).",
 "Propiedades fisicoquímicas clave: lipofilia (log P), grado de ionización (pKa y pH, ecuación de Henderson-Hasselbalch), solubilidad y tamaño molecular. Determinan absorción, distribución, metabolismo y excreción."
])
