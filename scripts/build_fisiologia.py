"""Fisiología: banco a partir de «REJUNTE CHOICE 2DO PARCIAL FISIO» (renal, digestivo, medio interno; 2021).
El rejunte marca pocas respuestas y algunas mal: las que no estaban marcadas las resolvió Claude (se indica en «Ojo»)."""
import json
SRC = "Rejunte choice 2.º parcial Fisiología 2021 (renal, digestivo, medio interno)"
CL = "El rejunte no marcaba la respuesta; la resolvió Claude."
I = []
def mc(t, q, o, c, w, ojo=CL):
    I.append(dict(k="mc", t=t, q=q, o=o, c=c, a=o[c], w=w, ojo=ojo))
def ms(t, q, o, c, w, ojo=CL):
    I.append(dict(k="ms", t=t, q=q, o=o, c=c, a="; ".join(o[i] for i in c), w=w, ojo=ojo))
def vf(t, q, c, w, ojo=None):
    I.append(dict(k="vf", t=t, q=q, c=c, a="Verdadero" if c else "Falso", w=w, ojo=ojo))
R, D, AB = "Fisiología renal", "Fisiología digestiva y metabolismo", "Equilibrio ácido-base"

# --- Renal
mc(R, "La inulina presenta la siguiente característica:", ["Filtra y se reabsorbe", "Filtra libremente y no se reabsorbe ni se secreta", "Filtra y se secreta", "Todas son correctas", "Ninguna es correcta"], 1, "Por eso su clearance mide la tasa de filtrado glomerular.")
mc(R, "El filtrado glomerular permite filtrar todos los elementos plasmáticos menos:", ["NaCl", "Glucosa", "HCO₃⁻", "Proteínas", "Todas son correctas"], 3, "La barrera glomerular retiene proteínas por tamaño y carga negativa.")
mc(R, "A nivel del túbulo contorneado distal y colector se secreta:", ["Renina", "K⁺", "HCO₃⁻", "NaCl", "No se secreta nada"], 1, "Las células principales secretan K⁺ (bajo aldosterona) y las intercaladas, H⁺.")
mc(R, "La renina se secreta a nivel renal ante:", ["Hemorragia", "Descenso del volumen plasmático", "Descenso de la presión arterial", "Ninguna es correcta", "Todas son correctas"], 4, "Las tres disminuyen la perfusión de la arteriola aferente y activan el aparato yuxtaglomerular.")
mc(R, "El fluido tubular que llega al túbulo distal luego de pasar por la rama ascendente del asa de Henle es:", ["Hipoosmótico respecto del plasma", "Hiperosmótico respecto del plasma", "Igual al del túbulo proximal", "Isotónico respecto del plasma", "b y c son correctas"], 0,
   "La rama ascendente gruesa reabsorbe NaCl pero es impermeable al agua (segmento diluyente): llega con ~100 mOsm/L.",
   ojo="En otra versión del rejunte aparece como verdadero que llega «isotónico»; es un error: llega hipoosmótico.")
