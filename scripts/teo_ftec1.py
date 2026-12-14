T = []
def add(t, tit, p, tb=None):
    d = {"t": t, "tit": tit, "p": p}
    if tb: d["tb"] = tb
    T.append(d)

add("Introducción a la farmacotecnia", "Qué estudia la tecnología farmacéutica y cómo se clasifican los medicamentos", [
 "La farmacotecnia (tecnología farmacéutica) es la ciencia aplicada que transforma un principio activo en una forma farmacéutica: elige excipientes, operaciones y envase para que el fármaco sea estable, dosificable, aceptable para el paciente y llegue a su sitio de acción.",
 "Conceptos base: el principio activo (droga o IFA) es lo que produce el efecto; el excipiente es todo lo demás (vehículo, conservador, corrector, etc.); la forma farmacéutica es la presentación física final (solución, jarabe, comprimido, pomada, inyectable…); el medicamento es la forma farmacéutica lista para usar con su rótulo y envase.",
 "Según cómo se preparan, los medicamentos pueden ser magistrales (los prepara el farmacéutico para un paciente concreto según una receta), oficinales (fórmulas descritas en la Farmacopea, que la farmacia puede tener preparadas) o industriales/especialidades (producidos en serie con registro sanitario).",
 "Según su composición pueden ser simples (un solo activo) o compuestos (varios); según su naturaleza, químicos (sintéticos), galénicos o de origen vegetal/animal, biológicos, etc. También se distinguen los alopáticos (curar con efectos contrarios a la enfermedad) de los homeopáticos (principio de similitud y diluciones extremas).",
 "La Farmacopea Argentina es el código oficial: fija monografías de materias primas, excipientes y productos terminados, métodos generales de análisis, reactivos y fórmulas oficinales. Lo que figura en ella es obligatorio para preparar y controlar medicamentos en el país.",
 "Las Buenas Prácticas de Preparación (BPP) en farmacia exigen personal capacitado bajo responsabilidad del farmacéutico, un laboratorio separado, limpio, con superficies lavables y buena iluminación, materias primas con certificado y ficha de ingreso, equipamiento calibrado y documentación: cada preparado magistral se asienta por número en el Libro Recetario, con su procedimiento, lote y rótulo.",
 "Pasos básicos de una preparación magistral: interpretar y validar la receta (dosis, compatibilidades), calcular cantidades, pesar/medir con verificación, elaborar siguiendo el procedimiento, controlar (aspecto, volumen/peso, pH si corresponde), envasar, rotular (rótulo rojo para uso interno; rojo y blanco o con leyenda de uso externo para uso externo, más el emblema de veneno cuando corresponde) y registrar."
], [
 {"t": "Estupefacientes y psicotrópicos: compra, dispensación y registro", "h": ["Lista", "Compra (farmacia/droguería)", "Dispensación", "Registro"], "rows": [
  ["Estupefacientes I", "Vale oficial", "Receta oficial archivada", "Libro recetario + libro de estupefacientes"],
  ["Estupefacientes II", "Vale oficial", "Receta oficial", "Libro de estupefacientes"],
  ["Estupefacientes III", "Vale oficial", "Receta común archivada", "Libro recetario"],
  ["Estupefacientes IV", "—", "Uso prohibido", "—"],
  ["Psicotrópicos I", "Vale oficial", "Receta oficial archivada", "Libro recetario + libro de psicotrópicos"],
  ["Psicotrópicos II", "Vale oficial", "Receta común archivada", "Libro recetario"],
  ["Psicotrópicos III-IV", "Sin vale", "Receta común archivada", "Libro recetario"]]},
 {"t": "Operaciones farmacéuticas", "h": ["Tipo", "Qué hace", "Ejemplos"], "rows": [
  ["Mecánicas", "Actúan sobre la droga sin cambiar su composición", "Pulverización, tamizado, mezclado, filtración, expresión"],
  ["Físicas", "Cambian el estado físico", "Disolución, fusión, evaporación, destilación, cristalización"],
  ["Químicas", "Modifican la composición", "Salificación, saponificación, neutralización"]]}
])

