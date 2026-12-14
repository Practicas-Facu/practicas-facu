T = []
def add(t, tit, p, tb=None):
    d = {"t": t, "tit": tit, "p": p}
    if tb: d["tb"] = tb
    T.append(d)

add("Drogas vegetales", "Farmacognosia: drogas vegetales y principios activos", [
 "La farmacognosia estudia las materias primas de origen natural (sobre todo vegetal) usadas en farmacia: su origen, composición, identificación, control de calidad y obtención de principios activos.",
 "Droga vegetal es la planta o parte de ella (hoja, raíz, corteza, flor, semilla, fruto, resina) que se usa por su actividad, generalmente desecada. El principio activo es el compuesto responsable de la acción. Un fitoterápico es el medicamento elaborado con drogas vegetales o sus preparados (extractos, tinturas).",
 "Recolección, desecación (a temperatura moderada para frenar enzimas y evitar hongos), estabilización y conservación determinan la calidad. Controles: identidad (caracteres macro y microscópicos, reacciones y cromatografía), pureza (materias extrañas, cenizas totales e insolubles en ácido, humedad o pérdida por secado, contaminación microbiana, metales, pesticidas) y valoración del contenido de principio activo.",
 "Grandes grupos de metabolitos secundarios: alcaloides (nitrogenados básicos: morfina, atropina, cafeína, quinina), glicósidos (cardiotónicos como digoxina, antraquinónicos laxantes como los de sen y cáscara sagrada, flavonoides, saponinas, cianogénicos), terpenos y aceites esenciales (mentol, timol, eucaliptol), taninos, cumarinas, lignanos y resinas."
])

add("Extracción y caracterización", "Extracción, fraccionamiento y reacciones de caracterización", [
 "La extracción separa los principios activos de la droga con un solvente (menstruo) elegido por su polaridad: solventes no polares (hexano, éter de petróleo) extraen lípidos, ceras y aceites esenciales; los de polaridad media (cloroformo, diclorometano, acetato de etilo) agliconas y alcaloides base; los polares (metanol, etanol, agua) glicósidos, taninos y sales. Es habitual hacer extracciones sucesivas de menor a mayor polaridad.",
 "Métodos: maceración, digestión, infusión, decocción, percolación (agotamiento de la droga en columna), Soxhlet (extracción continua en caliente con reciclado del solvente), destilación por arrastre con vapor (aceites esenciales; equipo de Clevenger), expresión, extracción con fluidos supercríticos (CO₂) y asistida por ultrasonido o microondas.",
 "Extracción de alcaloides: se alcaliniza la droga (amoníaco) para liberar las bases y se extraen con un solvente orgánico; luego se pasan a fase acuosa ácida como sales, se lavan impurezas, se vuelve a alcalinizar y se reextraen (purificación por partición ácido-base).",
 "Factores: tamaño de partícula, relación droga-solvente, temperatura, tiempo, agitación y pH. Los extractos pueden ser fluidos, blandos o secos según su concentración.",
 "Caracterización química: alcaloides con reactivos de Dragendorff, Mayer, Wagner (precipitados) ; flavonoides con Shinoda (Mg/HCl, coloración roja) ; taninos con cloruro férrico (azul o verde) y gelatina-sal; saponinas por la espuma persistente y hemólisis; antraquinonas por Borntraeger (rojo en medio alcalino); glicósidos cardiotónicos por Kedde y Keller-Kiliani; esteroides y triterpenos por Liebermann-Burchard; cumarinas por fluorescencia en UV en medio alcalino."
], [{"t": "Reacciones de identificación", "h": ["Grupo", "Reactivo", "Resultado positivo"], "rows": [
 ["Alcaloides", "Dragendorff / Mayer / Wagner", "Precipitado naranja / blanco / pardo"], ["Flavonoides", "Shinoda (Mg + HCl)", "Coloración roja-anaranjada"],
 ["Taninos", "FeCl₃; gelatina", "Azul-negro o verde; precipitado"], ["Saponinas", "Agitación; sangre", "Espuma persistente; hemólisis"],
 ["Antraquinonas", "Borntraeger (álcali)", "Rojo"], ["Glicósidos cardiotónicos", "Kedde; Keller-Kiliani", "Violeta; anillo marrón-azul"],
 ["Esteroides / triterpenos", "Liebermann-Burchard", "Verde-azul / rojo-violeta"]]}])

add("Cromatografía", "Cromatografía aplicada a productos naturales", [
 "La cromatografía separa los componentes de una mezcla por su distinta distribución entre una fase estacionaria y una fase móvil. Mecanismos: adsorción, partición, intercambio iónico y exclusión por tamaño.",
 "Cromatografía en capa delgada (CCD): fase estacionaria de sílica gel (polar) sobre placa; la muestra se siembra, se desarrolla en cuba saturada con la fase móvil y se revela (luz UV 254/365 nm o reactivos como Dragendorff, vainillina-sulfúrico, NP/PEG para flavonoides). El factor de retención Rf = distancia recorrida por la sustancia / distancia recorrida por el frente del solvente (entre 0 y 1). En fase normal, los compuestos más polares quedan más retenidos (Rf menor); aumentar la polaridad de la fase móvil aumenta el Rf.",
 "Se identifica comparando Rf y color con un patrón corrido en la misma placa. La CCD preparativa y la cromatografía en columna (sílica, alúmina, Sephadex) permiten aislar compuestos; la elución se hace con fases móviles de polaridad creciente y se siguen las fracciones por CCD.",
 "HPLC: columna con partículas pequeñas a alta presión; en fase reversa (C18, no polar, con fase móvil acuosa-orgánica) los compuestos más polares eluyen primero. Se usa para la huella digital (fingerprint) y valoración de marcadores en extractos. La cromatografía gaseosa (con detector FID o masas) se usa para compuestos volátiles como los aceites esenciales.",
 "Parámetros: tiempo de retención, factor de capacidad, selectividad, resolución (separación entre picos) y número de platos teóricos (eficiencia)."
], [{"t": "Polaridad y Rf en CCD de fase normal", "h": ["Si...", "Efecto"], "rows": [
 ["El compuesto es más polar", "Más retenido, Rf menor"], ["La fase móvil es más polar", "Todos suben más, Rf mayor"], ["Se usa fase reversa (C18)", "Se invierte: los polares migran más"]]}])
