T = []
def add(t, tit, p, tb=None):
    d = {"t": t, "tit": tit, "p": p}
    if tb: d["tb"] = tb
    T.append(d)

add("Generalidades y normativa", "Calidad, BPF y sistema de gestión de la calidad", [
 "Calidad de un medicamento es su aptitud para el uso previsto: identidad, potencia, pureza, seguridad y eficacia, constantes lote a lote. La calidad se construye durante todo el proceso, no se agrega al final con el control.",
 "Aseguramiento de la calidad (QA) es el conjunto de actividades planificadas que dan confianza de que el producto cumple; incluye las Buenas Prácticas de Fabricación (BPF/GMP) y el control de calidad (QC), que muestrea y analiza materias primas, intermedios y producto terminado. La gestión de riesgos (ICH Q9) y el sistema de calidad farmacéutico (ICH Q10) completan el esquema.",
 "En la Argentina la autoridad es la ANMAT (INAME); sus disposiciones de BPF están armonizadas con la guía PIC/S (la Argentina es miembro de PIC/S). Las Farmacopeas (Argentina, USP, Ph. Eur.) fijan especificaciones y métodos oficiales.",
 "Pilares de las BPF: personal calificado y capacitado, instalaciones y equipos adecuados, calificados y mantenidos, documentación (especificaciones, procedimientos operativos estándar, registros de lote, «lo que no está escrito no existe»), control de cambios, desvíos y CAPA (acciones correctivas y preventivas), autoinspecciones, auditorías a proveedores, validación de procesos, limpieza y sistemas computarizados, y liberación de lotes por el director técnico o persona calificada.",
 "Buenas prácticas de documentación (ALCOA+): los datos deben ser atribuibles, legibles, contemporáneos, originales y exactos, además de completos, consistentes, duraderos y disponibles (integridad de datos)."
])

add("Muestreo y materias primas", "Muestreo y control de materias primas", [
 "Toda materia prima ingresa en cuarentena, se identifica, se muestrea según un plan y se libera o rechaza según el análisis contra su especificación (monografía de farmacopea o especificación interna). Se controla también el certificado de análisis del proveedor, que debe estar calificado.",
 "El muestreo debe ser representativo. Para materias primas se usa a menudo la regla √n + 1 (se muestrean √n + 1 envases de n recibidos); planes estadísticos por atributos (ISO 2859 / MIL-STD-105) definen tamaño de muestra y número de aceptación según el nivel de calidad aceptable (AQL).",
 "Se muestrea en área con aire controlado, con utensilios limpios, evitando contaminación cruzada; se rotulan los envases muestreados y se guardan muestras de retención (contramuestras).",
 "Ensayos típicos: identificación (IR, HPLC, reacciones), valoración, sustancias relacionadas, pérdida por secado o agua (Karl Fischer), cenizas sulfatadas, metales pesados o impurezas elementales, solventes residuales, límites microbianos y propiedades físicas (tamaño de partícula, polimorfismo)."
])

add("Estándares y reactivos", "Sustancias de referencia, reactivos y soluciones", [
 "Los estándares primarios son sustancias de referencia oficiales (de farmacopea: USP, Ph. Eur., FA/INAME) o de pureza establecida sin comparación con otra referencia. Los secundarios (de trabajo) se calibran contra un primario y se usan en la rutina para ahorrar los primarios.",
 "Cada estándar debe tener certificado, fecha de vencimiento o reanálisis, condiciones de almacenamiento y registro de uso. Se secan o corrigen por agua y pureza según su certificado.",
 "Los reactivos se rotulan con fecha de apertura y de preparación, concentración, responsable y vencimiento. Las soluciones volumétricas se valoran (factor) contra un patrón primario (por ejemplo, NaOH contra biftalato de potasio, HCl contra carbonato de sodio o trometamol) y se revaloran periódicamente."
])

add("Validación de métodos analíticos", "Validación de métodos analíticos (ICH Q2)", [
 "Validar es demostrar con evidencia documentada que un método es apto para su propósito. Los métodos farmacopeicos no se revalidan completos pero se verifican en el laboratorio; las transferencias entre laboratorios también se documentan.",
 "Parámetros: especificidad o selectividad (mide el analito en presencia de impurezas, degradados y excipientes; se prueba con placebo y degradación forzada), linealidad (respuesta proporcional a la concentración; coeficiente de correlación y residuos), rango, exactitud (recuperación de cantidades conocidas, por ejemplo 98-102 %), precisión (repetibilidad, precisión intermedia con otro día, analista o equipo, y reproducibilidad entre laboratorios; expresada como desvío estándar relativo), límite de detección y de cuantificación (impurezas) y robustez (pequeños cambios deliberados de pH, temperatura, flujo, columna).",
 "Antes de cada corrida se verifica la aptitud del sistema (system suitability): resolución, factor de cola, número de platos, repetibilidad de inyecciones del estándar.",
 "Según el tipo de método se eligen los parámetros: una identificación requiere solo especificidad; una valoración, especificidad, linealidad, rango, exactitud y precisión; un ensayo cuantitativo de impurezas, además el límite de cuantificación."
], [{"t": "Qué validar según el método", "h": ["Parámetro", "Identificación", "Impurezas (cuantitativo)", "Impurezas (límite)", "Valoración"], "rows": [
 ["Especificidad", "Sí", "Sí", "Sí", "Sí"], ["Linealidad y rango", "No", "Sí", "No", "Sí"], ["Exactitud", "No", "Sí", "No", "Sí"],
 ["Precisión", "No", "Sí", "No", "Sí"], ["Límite de detección", "No", "No (puede)", "Sí", "No"], ["Límite de cuantificación", "No", "Sí", "No", "No"]]}])