add("Agua para uso farmacéutico", "Tipos de agua, cómo se obtienen y cómo se conservan", [
 "El agua es el excipiente más usado: vehículo de soluciones, jarabes e inyectables, medio de extracción y líquido de lavado de equipos y envases. Por eso la Farmacopea define calidades distintas según el uso.",
 "El agua potable es el punto de partida: transparente, incolora, inodora e insípida, apta para consumo; contiene sales, aire y CO₂ disueltos. Sirve para lavar y como materia prima para obtener las demás aguas, pero no para preparar medicamentos.",
 "El agua purificada se obtiene del agua potable por destilación, intercambio iónico, ósmosis inversa o combinaciones (en la industria es típico ósmosis inversa + resinas o ósmosis inversa + electrodesionización). Se usa para preparados no estériles. Se controlan conductividad, carbono orgánico total (TOC) y recuento microbiano.",
 "El agua para inyectables (API/WFI) debe además estar libre de pirógenos (endotoxinas): se obtiene clásicamente por destilación (el método de referencia) y se controla con el ensayo de endotoxinas bacterianas (LAL). El agua estéril para inyectables es la misma agua, envasada y esterilizada en su envase final.",
 "Para no recontaminarse, el agua se almacena en tanques de acero inoxidable con recirculación continua y temperatura alta (alrededor de 80 °C) o se usa enseguida; los circuitos evitan zonas muertas y se sanitizan periódicamente."
], [
 {"t": "Calidades de agua", "h": ["Tipo", "Obtención", "Uso", "Controles clave"], "rows": [
  ["Potable", "Red (potabilización)", "Lavado, materia prima", "Microbiología, cloruros, nitratos, sulfatos, metales"],
  ["Purificada", "Destilación, intercambio iónico, ósmosis inversa, EDI", "Preparados no estériles", "Conductividad, TOC, recuento"],
  ["Para inyectables", "Destilación (o ósmosis + otros validados)", "Parenterales, oftálmicos", "Lo anterior + endotoxinas (LAL)"],
  ["Estéril para inyectables", "API envasada y esterilizada", "Reconstitución, diluyente", "Esterilidad + endotoxinas"]]}
])

add("Excipientes", "Para qué sirven los excipientes y qué familias existen", [
 "Un excipiente es toda sustancia de la fórmula distinta del principio activo. Idealmente es inerte farmacológicamente, pero no es «nada»: condiciona estabilidad, liberación, absorción, sabor y aceptación del medicamento.",
 "Requisitos generales: inocuo a la dosis usada, compatible con el activo y con el envase, estable, de calidad farmacopeica y con función justificada en la fórmula.",
 "En líquidos las familias principales son: vehículos (agua, alcohol, glicerina, propilenglicol, aceites), cosolventes y solubilizantes (tensioactivos, ciclodextrinas), reguladores de pH (buffers), isotonizantes (NaCl, glucosa), conservadores antimicrobianos (parabenos, ácido benzoico/benzoato, sorbato, cloruro de benzalconio), antioxidantes (bisulfito, metabisulfito, ácido ascórbico, BHA/BHT, tocoferol), secuestrantes (EDTA), viscosantes (derivados de celulosa, gomas, carbómeros) y correctivos organolépticos (edulcorantes, saborizantes, colorantes).",
 "En sólidos se agregan diluyentes, aglutinantes, disgregantes, lubricantes/deslizantes y recubrimientos (ver el tema de formas sólidas).",
 "Los conservadores son necesarios en todo preparado acuoso multidosis; se eligen por su espectro, el pH de la fórmula (los ácidos débiles como benzoico y sórbico actúan en forma no disociada, a pH ácido) y su compatibilidad (los tensioactivos no iónicos y algunos polímeros pueden inactivarlos)."
], [
 {"t": "Excipientes de formas líquidas", "h": ["Función", "Ejemplos"], "rows": [
  ["Vehículo / cosolvente", "Agua, etanol, glicerina, propilenglicol, PEG 300-400, aceites vegetales"],
  ["Conservador", "Metil y propilparabeno, ácido benzoico/benzoato de Na, ácido sórbico/sorbato de K, cloruro de benzalconio"],
  ["Antioxidante", "Bisulfito y metabisulfito de Na (hidrosolubles), BHA, BHT, tocoferol (liposolubles), ácido ascórbico"],
  ["Secuestrante", "EDTA disódico, ácido cítrico"],
  ["Regulador de pH", "Buffers citrato, fosfato, acetato, borato"],
  ["Viscosante", "Metil/carboximetil/hidroxipropilmetilcelulosa, goma xántica, carbómeros, PVP"],
  ["Edulcorante", "Sacarosa, sorbitol, sacarina, aspartamo, sucralosa"],
  ["Humectante / tensioactivo", "Polisorbatos (Tween), ésteres de sorbitano (Span), laurilsulfato de Na"]]}
])