mc(R, "Ante un aumento de la osmolaridad del plasma se secreta:", ["Renina", "Aldosterona", "Angiotensina II", "HAD (hormona antidiurética)", "Factor natriurético"], 3, "Los osmorreceptores hipotalámicos estimulan la liberación de HAD.")
mc(R, "La tasa de filtrado glomerular se puede medir con una sustancia que:", ["Se filtra libremente y se reabsorbe", "Se filtra por el glomérulo y no se reabsorbe ni se secreta", "Se filtra y se secreta por los túbulos", "Solo se secreta por los túbulos", "Ninguna es correcta"], 1, "Por ejemplo inulina o, en la clínica, creatinina.")
ms(R, "Con respecto a la aldosterona (más de una correcta):", ["Actúa sobre el túbulo proximal", "Actúa sobre el túbulo distal y colector", "Aumenta la reabsorción de Na⁺", "Aumenta la reabsorción de K⁺", "Aumenta la secreción de K⁺", "Aumenta la secreción de Na⁺"], [1, 2, 4], "Actúa en las células principales: más canales ENaC y más Na⁺/K⁺-ATPasa.")
mc(R, "Si la glucemia de un individuo es de 350 mg/dL:", ["Habrá glucosuria por disminución del Tm", "La glucosa filtrada se reabsorbe completamente", "Habrá glucosuria por exceder el Tm", "La glucosa se secreta por los túbulos", "Ninguna es correcta"], 2, "El umbral renal de glucosa es ~180-200 mg/dL: por encima se satura el transporte máximo.")
mc(R, "Si la glucemia de un individuo es de 90 mg/dL:", ["La glucosa no podrá filtrarse", "La glucosa filtrada se reabsorbe completamente", "Habrá glucosuria por exceder el Tm", "La glucosa se secreta por los túbulos", "Ninguna es correcta"], 1, "Está por debajo del umbral: el túbulo proximal la reabsorbe toda.", ojo=None)
mc(R, "El flujo plasmático renal se mide con el clearance de:", ["Urea", "Inulina", "Ácido para-aminohipúrico (PAH)", "Creatinina"], 2, "El PAH se filtra y se secreta casi por completo en un solo pasaje.", ojo=None)
mc(R, "Si conocemos la concentración urinaria de una sustancia X y el flujo urinario, ¿qué falta para calcular su clearance?", ["La cantidad de orina del día", "La cantidad de sangre depurada", "El flujo plasmático renal", "La concentración plasmática de X", "c y d son correctas"], 3, "Clearance = (U × V) / P.")
ms(R, "La constricción de la arteriola aferente provoca (más de una correcta):", ["Aumento de la TFG", "Disminución del flujo plasmático renal", "Ninguna modificación", "Aumento del flujo plasmático renal", "Disminución de la TFG"], [1, 4], "Baja el flujo que entra al glomérulo y la presión hidrostática capilar.")
mc(R, "El agua se reabsorbe:", ["En el túbulo proximal solo en presencia de HAD", "En el túbulo colector en presencia de HAD", "En la rama ascendente de Henle en ausencia de HAD", "En el distal en ausencia de HAD", "En el colector en ausencia de HAD"], 1, "La HAD inserta acuaporinas 2 en el colector. En el proximal el agua se reabsorbe siempre (sin HAD).")
mc(R, "El volumen de filtrado glomerular AUMENTA cuando:", ["Aumenta la presión oncótica del capilar", "Disminuye la presión sistémica", "Disminuye la presión hidrostática del capilar glomerular", "Aumenta la presión hidrostática de la cápsula de Bowman", "Aumenta la presión hidrostática del capilar glomerular"], 4, "Es la fuerza que favorece la filtración; las otras se oponen o la reducen.")
ms(R, "El riñón secreta (más de una correcta):", ["Renina", "Aldosterona", "HAD", "Eritropoyetina"], [0, 3], "La aldosterona la secreta la corteza suprarrenal y la HAD la neurohipófisis.")
mc(R, "Los solutos responsables del gradiente osmótico medular para la reabsorción de agua son:", ["Na⁺, K⁺, Mg²⁺", "Na⁺, Ca²⁺, Mg²⁺", "K⁺, Cl⁻, Mg²⁺", "Na⁺, Cl⁻ y urea", "Na⁺, Cl⁻ y bicarbonato"], 3, "El NaCl de la rama ascendente y la urea del colector medular hacen el intersticio hiperosmolar.")
mc(R, "En el segmento ascendente grueso del asa de Henle, el Na⁺ se reabsorbe por:", ["Difusión simple", "Contratransporte Na⁺/H⁺", "Cotransporte Na⁺/K⁺/2Cl⁻", "Cotransporte Na⁺/Cl⁻", "Ninguna es correcta"], 2, "Es el blanco de la furosemida; ese segmento es impermeable al agua.")
mc(R, "La HAD:", ["Aumenta la permeabilidad al agua de la rama ascendente de Henle", "Se secreta ante una elevación de la osmolaridad efectiva del plasma", "Se secreta ante una disminución de la osmolaridad plasmática", "Aumenta la permeabilidad al agua del túbulo colector", "b y d son correctas", "a y c son correctas"], 4, "La sintetizan neuronas de los núcleos supraóptico y paraventricular y se libera en la neurohipófisis.")
mc(R, "Respecto del sistema multiplicador de contracorriente:", ["Los vasos rectos mantienen un intersticio hiposmolar", "Las nefronas de asa larga no participan", "La osmolaridad del intersticio aumenta de 300 a 1200 mOsm/L hacia la papila", "Ocurre principalmente en el túbulo proximal", "a y b son correctas"], 2, "Los vasos rectos (intercambio) mantienen el gradiente; las nefronas yuxtamedulares de asa larga son las que lo generan.", ojo=None)
mc(R, "En el capilar glomerular:", ["La filtración ocurre solo en el extremo eferente", "La presión hidrostática es constante a lo largo del capilar", "La filtración es constante a lo largo de todo el capilar", "La presión coloidosmótica es mayor en el extremo eferente", "Todas son correctas"], 3, "Al filtrarse agua, las proteínas quedan más concentradas hacia el extremo eferente.", ojo=None)
mc(R, "Para un individuo con dieta mixta, el volumen normal de orina por día es:", ["1500-2000 mL", "200-500 mL", "500-1000 mL", "3000-3500 mL", "Ninguna es correcta"], 0, "Menos de 400-500 mL/día es oliguria.", ojo=None)
mc(R, "Un aumento de la presión hidrostática del capilar sanguíneo:", ["Favorece el edema", "Produce más pasaje de agua hacia los capilares", "Produce salida de agua hacia el intersticio", "Aumenta la osmolaridad plasmática", "b y d son correctas", "a y c son correctas"], 5, "Es una fuerza de Starling que empuja líquido fuera del capilar.")
vf(R, "La urea se reabsorbe en el túbulo colector medular en presencia de HAD y se secreta hacia el asa de Henle (segmento delgado).", True, "Es el reciclado de urea que contribuye al intersticio hiperosmolar.")
vf(R, "Los aminoácidos se reabsorben en el túbulo distal por cotransporte Na⁺/soluto.", False, "Se reabsorben en el túbulo proximal.")
vf(R, "La angiotensina II contrae la arteriola aferente y así aumenta el filtrado glomerular.", False, "Contrae preferentemente la eferente, lo que tiende a mantener la TFG; en ningún caso es la aferente la que la aumenta.")
vf(R, "En el túbulo proximal el Na⁺ se reabsorbe en un 100 %.", False, "Se reabsorbe ~65-70 % del Na⁺ filtrado.")
vf(R, "El clearance de PAH se usa para evaluar el flujo plasmático renal.", True, "El de creatinina o inulina estima la TFG.")
vf(R, "La densidad de la orina varía normalmente entre 1000 y 1005.", False, "Varía aproximadamente entre 1010 y 1030.")
vf(R, "En el túbulo contorneado distal la glucosa se reabsorbe por cotransporte con Na⁺.", False, "Se reabsorbe en el túbulo proximal (SGLT2 y SGLT1).")
vf(R, "El valor normal de la tasa de filtrado glomerular es de 660 mL/min.", False, "Es ~125 mL/min (180 L/día); 660 mL/min es el flujo plasmático renal.")
vf(R, "La mayor parte del Na⁺ filtrado se reabsorbe en la rama descendente de Henle.", False, "La mayor parte se reabsorbe en el túbulo proximal; la rama descendente reabsorbe agua.")