add("Estudios de estabilidad", "Estudios de estabilidad (ICH Q1)", [
 "Los estudios de estabilidad establecen el período de vida útil y las condiciones de almacenamiento, evaluando cómo varían la calidad física, química, microbiológica y funcional con el tiempo bajo temperatura, humedad y luz.",
 "Tipos: acelerados (40 °C ± 2 / 75 % HR ± 5 durante 6 meses), intermedios (30 °C / 65 % HR) y a largo plazo o naturales (según zona climática: zona II 25 °C / 60 % HR; zonas III y IVa 30 °C / 35-65 % HR; IVb 30 °C / 75 % HR). La Argentina se considera zona II. Se analizan en tiempos establecidos (0, 3, 6, 9, 12, 18, 24, 36 meses).",
 "Estudios de estrés o degradación forzada (ácido, álcali, oxidación, calor, luz) identifican vías de degradación y demuestran que el método es indicador de estabilidad. La fotoestabilidad se evalúa según ICH Q1B. Se estudian al menos tres lotes en el envase de comercialización.",
 "Estabilidad en uso: tras abrir o reconstituir (multidosis, polvos para suspensión). Cambio significativo en el acelerado: por ejemplo, pérdida de 5 % de la valoración o falla de especificación."
])

add("Material de empaque y envases", "Material de acondicionamiento", [
 "El envase primario está en contacto directo con el producto (frascos, blísteres, ampollas, tapones); el secundario lo contiene (estuche, prospecto); el terciario sirve para transporte. Debe proteger de la luz, humedad, oxígeno y contaminación, ser compatible (sin ceder ni adsorber componentes) y permitir el uso correcto.",
 "Materiales: vidrio (tipos I borosilicato, II sódico-cálcico tratado, III sódico-cálcico; ámbar para fotosensibles), plásticos (PEAD, PEBD, PP, PVC, PET), aluminio (blísteres de alu-alu, tubos), elastómeros (tapones). Se ensayan dimensiones, hermeticidad, permeabilidad al vapor de agua, resistencia hidrolítica del vidrio, ensayos de extraíbles y lixiviables.",
 "El material impreso (rótulos, estuches, prospectos) es crítico: se controla texto, código, lote y vencimiento contra el original aprobado, se concilia la cantidad usada y sobrante para evitar mezclas."
])

add("Controles de producto terminado", "Controles en proceso y de producto terminado", [
 "Controles en proceso: peso, dureza, friabilidad y espesor de comprimidos, humedad del granulado, volumen de llenado, pH, hermeticidad, ausencia de partículas en inyectables.",
 "Producto terminado: aspecto, identificación, valoración (habitualmente 90-110 % de lo declarado), uniformidad de unidades de dosificación (uniformidad de contenido o variación de peso), disolución (Q a un tiempo dado), desintegración, impurezas y productos de degradación, agua, límites microbianos o esterilidad y endotoxinas en estériles, y ensayos específicos de la forma (pH, viscosidad, tamaño de gota, volumen extraíble).",
 "La liberación del lote requiere el análisis conforme y la revisión del registro de lote completo (batch record) por el director técnico. Se guardan muestras de retención hasta al menos un año después del vencimiento.",
 "Un resultado fuera de especificación (OOS) se investiga en fases: primero en el laboratorio (error analítico) y, si no hay causa asignable, en producción; no se repite el análisis hasta obtener un resultado favorable (testing into compliance)."
])

add("Técnicas instrumentales", "Técnicas instrumentales en el control de calidad", [
 "Espectrofotometría UV-visible (valoración y disolución por ley de Beer), infrarrojo (identificación por huella digital, comparando con estándar), HPLC (valoración, impurezas, la técnica central del laboratorio de control), cromatografía gaseosa (solventes residuales), titulaciones potenciométricas, Karl Fischer (agua), absorción atómica o ICP (metales), polarimetría, pH, conductividad, TOC (agua).",
 "Los equipos se califican (DQ, IQ, OQ, PQ) y se calibran periódicamente con patrones trazables; se registra su uso en libros o sistemas validados."
])

add("Reclamos, retiros y devoluciones", "Reclamos, retiros del mercado y devoluciones", [
 "Todo reclamo de calidad se registra, se investiga (revisando el lote, sus registros y las muestras de retención), se determina la causa y se aplican acciones correctivas; se informa al reclamante y, si corresponde, a la ANMAT.",
 "El retiro del mercado (recall) se hace cuando un lote puede afectar la salud; se clasifica por riesgo (clase I a III), debe existir un procedimiento escrito, la trazabilidad de distribución permite llegar a todos los destinatarios y se evalúa la eficacia del retiro. Los productos devueltos se ponen en cuarentena y solo se reintegran si se demuestra que su calidad no se afectó."
])