add("Disolución y solubilidad", "Cómo se expresa la solubilidad, qué la modifica y cómo aumentarla", [
 "Una solución es un sistema homogéneo de una sola fase. Importa en farmacia porque es una forma farmacéutica en sí misma, un paso intermedio para elaborar otras, y porque solo el fármaco disuelto atraviesa membranas: solubilidad y velocidad de disolución condicionan la absorción.",
 "La solubilidad (coeficiente de solubilidad) es la máxima cantidad de soluto que se disuelve en una cantidad dada de solvente a una temperatura dada, formando una solución saturada. La Farmacopea la expresa con términos descriptivos según las partes de solvente necesarias para disolver 1 parte de soluto.",
 "La disolución ocurre en etapas: se rompen las uniones soluto-soluto (energía de red), se abre una cavidad en el solvente rompiendo uniones solvente-solvente, y la molécula de soluto se ubica en la cavidad formando uniones soluto-solvente (solvatación). Se disuelve bien cuando estas últimas compensan las anteriores: «lo semejante disuelve a lo semejante».",
 "Factores que influyen: polaridad y capacidad de formar puentes de hidrógeno del soluto y el solvente (grupos –OH, –COOH, –NH₂, –SO₃H aumentan la hidrosolubilidad); el peso molecular (al polimerizar baja la solubilidad: la glucosa es soluble, el glucógeno y la celulosa no); la temperatura (casi siempre aumenta la solubilidad si la disolución es endotérmica); la constante dieléctrica del medio; el pH (en ácidos y bases débiles la forma ionizada es más soluble); la fuerza iónica (salting in aumenta, salting out precipita) y el estado sólido (las formas amorfas y los polimorfos metaestables son más solubles que los cristales estables).",
 "La velocidad de disolución (ecuación de Noyes-Whitney) crece con la superficie expuesta (partícula más chica), con la solubilidad y con la agitación, y disminuye con la viscosidad del medio y el espesor de la capa de difusión.",
 "Para aumentar la solubilidad se puede modificar la molécula (formar sales, profármacos más polares), modificar el cristal (formas amorfas, polimorfos, dispersiones sólidas, coprecipitados, micronización) o modificar el solvente: cosolvencia (agregar alcohol, propilenglicol, glicerina), micelación con tensioactivos, complejos de inclusión con ciclodextrinas, o usar un intermediario (hidrótropo) que forma un complejo soluble, como el benzoato de sodio con la cafeína o el ioduro de potasio con el yodo.",
 "Vocabulario de la cátedra: cosolvente es otro solvente agregado para ayudar a disolver; intermediario es la sustancia que facilita la solubilidad formando un complejo; coadyuvante es la que ayuda a la acción terapéutica del activo."
], [
 {"t": "Términos de solubilidad (partes de solvente por 1 parte de soluto)", "h": ["Término", "Partes de solvente"], "rows": [
  ["Muy soluble", "< 1"], ["Fácilmente soluble", "1-10"], ["Soluble", "10-30"], ["Moderadamente soluble", "30-100"],
  ["Poco soluble", "100-1 000"], ["Muy poco soluble", "1 000-10 000"], ["Prácticamente insoluble", "> 10 000"]]},
 {"t": "Estrategias de solubilización (ejemplos de la cátedra)", "h": ["Estrategia", "Ejemplo"], "rows": [
  ["Salificación", "Sulfatiazol + NaOH → sal sódica soluble"],
  ["Cosolvencia", "Fenobarbital en propilenglicol + agua"],
  ["Micelación", "Vitamina A con polisorbato 80"],
  ["Intermediario / complejo", "Cafeína + benzoato de sodio; yodo + ioduro de potasio (Lugol)"],
  ["Inclusión", "Ciclodextrinas que alojan la molécula hidrófoba"]]}
])