# --- Ácido-base
mc(AB, "En la acidosis respiratoria la alteración primaria es:", ["Aumento del HCO₃⁻", "Disminución del HCO₃⁻", "Aumento de la pCO₂", "Disminución de la pCO₂", "Disminución de la pO₂"], 2, "La hipoventilación retiene CO₂.", ojo=None)
ms(AB, "En la acidosis respiratoria la compensación renal consiste en (más de una correcta):", ["Aumento de la excreción de H⁺ como acidez titulable", "Aumento de la excreción de H⁺ como NH₄⁺", "Disminución de la síntesis y reabsorción de HCO₃⁻", "Aumento de la síntesis y reabsorción de HCO₃⁻", "Aumento de la excreción de HCO₃⁻"], [0, 1, 3],
   "El riñón elimina más H⁺ (acidez titulable y amonio) y genera y recupera bicarbonato.", ojo="El rejunte marcaba también «aumento de la excreción de HCO₃⁻», que es incorrecto.")
mc(AB, "En la alcalosis respiratoria la compensación renal consiste en:", ["Aumento de la excreción de H⁺ como acidez titulable", "Aumento de la excreción de H⁺ como NH₄⁺", "Disminución de la síntesis y reabsorción de HCO₃⁻", "Aumento de la síntesis y reabsorción de HCO₃⁻", "Disminución de la excreción de HCO₃⁻"], 2, "Se pierde bicarbonato por orina para bajar el pH.", ojo=None)
mc(AB, "Ante una acidosis metabólica se encuentra:", ["↑ pH, ↑ HCO₃⁻", "↓ pH, ↑ HCO₃⁻", "↓ pH, ↑ pCO₂", "↓ pH, ↓ HCO₃⁻"], 3, "La alteración primaria es la caída del bicarbonato; se compensa con hiperventilación (baja la pCO₂).")
mc(AB, "Ante una alcalosis respiratoria se encuentra:", ["↓ pH, ↓ pCO₂", "↑ pH, ↑ HCO₃⁻", "↓ H⁺, ↑ HCO₃⁻", "↑ pH, ↓ pCO₂"], 3, "La hiperventilación baja la pCO₂ y sube el pH.")
mc(AB, "Un joven con pulmones normales toma una sobredosis de barbitúricos (depresores del centro respiratorio). ¿Qué alteración ácido-base se produce?", ["Alcalosis respiratoria", "Alcalosis metabólica", "Acidosis respiratoria", "Acidosis metabólica"], 2,
   "Hipoventila, retiene CO₂ y cae el pH. La compensación es renal y lenta: más reabsorción y síntesis de HCO₃⁻.", ojo="El enunciado original dice «llega a la hiperventilación», pero un depresor respiratorio produce hipoventilación.")

