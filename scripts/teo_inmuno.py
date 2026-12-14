T = []
def add(t, tit, p, tb=None):
    d = {"t": t, "tit": tit, "p": p}
    if tb: d["tb"] = tb
    T.append(d)

add("Inmunología general", "Organización del sistema inmune", [
 "El sistema inmune defiende contra agentes extraños y células alteradas, y distingue lo propio de lo ajeno (tolerancia). Tiene dos brazos que cooperan: la inmunidad innata (inmediata, inespecífica, sin memoria) y la adaptativa (lenta la primera vez, específica, con memoria).",
 "Órganos linfoides primarios: médula ósea (origen de todas las células y maduración de linfocitos B) y timo (maduración de linfocitos T). Secundarios: ganglios linfáticos, bazo y tejido linfoide asociado a mucosas (MALT), donde los linfocitos encuentran a los antígenos.",
 "Antígeno: molécula reconocida por anticuerpos o receptores T; inmunógeno: la que además induce respuesta. El epítope es la porción reconocida. Los haptenos son pequeños: solo son inmunogénicos unidos a un carrier proteico.",
 "Inmunidad humoral (anticuerpos de linfocitos B y plasmocitos) contra patógenos extracelulares y toxinas; celular (linfocitos T) contra patógenos intracelulares y células tumorales. Puede ser activa (infección o vacuna) o pasiva (anticuerpos transferidos: placenta, leche, suero)."
])

add("Inmunidad innata e inflamación", "Inmunidad innata, complemento e inflamación", [
 "Barreras: piel, mucosas, moco, lisozima, pH ácido, microbiota. Células: neutrófilos (primeros en llegar, fagocitan), macrófagos (fagocitan y presentan antígeno), células dendríticas (principales presentadoras a linfocitos T vírgenes), NK (matan células infectadas o tumorales sin MHC I), eosinófilos (parásitos), basófilos y mastocitos (histamina).",
 "Reconocen patrones moleculares asociados a patógenos (PAMP, como LPS o ARN viral) con receptores como los Toll (TLR) y activan la producción de citoquinas (IL-1, IL-6, TNF-α, interferones tipo I).",
 "El complemento es un conjunto de proteínas plasmáticas que se activa en cascada por la vía clásica (complejos antígeno-anticuerpo IgG o IgM), alternativa (superficie microbiana) o de las lectinas. Funciones: opsonización (C3b), inflamación y quimiotaxis (anafilatoxinas C3a y C5a) y lisis por el complejo de ataque a membrana (C5b-C9).",
 "Inflamación aguda: vasodilatación y aumento de permeabilidad (rubor, calor, tumor, dolor y pérdida de función); los leucocitos ruedan (selectinas), se adhieren (integrinas), migran por diapédesis y llegan por quimiotaxis al foco, donde fagocitan. La fiebre y las proteínas de fase aguda (PCR) se deben a IL-1, IL-6 y TNF."
])

add("Inmunoglobulinas y linfocitos B", "Anticuerpos y respuesta humoral", [
 "Las inmunoglobulinas tienen dos cadenas pesadas y dos livianas (κ o λ) unidas por puentes disulfuro. La región variable (Fab) une el antígeno; la constante (Fc) define la clase y las funciones efectoras. La papaína corta en dos Fab y un Fc; la pepsina da un F(ab')₂.",
 "Los linfocitos B reconocen antígenos nativos con su BCR (IgM e IgD de membrana). Con ayuda de los T helper (antígenos T dependientes) proliferan, cambian de clase (switch), maduran la afinidad en los centros germinales y se diferencian en plasmocitos y células de memoria. Los antígenos T independientes (polisacáridos) dan sobre todo IgM sin memoria.",
 "La respuesta primaria tiene latencia y es principalmente IgM; la secundaria es más rápida, intensa y de IgG de mayor afinidad.",
 "Funciones de los anticuerpos: neutralización de toxinas y virus, opsonización, activación del complemento, citotoxicidad celular dependiente de anticuerpos (ADCC) y defensa de mucosas.",
 "La diversidad de anticuerpos se genera por recombinación de segmentos génicos V(D)J, diversidad en las uniones e hipermutación somática."
], [{"t": "Clases de inmunoglobulinas", "h": ["Clase", "Estructura", "Características"], "rows": [
 ["IgG", "Monómero", "La más abundante en suero; atraviesa la placenta; respuesta secundaria; opsoniza y activa complemento"],
 ["IgM", "Pentámero (cadena J)", "Primera en la respuesta primaria; la mejor activadora del complemento; receptor B (monómero)"],
 ["IgA", "Dímero secretor (cadena J + componente secretor)", "Mucosas, saliva, lágrimas, leche materna"],
 ["IgE", "Monómero", "Se une a mastocitos y basófilos; alergia (tipo I) y parásitos"],
 ["IgD", "Monómero", "Receptor de linfocitos B vírgenes"]]}])