add("Soluciones simples y compuestas", "Clasificación de las soluciones y fórmulas oficinales clásicas", [
 "Las soluciones se clasifican por el estado físico de soluto y solvente (sólido en líquido, líquido en líquido, gas en líquido…), por el tamaño de partícula (verdaderas < 1 nm, coloidales 1 nm-1 µm, suspensiones mayores), por la forma de obtención (espontáneas, por intermedio, extractivas) y por sus componentes (simples, compuestas, fisiológicas).",
 "Soluciones simples: un solo soluto en el solvente. Ejemplos oficinales: glucosa isotónica (5 %) e hipertónica, agua de cal (solución saturada de hidróxido de calcio, antiácido y astringente), agua boricada, fenol líquido (antiséptico, tóxico), colirio de nitrato de plata, amoníaco diluido (rubefaciente), formaldehído (formol, antibacteriano y conservador de tejidos, lleva emblema de veneno) y ácido clorhídrico diluido.",
 "Soluciones compuestas: dos o más solutos. Ejemplos: agua de Dalibour (sulfato de cobre + sulfato de cinc + alcanfor, antiséptica y astringente), solución de acetato básico de plomo (extracto de Saturno) y su dilución el agua blanca o agua de Goulard (astringentes, de uso externo y tóxicas), solución de Dakin (hipoclorito de sodio), povidona yodada (antiséptico de heridas).",
 "Soluciones fisiológicas: imitan los líquidos del organismo en tonicidad y, si es posible, en composición iónica. La solución fisiológica (NaCl 0,9 %) es isotónica; la de Ringer (triclorurada) aporta Na⁺, K⁺ y Ca²⁺; la de Ringer-lactato (Hartmann) agrega lactato como precursor de bicarbonato para corregir acidosis.",
 "Soluciones por intermedio: el activo poco soluble se disuelve gracias a un tercer componente, por ejemplo la cafeína inyectable con benzoato de sodio o la solución de Lugol, en la que el yodo se disuelve como triyoduro gracias al ioduro de potasio.",
 "Rotulado: rótulo rojo para uso interno; rojo y blanco (o leyenda «uso externo») para uso externo; se agrega el emblema de veneno para sustancias tóxicas."
], [
 {"t": "Soluciones fisiológicas", "h": ["Solución", "Composición", "Uso"], "rows": [
  ["Fisiológica (salina normal)", "NaCl 0,9 %", "Vehículo, reposición de volumen"],
  ["Ringer (triclorurada)", "NaCl + KCl + CaCl₂", "Reposición de líquidos y electrolitos"],
  ["Ringer-lactato (Hartmann)", "Ringer + lactato de sodio", "Reposición con corrección de acidosis"],
  ["Glucosa 5 %", "Glucosa en agua", "Isotónica, aporte calórico y de agua"]]}
])