# --- Digestivo
ms(D, "La bomba de protones del estómago (más de una correcta):", ["Cotransporta H⁺ y Cl⁻", "Está en la membrana apical de las células parietales", "Está en la membrana apical de las células principales", "Intercambia H⁺ por K⁺", "Intercambia H⁺ por Na⁺"], [1, 3], "Es la H⁺/K⁺-ATPasa de la célula parietal, blanco del omeprazol.")
ms(D, "¿Qué factores aumentan la secreción de gastrina? (más de una correcta)", ["Aminoácidos", "Péptidos", "Aumento de la descarga vagal (GRP)", "Ácido", "Distensión del antro gástrico"], [0, 1, 2, 4], "El ácido en el antro inhibe la gastrina (vía somatostatina).")
mc(D, "La digestión de proteínas en el intestino delgado depende de:", ["La secreción de ácidos biliares", "La secreción de nucleasas intestinales", "La activación del tripsinógeno en tripsina por la enteroquinasa intestinal", "La secreción de pepsinógeno"], 2, "La tripsina activa luego al resto de las proteasas pancreáticas.")
mc(D, "Para la conversión de pepsinógeno en pepsina se precisa:", ["Ácido clorhídrico", "Mucus", "Bilis", "Jugo pancreático", "Agua"], 0, "El pH ácido activa al pepsinógeno (y la pepsina se autoactiva).", ojo="El rejunte marcaba también «agua»; la única correcta es el HCl.")
ms(D, "Marque las opciones correctas sobre la secreción ácida (más de una):", ["La histamina estimula la secreción de HCl", "La gastrina no afecta la secreción de HCl", "La estimulación vagal aumenta la secreción de HCl", "Una bomba de protones dependiente de ATP transporta H⁺ hacia la luz", "La bomba de protones es bloqueada por omeprazol"], [0, 2, 3, 4], "Histamina (H2), gastrina y acetilcolina estimulan la célula parietal.")
mc(D, "La atropina a nivel del tubo digestivo:", ["Favorece el pasaje del quimo", "Relaja los esfínteres", "Disminuye el pasaje del quimo", "Aumenta el tono y la motilidad", "Relaja todos los tipos musculares"], 2, "Bloquea receptores muscarínicos: baja la motilidad y la secreción.")
mc(D, "Las enzimas que intervienen en la digestión de proteínas son:", ["Pepsina y amilasa", "Pepsina y dextrinasa", "Tripsina y fosfolipasa A2", "Tripsina y pepsina", "Tripsina y disacaridasa"], 3, "Pepsina (estómago) y tripsina (páncreas).", ojo=None)
mc(D, "Los triglicéridos de origen exógeno (dieta) son transportados por:", ["HDL", "VLDL", "Quilomicrones", "LDL", "IDL"], 2, "Los endógenos (del hígado) viajan en VLDL.")
mc(D, "La digestión de hidratos de carbono hasta monosacáridos se completa por:", ["Amilasa pancreática", "Amilasa salival", "Amilasa intestinal", "Bacterias colónicas", "Enzimas de membrana yeyuno-ileales"], 4, "Las disacaridasas del ribete en cepillo (lactasa, maltasa, sacarasa).", ojo=None)
mc(D, "La gastrina:", ["Estimula la secreción de pepsinógeno", "Estimula la secreción de HCl", "Disminuye la secreción de HCl", "Disminuye la secreción de enzimas pancreáticas"], 1, "La liberan las células G del antro y el duodeno.")
mc(D, "Marque la INCORRECTA:", ["Las células parietales secretan HCl", "La estimulación vagal estimula la secreción de HCl", "La histamina estimula la secreción de HCl", "La bomba Na⁺/K⁺-ATPasa transporta H⁺ hacia la luz", "La bomba de protones es bloqueada por omeprazol"], 3, "Lo hace la H⁺/K⁺-ATPasa, no la Na⁺/K⁺-ATPasa.", ojo=None)
mc(D, "La secreción enzimática del páncreas es estimulada por:", ["Gastrina, acetilcolina y secretina", "CCK, acetilcolina y secretina", "Polipéptido pancreático, CCK y gastrina", "CCK, gastrina y secretina", "VIP, CCK y acetilcolina"], 1, "CCK y acetilcolina estimulan las enzimas; la secretina potencia y estimula el bicarbonato.")
mc(D, "Las fibras parasimpáticas que llegan al tubo digestivo:", ["Favorecen el pasaje del quimo", "Relajan los esfínteres", "Disminuyen el pasaje del quimo", "Aumentan el tono de los esfínteres", "a y b son correctas", "c y d son correctas"], 4, "El parasimpático promueve motilidad y secreción.", ojo=None)
ms(D, "La CCK produce (más de una correcta):", ["Aumento de la secreción enzimática del páncreas", "Contracción de la vesícula biliar", "Relajación del esfínter de Oddi", "Inhibición de la secreción enzimática del páncreas", "Relajación de la vesícula biliar"], [0, 1, 2], "La secretan las células I del duodeno y yeyuno ante grasas y proteínas.")
mc(D, "La función de la lipasa pancreática es:", ["Formar micelas", "Degradar ésteres de colesterol", "Degradar fosfolípidos", "Degradar triglicéridos", "Ninguna es correcta"], 3, "Los hidroliza a monoglicéridos y ácidos grasos libres.", ojo=None)
mc(D, "Los quilomicrones:", ["Se forman en el hígado", "Transportan lípidos de origen endógeno", "Se forman en el enterocito y pasan a la linfa", "Se forman en el páncreas"], 2, "Son ricos en triglicéridos de la dieta y llevan apo B-48.")
mc(D, "La secreción hidroelectrolítica (bicarbonato) del páncreas es estimulada fundamentalmente por:", ["Gastrina", "CCK", "Secretina", "Noradrenalina", "Ácidos biliares"], 2, "La secretina responde al ácido en el duodeno.", ojo=None)
mc(D, "En el hígado:", ["La glucosa se almacena como glucógeno", "Se sintetiza colesterol", "Se desaminan aminoácidos", "Se produce el ciclo de la urea", "Todas son correctas", "a y d son correctas"], 4, ojo=None, w="Todas son funciones hepáticas.")
mc(D, "¿Cuál de las siguientes enzimas es secretada por el páncreas?", ["Maltasa", "Tripsinógeno", "Pepsina", "α-dextrinasa", "Enteroquinasa"], 1, "Maltasa, α-dextrinasa y enteroquinasa son intestinales; la pepsina es gástrica.", ojo="El rejunte marcaba también «enteroquinasa», que es intestinal.")
ms(D, "Características de la secreción hidroelectrolítica del páncreas (más de una correcta):", ["Contiene gran cantidad de bicarbonato", "Contiene fundamentalmente disacaridasas", "Está regulada por la secretina", "Tiene gran cantidad de enzimas", "Aporta las sales biliares"], [0, 2], "La porción hidroelectrolítica (ductal) es rica en bicarbonato; las enzimas son la porción acinar.", ojo="El rejunte marcaba «gran cantidad de enzimas», que corresponde a la secreción acinar.")
vf(D, "La CCK aumenta la secreción enzimática del páncreas, relaja la vesícula y contrae el esfínter de Oddi.", False, "Contrae la vesícula y relaja el esfínter de Oddi.")
vf(D, "Las sales biliares digieren los lípidos al llegar al duodeno.", False, "No los digieren: los emulsionan y forman micelas para que actúe la lipasa.")
vf(D, "La gastrina es una enzima de las células G que inhibe la producción de HCl.", False, "Es una hormona que estimula la secreción de HCl.")
vf(D, "Los movimientos peristálticos son contracciones y relajaciones sucesivas de la musculatura circular.", True, "Contracción por detrás y relajación por delante del bolo.")
vf(D, "La espironolactona estimula la aldosterona para inhibir la secreción de K⁺.", False, "La espironolactona antagoniza el receptor de aldosterona; por eso ahorra K⁺.")

# --- Respiratorio (del final del rejunte)
vf("Fisiología respiratoria", "El O₂ de la sangre está en su mayor parte libre en el plasma y en menor proporción unido a la hemoglobina.", False, "~97-98 % va unido a la hemoglobina y solo ~2-3 % disuelto.")
vf("Fisiología respiratoria", "El surfactante mantiene alta la tensión superficial para que los alvéolos no colapsen.", False, "El surfactante disminuye la tensión superficial.")
vf("Fisiología respiratoria", "El espacio muerto fisiológico normal es de 500 mL.", False, "Es la suma del anatómico (~150 mL) y el alveolar (casi 0 en sanos): ~150 mL.")

out = []
for n, x in enumerate(I, 1):
    d = {"id": f"fisio1-{n:03d}", "m": "fisiologia", "src": SRC}
    d.update({k: v for k, v in x.items() if v is not None})
    out.append(d)
json.dump({"key": "fisiologia", "items": out, "teoria": [], "exams": [], "lessons": {}}, open("/home/claude/build/site/data/fisiologia.json", "w"), ensure_ascii=False, separators=(",", ":"))
print(len(out), {k: sum(1 for q in out if q["k"] == k) for k in ("mc", "ms", "vf")})