add("Linfocitos T y presentación antigénica", "MHC, presentación antigénica y linfocitos T", [
 "Los linfocitos T reconocen péptidos presentados por moléculas del complejo mayor de histocompatibilidad (MHC, en humanos HLA) mediante su TCR, asociado al CD3.",
 "MHC clase I está en todas las células nucleadas y presenta péptidos de proteínas citosólicas (virales, tumorales) a los linfocitos T CD8 citotóxicos. MHC clase II está en las células presentadoras profesionales (dendríticas, macrófagos, linfocitos B) y presenta péptidos de antígenos endocitados a los CD4 helper.",
 "La activación del T virgen necesita dos señales: reconocimiento péptido-MHC por el TCR y coestimulación (B7 de la presentadora con CD28 del T); sin la segunda se induce anergia. Luego la IL-2 promueve la proliferación.",
 "Los CD4 se diferencian según las citoquinas: Th1 (IFN-γ, activan macrófagos, inmunidad celular), Th2 (IL-4, IL-5, IL-13: IgE, eosinófilos, parásitos y alergia), Th17 (IL-17, neutrófilos, hongos y bacterias extracelulares) y T reguladores (Foxp3, IL-10, TGF-β: tolerancia). Los CD8 matan células blanco con perforinas, granzimas y Fas-FasL.",
 "En el timo se seleccionan positivamente los T que reconocen el MHC propio y negativamente los que reconocen con alta afinidad antígenos propios (tolerancia central)."
], [{"t": "MHC I vs MHC II", "h": ["", "MHC clase I", "MHC clase II"], "rows": [
 ["Dónde está", "Todas las células nucleadas", "Presentadoras profesionales"], ["Origen del antígeno", "Endógeno (citosol, proteasoma)", "Exógeno (endosomas)"], ["Presenta a", "Linfocitos T CD8", "Linfocitos T CD4"]]}])

add("Hipersensibilidad y autoinmunidad", "Hipersensibilidad, autoinmunidad e inmunodeficiencias", [
 "Las hipersensibilidades son respuestas inmunes exageradas o inapropiadas que dañan al huésped. Clasificación de Gell y Coombs: tipo I inmediata mediada por IgE (sensibilización previa; el alérgeno entrecruza IgE en mastocitos, que liberan histamina, leucotrienos y prostaglandinas: rinitis, asma, urticaria, anafilaxia); tipo II citotóxica por anticuerpos IgG o IgM contra antígenos de la superficie celular (reacción transfusional, enfermedad hemolítica del recién nacido por Rh, anemias hemolíticas autoinmunes, miastenia gravis, Graves); tipo III por inmunocomplejos que se depositan en vasos, articulaciones o glomérulos y activan complemento (enfermedad del suero, reacción de Arthus, lupus, glomerulonefritis postestreptocócica); tipo IV retardada, mediada por linfocitos T (prueba de la tuberculina, dermatitis de contacto, rechazo de injertos, granulomas).",
 "La anafilaxia es la forma sistémica de la tipo I: vasodilatación generalizada, broncoespasmo y edema; se trata con adrenalina.",
 "La autoinmunidad es la pérdida de tolerancia a lo propio. Intervienen la predisposición genética (ciertos HLA), el mimetismo molecular con antígenos infecciosos, la liberación de antígenos secuestrados y fallas de los T reguladores. Puede ser órgano-específica (diabetes tipo 1, tiroiditis de Hashimoto, Graves, miastenia) o sistémica (lupus, artritis reumatoidea).",
 "Inmunodeficiencias: primarias (genéticas: agammaglobulinemia ligada al X, déficit de IgA, inmunodeficiencia combinada severa, síndrome de DiGeorge) o secundarias (VIH, desnutrición, fármacos inmunosupresores)."
], [{"t": "Hipersensibilidades", "h": ["Tipo", "Mediador", "Tiempo", "Ejemplos"], "rows": [
 ["I inmediata", "IgE, mastocitos", "Minutos", "Alergias, asma, anafilaxia"],
 ["II citotóxica", "IgG/IgM contra antígenos celulares, complemento", "Horas", "Transfusión incompatible, eritroblastosis fetal, miastenia"],
 ["III inmunocomplejos", "Complejos Ag-Ac, complemento, neutrófilos", "Horas a días", "Enfermedad del suero, Arthus, lupus"],
 ["IV retardada", "Linfocitos T, macrófagos", "48-72 h", "Tuberculina, dermatitis de contacto, rechazo"]]}])

add("Vacunas, trasplante e inmunodiagnóstico", "Vacunas, trasplantes y técnicas inmunológicas", [
 "Las vacunas inducen inmunidad activa y memoria sin la enfermedad. Tipos: atenuadas (microorganismos vivos debilitados: respuesta fuerte y duradera, no aptas para inmunosuprimidos ni embarazadas), inactivadas, de subunidades o recombinantes, toxoides (toxinas inactivadas: tétanos, difteria), conjugadas (polisacárido unido a proteína para lograr respuesta T dependiente en niños) y de ARNm o vectores virales. Los adyuvantes (sales de aluminio) potencian la respuesta. Los sueros e inmunoglobulinas dan inmunidad pasiva inmediata y transitoria.",
 "Trasplante: el rechazo se debe sobre todo a la incompatibilidad HLA. Puede ser hiperagudo (minutos, anticuerpos preformados), agudo (semanas, linfocitos T) o crónico (meses a años, daño vascular). Se previene con compatibilidad ABO y HLA y con inmunosupresores (ciclosporina, tacrolimus, corticoides). En el trasplante de médula puede haber enfermedad injerto contra huésped.",
 "Técnicas: aglutinación (grupos sanguíneos, antígenos particulados), precipitación e inmunodifusión (antígenos solubles), ELISA (anticuerpo o antígeno marcado con enzima; muy usado en serología), inmunofluorescencia, Western blot (confirmación), citometría de flujo (poblaciones celulares por sus CD) y anticuerpos monoclonales obtenidos por hibridomas. El test de Coombs directo detecta anticuerpos sobre los glóbulos rojos; el indirecto, anticuerpos libres en el suero."
])