add("Formas farmacéuticas líquidas", "Alcoholes, formas extractivas, pociones, jarabes, elixires y melitos", [
 "Los solventes no acuosos usados en farmacia deben ser atóxicos, fisiológicamente aceptables, compatibles con la fórmula y ayudar a la estabilidad. Los principales son etanol, glicerina, propilenglicol y PEG líquidos.",
 "Grado alcohólico: es el porcentaje en volumen de etanol a 15 °C (grado real). Medido a otra temperatura se obtiene el grado aparente, que se corrige aproximadamente con: grado real = grado aparente + (15 − t)·0,4 (si se mide por encima de 15 °C el aparente da de más y se resta). Al diluir alcoholes hay contracción de volumen, por eso se usan tablas o la regla del paralelogramo (Coblentz) en lugar de una simple regla de tres en volumen.",
 "El alcohol de uso externo suele desnaturalizarse (se le agregan sustancias de mal sabor y un colorante como la eosina) para que no se beba.",
 "Formas que usan alcohol: alcoholados o tinturas (extracción de drogas vegetales con alcohol), alcoholatos (destilados de drogas con alcohol), alcoholaturos (de plantas frescas), gliceroalcoholados y extractos (fluidos, blandos o secos, según cuánto se concentre el líquido extractivo).",
 "La extracción separa los componentes solubles de una droga con un menstruo. Métodos: maceración (contacto prolongado en frío, en una o varias etapas), digestión (maceración en caliente, alrededor de 60 °C), infusión (verter el agua hirviendo y dejar reposar), decocción (hervir con la droga), percolación o lixiviación (el solvente atraviesa la droga en columna, más exhaustiva) y difusión. Los jugos se obtienen por expresión, incisión o calor.",
 "Las pociones son preparaciones líquidas acuosas de uso oral, edulcoradas, que se toman por cucharadas. Pueden ser poción-solución (hidrolados, jarabes, elixires, melitos, limonadas), poción-suspensión o poción-emulsión.",
 "El jarabe simple es una solución casi saturada de sacarosa (850 g de azúcar en agua hasta unos 1 000 g, alrededor de 64-65 % p/p). La alta concentración de azúcar baja la actividad de agua y lo hace autoconservado; si se diluye, fermenta. Se controla su densidad (≈ 1,32), ausencia de azúcares reductores (Fehling) y de dextrinas. Se conserva en envases chicos, llenos y al abrigo de la luz.",
 "Los elixires son soluciones hidroalcohólicas edulcoradas y aromatizadas; se absorben rápido y se clasifican por su graduación (débiles < 20°, medios ≈ 20°, fuertes > 20°). Los isoelixires combinan uno de alta y otro de baja graduación para ajustar el grado. Los melitos usan miel en lugar de azúcar y los oximelitos, miel con vinagre. Las limonadas son pociones aciduladas (por ejemplo, la purgante de citrato de magnesio)."
], [
 {"t": "Pociones-solución según su base", "h": ["Tipo", "Base"], "rows": [
  ["Hidrolado", "Agua"], ["Jarabe", "Agua + sacarosa"], ["Elixir / isoelixir", "Agua + jarabe + alcohol"],
  ["Melito / oximelito", "Miel (con vinagre en el oximelito)"], ["Limonada", "Agua azucarada acidulada"]]},
 {"t": "Métodos de extracción", "h": ["Método", "Condición"], "rows": [
  ["Maceración", "Contacto en frío, días; simple o fraccionada"], ["Digestión", "Maceración en caliente (~60 °C)"],
  ["Infusión", "Agua hirviendo vertida sobre la droga, reposo"], ["Decocción", "Ebullición junto con la droga"],
  ["Percolación", "El menstruo fluye a través de la droga en columna"]]}
])

add("Sistemas dispersos", "Fase dispersa, fase dispersante y estabilidad de los coloides", [
 "Un sistema disperso tiene una fase dispersa (partículas, gotas o burbujas) distribuida en una fase continua o dispersante. Según el tamaño de la fase dispersa se habla de dispersiones moleculares (soluciones verdaderas, < 1 nm), coloidales (1 nm-1 µm) o groseras (> 1 µm: suspensiones y emulsiones).",
 "Los coloides pueden ser liófilos (afines al medio, como gelatina o goma arábiga en agua: se dispersan espontáneamente y son estables) o liófobos (sin afinidad, como oro u azufre coloidal en agua: necesitan energía para formarse y son inestables). Los coloides de asociación son micelas formadas por tensioactivos por encima de la concentración micelar crítica.",
 "Propiedades: efecto Tyndall (dispersan la luz), movimiento browniano, difusión lenta, baja presión osmótica, adsorción por su gran superficie y carga eléctrica superficial.",
 "La carga superficial genera una doble capa eléctrica; el potencial zeta (en el plano de deslizamiento) mide la repulsión entre partículas. Un potencial zeta alto en valor absoluto da un sistema desfloculado y estable frente a la agregación; al reducirlo con electrolitos se produce floculación (regla de Schulze-Hardy: más eficaces los iones de mayor carga).",
 "Los coloides liófilos protegen a los liófobos de la floculación por los electrolitos (coloide protector). Una alta concentración de sales puede deshidratar un coloide liófilo y precipitarlo (salting out)."
], [
 {"t": "Clasificación por tamaño", "h": ["Sistema", "Tamaño de la fase dispersa", "Ejemplo"], "rows": [
  ["Solución verdadera", "< 1 nm", "NaCl en agua"], ["Coloidal", "1 nm-1 µm", "Micelas, gelatina, sílice coloidal"],
  ["Grosero", "> 1 µm", "Suspensiones, emulsiones"]]}
])

add("Reología", "Cómo fluyen los sistemas farmacéuticos y por qué importa", [
 "La reología estudia la deformación y el flujo de la materia. Importa para que un jarabe se pueda verter, una suspensión se resuspenda y no sedimente rápido, una pomada se extienda y salga del pomo, y para controlar procesos como mezclado, bombeo y llenado.",
 "En un fluido newtoniano la viscosidad es constante: el esfuerzo de corte es proporcional a la velocidad de corte (agua, jarabe simple, aceites, glicerina). Su reograma es una recta que pasa por el origen.",
 "Los fluidos no newtonianos cambian de viscosidad con el corte. Plásticos (Bingham): no fluyen hasta superar un valor de cedencia, luego fluyen (pomadas, pastas, suspensiones floculadas concentradas). Pseudoplásticos: la viscosidad baja al aumentar el corte, sin valor de cedencia (soluciones de polímeros como metilcelulosa, goma tragacanto, CMC). Dilatantes: la viscosidad sube al aumentar el corte (suspensiones defloculadas muy concentradas, > 50 % de sólidos).",
 "La tixotropía es la disminución de viscosidad con el tiempo de agitación y su recuperación lenta en reposo; da un ciclo de histéresis en el reograma. Es ideal para suspensiones: en reposo son espesas y no sedimentan, al agitarlas fluyen para dosificarlas.",
 "La viscosidad se mide con viscosímetros capilares (Ostwald, para newtonianos), de caída de bola (Höppler) y rotacionales (Brookfield, cono-placa), que son los únicos útiles para no newtonianos porque permiten variar la velocidad de corte. La viscosidad suele bajar con la temperatura."
], [
 {"t": "Tipos de flujo", "h": ["Tipo", "Comportamiento", "Ejemplo"], "rows": [
  ["Newtoniano", "Viscosidad constante", "Agua, jarabe, glicerina"], ["Plástico", "Valor de cedencia y luego flujo", "Pomadas, pastas"],
  ["Pseudoplástico", "Viscosidad baja al aumentar el corte", "Soluciones de polímeros"], ["Dilatante", "Viscosidad sube al aumentar el corte", "Suspensiones defloculadas concentradas"],
  ["Tixotrópico", "Baja con el tiempo de agitación, se recupera en reposo", "Suspensiones con bentonita o Veegum"]]}
])

add("Suspensiones", "Formulación y estabilidad física de las suspensiones", [
 "Una suspensión es una dispersión de partículas sólidas insolubles (típicamente 1-50 µm; en pociones-suspensión 10-50 µm) en un líquido. Se usan cuando el activo es insoluble, para enmascarar sabores, para mejorar la estabilidad química o para lograr acción prolongada (suspensiones inyectables).",
 "La velocidad de sedimentación sigue la ley de Stokes: v = 2r²(ρs − ρl)g / 9η. Se reduce achicando las partículas, acercando la densidad del vehículo a la del sólido (glicerina, sorbitol, propilenglicol) y aumentando la viscosidad del vehículo.",
 "Una buena suspensión sedimenta lentamente, se redispersa con agitación suave, se puede verter y dosificar con exactitud, y no forma un sedimento compacto (caking).",
 "Sistemas defloculados: partículas sueltas que sedimentan lento pero forman un sedimento compacto, difícil de redispersar (caking). Sistemas floculados: las partículas forman flóculos laxos que sedimentan rápido pero dejan un sedimento voluminoso que se redispersa fácilmente. La estrategia habitual es la floculación controlada (con electrolitos, tensioactivos o polímeros) combinada con un vehículo estructurado (viscosante) para frenar la sedimentación de los flóculos.",
 "Parámetros de control: volumen de sedimentación F = Vu/V0 (volumen del sedimento / volumen total; cuanto más cerca de 1, mejor) y grado de floculación β = F/F∞ (relación con el sistema defloculado).",
 "Componentes típicos: humectante (las partículas hidrófobas no se mojan; se usan tensioactivos, glicerina o alcohol), agentes floculantes o peptizantes, viscosantes (celulosas, gomas, Veegum, bentonita), modificadores de densidad, buffers, conservadores, antioxidantes, secuestrantes y correctivos. Se rotulan con «agítese antes de usar».",
 "Preparación: pulverizar el sólido, humectarlo formando una pasta con una pequeña porción de humectante o vehículo (levigado), incorporar de a poco el vehículo con los viscosantes y completar volumen."
], [
 {"t": "Floculada vs defloculada", "h": ["Propiedad", "Defloculada", "Floculada"], "rows": [
  ["Partículas", "Individuales", "Agregados laxos (flóculos)"], ["Velocidad de sedimentación", "Lenta", "Rápida"],
  ["Sobrenadante", "Turbio", "Claro"], ["Sedimento", "Compacto, forma caking", "Voluminoso, redispersable"], ["Redispersión", "Difícil", "Fácil"]]}
])

add("Emulsiones", "Tipos, emulgentes y estabilidad de las emulsiones", [
 "Una emulsión es una dispersión de un líquido en otro inmiscible, estabilizada por un emulgente. Puede ser aceite en agua (O/W: la fase externa es acuosa, se diluye con agua, conduce la electricidad y se colorea con colorantes hidrosolubles) o agua en aceite (W/O: fase externa oleosa, se diluye con aceite, no conduce y se tiñe con colorantes liposolubles como Sudán III). También existen múltiples (W/O/W, O/W/O) y microemulsiones (transparentes, termodinámicamente estables).",
 "Usos: administrar aceites por vía oral con mejor sabor (O/W), nutrición parenteral lipídica, vehículos tópicos (cremas O/W lavables y refrescantes; W/O emolientes y oclusivas).",
 "Los emulgentes pueden ser tensioactivos (aniónicos como jabones y laurilsulfato; catiónicos; no iónicos como Tween y Span), coloides hidrófilos naturales (goma arábiga, tragacanto, gelatina, metilcelulosa) que forman una película alrededor de la gota, o sólidos finamente divididos (bentonita, Veegum) que se ubican en la interfase.",
 "El sistema HLB (balance hidrófilo-lipófilo) ordena a los tensioactivos: valores bajos (3-6) favorecen W/O, valores altos (8-18) favorecen O/W. Cada aceite tiene un HLB requerido; mezclando un Span y un Tween se ajusta el HLB de la mezcla como promedio ponderado por la masa de cada uno.",
 "Regla de Bancroft: la fase en la que el emulgente es más soluble tiende a ser la fase externa.",
 "Inestabilidades: cremado (las gotas suben o bajan por diferencia de densidad, reversible con agitación), floculación (agregación de gotas, reversible), coalescencia (las gotas se fusionan, irreversible) y ruptura o separación de fases. También puede haber inversión de fase (O/W pasa a W/O) y deterioro químico o microbiano (necesitan conservador y antioxidante).",
 "Preparación clásica con goma arábiga: método continental o de goma seca (4 partes de aceite : 2 de agua : 1 de goma para el núcleo primario) y método inglés o de goma húmeda (la goma se disuelve primero en agua y luego se agrega el aceite). En las pociones-emulsión la fase acuosa externa suele ser 40-60 %."
], [
 {"t": "Diferenciar O/W y W/O", "h": ["Prueba", "O/W", "W/O"], "rows": [
  ["Dilución", "Se diluye con agua", "Se diluye con aceite"], ["Conductividad", "Conduce", "No conduce"],
  ["Colorante hidrosoluble (azul de metileno)", "Tiñe la fase externa", "Tiñe solo las gotas"], ["Colorante liposoluble (Sudán III)", "Tiñe solo las gotas", "Tiñe la fase externa"]]},
 {"t": "Escala HLB", "h": ["HLB", "Aplicación"], "rows": [
  ["1-3", "Antiespumantes"], ["3-6", "Emulgentes W/O"], ["7-9", "Humectantes"], ["8-18", "Emulgentes O/W"], ["13-15", "Detergentes"], ["15-18", "Solubilizantes"]]}
])

add("Formas farmacéuticas sólidas", "Polvos, mezclado, granulación, compresión y recubrimiento (material complementario del resumen de la carpeta)", [
 "Este tema sale del resumen de formas sólidas guardado en la carpeta de Farmacotecnia I; no tiene preguntas propias en el fichero, pero sirve de base.",
 "Los polvos se caracterizan por su tamaño y distribución de partícula (tamizado, microscopía, difracción láser), su densidad (aparente o a granel, por asentamiento y real), su fluidez (ángulo de reposo, índice de Carr e índice de Hausner) y su humedad. Las partículas chicas se disuelven más rápido pero fluyen peor y tienden a agregarse.",
 "La molienda reduce el tamaño de partícula por impacto, corte, compresión o fricción (molinos de martillos, de bolas, de cuchillas, micronizadores a chorro de aire). El tamizado clasifica las partículas por tamaño.",
 "El mezclado busca uniformidad de contenido; se dificulta cuando los componentes difieren en tamaño, densidad o forma porque se segregan. Se usan mezcladores de volteo (en V, bicónicos), de cintas o de alto cizallamiento; para activos en baja dosis se hacen diluciones geométricas.",
 "La granulación agranda las partículas para mejorar fluidez y compresibilidad, evitar segregación y reducir polvo. Por vía húmeda se agrega una solución aglutinante, se forma la masa, se tamiza, se seca y se calibra; por vía seca se compacta (doble compresión o rodillos) y se tritura, útil para activos sensibles a humedad o calor. La compresión directa evita la granulación cuando la mezcla fluye y se comprime bien.",
 "En la compresión el polvo o granulado llena la matriz, los punzones lo comprimen y se expulsa el comprimido. Controles: uniformidad de peso y de contenido, dureza, friabilidad, desintegración y disolución. Defectos típicos: decapado o laminación (aire atrapado, exceso de finos), pegado a punzones (humedad, falta de lubricante), variación de peso (mala fluidez).",
 "El recubrimiento puede ser con azúcar (grageado: varias etapas, aumenta mucho el peso), con película polimérica (film coating: delgada, rápida) o entérico (polímeros que resisten el pH gástrico y se disuelven en el intestino, para proteger el activo del ácido o el estómago del activo). Las cápsulas duras de gelatina se llenan con polvo o granulado; las blandas contienen líquidos o semisólidos."
], [
 {"t": "Excipientes de comprimidos", "h": ["Función", "Ejemplos"], "rows": [
  ["Diluyente", "Lactosa, celulosa microcristalina, almidón, fosfato dicálcico, manitol"],
  ["Aglutinante", "PVP, almidón en engrudo, HPMC, gelatina"],
  ["Disgregante", "Almidón, croscarmelosa, crospovidona, almidón glicolato sódico"],
  ["Lubricante", "Estearato de magnesio, ácido esteárico, talco"],
  ["Deslizante", "Dióxido de silicio coloidal, talco"]]},
 {"t": "Fluidez del polvo", "h": ["Índice de Carr (%)", "Hausner", "Fluidez"], "rows": [
  ["≤ 10", "1,00-1,11", "Excelente"], ["11-15", "1,12-1,18", "Buena"], ["16-20", "1,19-1,25", "Aceptable"],
  ["21-25", "1,26-1,34", "Pasable"], ["> 25", "> 1,35", "Pobre"]]}
])
