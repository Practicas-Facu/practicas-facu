import re
# ---------------- APS ----------------
APS = []
def a(t, tit, p, tb=None):
    d = {"t": t, "tit": tit, "p": p}
    if tb: d["tb"] = tb
    APS.append(d)
a("APS y promoción de la salud", "Atención primaria de la salud y promoción", [
 "Alma-Ata (1978) definió la APS como la asistencia sanitaria esencial, basada en métodos prácticos, científicamente fundados y socialmente aceptables, puesta al alcance de todos los individuos y familias de la comunidad con su plena participación y a un costo que la comunidad y el país puedan soportar. Es el primer nivel de contacto y parte integral del sistema de salud y del desarrollo social.",
 "Principios: accesibilidad, equidad, participación comunitaria, intersectorialidad, tecnología apropiada, enfoque en prevención y promoción, y continuidad. La participación comunitaria debe ser activa, consciente, organizada, sostenida y deliberada.",
 "Determinantes de la salud según Lalonde (1974): biología humana, medio ambiente, estilos de vida (el de mayor peso) y organización de la atención sanitaria (el que más recursos recibe).",
 "Carta de Ottawa (1986): la promoción de la salud proporciona a los pueblos los medios para mejorar su salud y ejercer mayor control sobre ella. Cinco áreas de acción: construir políticas públicas saludables, crear entornos favorables, reforzar la acción comunitaria, desarrollar aptitudes personales y reorientar los servicios de salud.",
 "Niveles de prevención: primaria (evitar la enfermedad: vacunas, educación), secundaria (diagnóstico precoz y tratamiento oportuno: screening), terciaria (rehabilitación, limitar secuelas) y cuaternaria (evitar la sobremedicalización).",
 "La salud es, según la OMS, un estado de completo bienestar físico, mental y social y no solamente la ausencia de enfermedad; las visiones actuales la entienden como un proceso dinámico, construido socialmente y con respeto por la cultura de cada comunidad (el caso Gerónima muestra los daños de una intervención sanitaria que ignora la interculturalidad)."
])
a("Derecho a la salud", "Derecho a la salud, ética y legislación", [
 "El derecho a la salud está garantizado por la Constitución Nacional (art. 42 y tratados de derechos humanos con jerarquía constitucional, art. 75 inc. 22) y leyes nacionales. Para evaluarlo se consideran disponibilidad, accesibilidad (física, económica, a la información, sin discriminación), aceptabilidad y calidad.",
 "Ley 26.529 de derechos del paciente: asistencia, trato digno, intimidad, confidencialidad, autonomía de la voluntad, información sanitaria, interconsulta y consentimiento informado. El consentimiento puede exceptuarse ante grave peligro para la salud pública, emergencia con riesgo para la vida cuando el paciente no puede consentir, o incapacidad sin representantes disponibles.",
 "El secreto profesional puede revelarse por justa causa: denuncia de enfermedades de notificación obligatoria, delitos de acción pública (con límites), peligro para terceros, cuando el paciente lo autoriza o por orden judicial.",
 "Funciones esenciales de la salud pública (OPS, 11 FESP): monitoreo de la situación de salud, vigilancia, promoción, participación social, políticas y planificación, regulación y fiscalización, acceso equitativo a servicios, recursos humanos, calidad, investigación y reducción del impacto de emergencias y desastres.",
 "El Programa Médico Obligatorio (PMO) fija las prestaciones mínimas que deben cubrir obras sociales y prepagas."
])
a("Sistemas de salud", "Sistemas de salud: modelos y el sistema argentino", [
 "Un sistema de salud incluye a los actores (Estado, financiadores, prestadores, población, industria) y define el modelo de atención (qué servicios y cómo), de financiamiento (de dónde salen los recursos) y de gestión (cómo se organizan).",
 "Modelos de financiamiento: universalista o Beveridge (Reino Unido; impuestos generales, cobertura universal, prestación pública), seguro social o Bismarck (Alemania; aportes obligatorios de trabajadores y empleadores a cajas o fondos, cobertura vinculada al empleo), de mercado o privado (EE. UU.; seguros voluntarios, con programas públicos focalizados como Medicare para mayores de 65 y Medicaid para pobres, administrado por cada estado), y el modelo socialista o Semashko.",
 "La Argentina tiene un sistema fragmentado con tres subsectores: público (gratuito y universal, hospitales y centros de salud), seguridad social (obras sociales nacionales y provinciales, PAMI; controladas por la Superintendencia de Servicios de Salud) y privado (prepagas, reguladas por la Ley 26.682).",
 "Modelo de Evans: describe las fallas del mercado en salud por la asimetría de información, la demanda inducida por el prestador y la intervención de terceros pagadores."
])
a("Epidemiología y vigilancia", "Epidemiología, estudios y vigilancia", [
 "La epidemiología estudia la distribución y los determinantes de los problemas de salud en poblaciones. La descriptiva caracteriza por persona, lugar y tiempo; la analítica prueba hipótesis causales.",
 "Diseños: transversales o de prevalencia (una foto en un momento: encuestas), casos y controles (parten del efecto y buscan la exposición; útiles para enfermedades raras o de baja prevalencia; estiman el OR), cohortes (parten de la exposición y siguen en el tiempo; miden incidencia y riesgo relativo, establecen la secuencia temporal), ensayos clínicos aleatorizados (experimentales) y ecológicos.",
 "Vigilancia epidemiológica: recolección sistemática, análisis e interpretación de datos para la acción. En la Argentina el Sistema Nacional de Vigilancia de la Salud (SNVS 2.0) define eventos de notificación obligatoria: algunos inmediata e individual ante caso sospechoso (sarampión, cólera, botulismo, rabia, poliomielitis), otros periódica o agrupada.",
 "El análisis de situación de salud (ASIS) describe la situación socio-histórica y cultural, demográfica, de morbimortalidad y de respuesta social y de servicios, para priorizar problemas."
])
a("Indicadores de salud", "Indicadores de salud", [
 "Tasa = eventos / población expuesta en un período × constante. Natalidad: nacidos vivos del año / población a mitad de año × 1000. Mortalidad general: defunciones / población × 1000.",
 "Mortalidad infantil: defunciones de menores de 1 año / nacidos vivos del año × 1000; se divide en neonatal (menores de 28 días; precoz menor de 7 días) y postneonatal (28 días a 11 meses). Mortalidad materna: muertes por causas del embarazo, parto y puerperio (hasta 42 días) / nacidos vivos × 10 000 (en la Argentina) o × 100 000.",
 "Incidencia: casos nuevos en un período / población en riesgo. Prevalencia: casos existentes en un momento / población; prevalencia ≈ incidencia × duración. Otros: esperanza de vida, años de vida potencialmente perdidos, AVAD."
])
a("Medicamentos y farmacoepidemiología", "Medicamentos esenciales, uso racional y farmacovigilancia", [
 "Medicamentos esenciales (OMS): los que cubren las necesidades prioritarias de salud de la población, seleccionados por su prevalencia, eficacia, seguridad y costo-efectividad comparativa; deben estar disponibles en todo momento, en cantidad suficiente, con calidad garantizada y a un precio asequible.",
 "Uso racional del medicamento (URM): que los pacientes reciban la medicación adecuada a sus necesidades clínicas, en la dosis correcta, por el tiempo necesario y al menor costo posible para ellos y la comunidad. Lo desfavorecen la polifarmacia, el uso inadecuado de antibióticos e inyectables, la automedicación inapropiada, la promoción comercial y la falta de información independiente.",
 "Ley 25.649 de prescripción por nombre genérico (denominación común internacional): obliga a prescribir por nombre genérico y permite al farmacéutico sustituir por una especialidad de menor precio con el mismo principio activo, forma y concentración, salvo indicación justificada del médico.",
 "Farmacoepidemiología: estudia el uso y los efectos de los medicamentos en grandes poblaciones. Los estudios de utilización de medicamentos (EUM) pueden ser de consumo, prescripción-indicación, indicación-prescripción, de esquema terapéutico, de factores que condicionan la prescripción, de consecuencias.",
 "Farmacovigilancia: detección, evaluación, comprensión y prevención de efectos adversos. En la Argentina la coordina el Sistema Nacional de Farmacovigilancia de la ANMAT; la herramienta principal es la notificación espontánea (tarjeta amarilla) por profesionales."
])
a("Economía de la salud", "Conceptos de economía aplicados a la salud", [
 "Bienes públicos (no rivales y no excluibles: vigilancia, saneamiento), bienes meritorios o preferentes (su consumo es prioritario para la autoridad independientemente de las preferencias individuales: vacunación, educación) y externalidades (efectos sobre terceros: negativas como la contaminación, positivas como la inmunidad colectiva).",
 "Equidad horizontal: igual tratamiento para necesidades iguales; vertical: tratamiento desigual para necesidades desiguales. Eficiencia: lograr resultados con el menor uso de recursos.",
 "Fallas del mercado en salud: asimetría de información, incertidumbre, externalidades, bienes públicos, monopolios y selección adversa y riesgo moral en los seguros."
])
a("Organización y administración", "Organización y administración de servicios", [
 "Fayol: funciones de la administración (planificar, organizar, dirigir, coordinar, controlar) y principios como unidad de mando y jerarquía. Taylor: administración científica del trabajo.",
 "Organización lineal o militar: autoridad única y directa, líneas claras, decisiones rápidas, pero rígida y con jefes sobrecargados. Funcional: especialistas con autoridad en su área (riesgo de múltiples mandos). Línea-staff: combina línea con asesores. Por comités: decisiones grupales, más lentas y con responsabilidad diluida. Los organigramas muestran la estructura formal, los niveles y las relaciones.",
 "Maslow ordena las necesidades en una pirámide: fisiológicas, seguridad, pertenencia o sociales, estima y autorrealización.",
 "Equipo de trabajo: grupo con objetivo común y responsabilidad compartida. Las 5 C: complementariedad, coordinación, comunicación, confianza y compromiso."
])

# ---------------- GESTIÓN ----------------
GES = []
def g(t, tit, p):
    GES.append({"t": t, "tit": tit, "p": p})
g("Comunicación con el paciente", "Comunicación farmacéutico-paciente", [
 "La comunicación es un proceso bidireccional: emisor, receptor, mensaje, canal, código y retroalimentación. Hay comunicación verbal y no verbal (gestos, postura, tono), que debe ser coherente con lo que se dice.",
 "La escucha activa implica prestar atención completa, no interrumpir, parafrasear, preguntar con preguntas abiertas y mostrar empatía; nuestras propias creencias y prejuicios filtran lo que escuchamos. Se evita el lenguaje técnico y se verifica que el paciente entendió.",
 "En la primera entrevista conviene presentarse, crear un clima de confianza, explorar las necesidades y preocupaciones del paciente y acordar un plan."
])
g("Medicamentos esenciales y uso racional", "Medicamentos esenciales, uso racional y comités de medicamentos", [
 "La lista modelo de medicamentos esenciales de la OMS (más de 350 fármacos) se actualiza cada dos años y sirve de base para listas nacionales y formularios hospitalarios.",
 "Uso racional: medicación adecuada, dosis correcta, tiempo necesario y menor costo. Estrategias de la OMS: comités de medicamentos y terapéutica, guías clínicas, listas de esenciales, información independiente, educación de prescriptores y pacientes, auditoría de prescripción, regulación de la promoción.",
 "Comités de farmacia y terapéutica: seleccionan medicamentos (formulario), elaboran guías, evalúan el uso y las reacciones adversas y promueven la educación.",
 "Clasificación del valor intrínseco de los medicamentos: elevado, relativo, dudoso o nulo (eficacia no demostrada por ensayos clínicos controlados), e inaceptable (riesgo mayor que beneficio, asociaciones irracionales)."
])
g("Búsqueda de información", "Búsqueda de información y clasificaciones", [
 "Ciclo de búsqueda: plantear la pregunta (formato PICO), elegir fuentes, diseñar la estrategia, buscar, evaluar críticamente y aplicar.",
 "Fuentes primarias (artículos originales), secundarias (bases de datos que indexan: PubMed/MEDLINE, LILACS, Cochrane) y terciarias (libros, compendios, guías).",
 "Operadores booleanos: AND restringe (ambos términos), OR amplía (cualquiera de los dos; operador de ampliación), NOT excluye. El MeSH es el vocabulario controlado de MEDLINE: permite buscar por descriptores normalizados. Los filtros limitan por tipo de estudio, fecha, idioma, edad, etc.",
 "Clasificaciones: ATC (anatómica-terapéutica-química) para medicamentos, con unidades DDD para estudios de consumo; CIE-10 para enfermedades."
])
g("Farmacovigilancia y seguridad", "Farmacovigilancia, PRM y seguridad del paciente", [
 "Reacción adversa a medicamentos: respuesta nociva y no intencionada a dosis habituales. Evento adverso serio: produce muerte, amenaza la vida, requiere hospitalización o la prolonga, causa incapacidad persistente, anomalía congénita o es médicamente importante.",
 "El algoritmo de Naranjo y el método de la OMS-UMC evalúan la causalidad: relación temporal, mejoría al retirar el fármaco (dechallenge), reaparición al reexponer (rechallenge), causas alternativas.",
 "En la Argentina: Sistema Nacional de Farmacovigilancia (ANMAT); la Disp. 5358/12 fija las buenas prácticas de farmacovigilancia de los titulares de registro (responsable de FV, informes periódicos, planes de gestión de riesgo). Los ESAVI son eventos supuestamente atribuibles a vacunación o inmunización. Algunos fármacos como la talidomida tienen programas de prevención de riesgo especiales.",
 "Problemas relacionados con medicamentos (PRM, Dader): de necesidad, efectividad y seguridad; los de seguridad cuantitativa se deben a dosis o duración mayores de lo necesario.",
 "Errores de medicación: fallas prevenibles en prescripción, transcripción, dispensación o administración (incluye omisión de dosis). Se abordan desde un enfoque sistémico (no punitivo): notificación, análisis de causas, doble chequeo, prescripción electrónica, separación de medicamentos de nombre o aspecto parecido y medicamentos de alto riesgo.",
 "Trazabilidad (ANMAT): identifica cada unidad con un código único para seguir su recorrido y evitar falsificaciones, robos y adulteraciones."
])
g("Atención farmacéutica", "Atención farmacéutica y seguimiento farmacoterapéutico", [
 "La atención farmacéutica es la participación activa del farmacéutico para la asistencia del paciente en la dispensación y seguimiento del tratamiento, cooperando con el médico, con el fin de lograr resultados que mejoren la calidad de vida. Incluye dispensación, indicación farmacéutica, seguimiento farmacoterapéutico, educación sanitaria y farmacovigilancia.",
 "El seguimiento farmacoterapéutico es continuo, sistematizado y documentado: oferta del servicio, entrevista, estado de situación, estudio, evaluación de PRM, intervención y nuevas entrevistas.",
 "Ejemplos: favorecer la adherencia en diabéticos e hipertensos, educar sobre riesgos de AINE (gastrolesividad, interacciones), detectar reacciones adversas en pacientes con psicofármacos."
])
g("Gestión de la farmacia", "Gestión de compras, stock y almacenamiento", [
 "La gestión de stock busca disponibilidad sin inmovilizar capital: punto de pedido, stock de seguridad, rotación, clasificación ABC y VEN (vitales, esenciales, no esenciales), sistema justo a tiempo (JAT, mínimos inventarios con entregas frecuentes).",
 "Recepción de pedidos: verificar remito y factura contra la orden, integridad de envases, lote y vencimiento, cadena de frío; registrar e ingresar al stock.",
 "Almacenamiento: orden FEFO (primero vence, primero sale), control de temperatura y humedad; la heladera debe mantener 2-8 °C, con registro diario de temperatura, sin alimentos, sin productos en la puerta. Los vencidos se separan y se tratan como residuos peligrosos (en la provincia de Buenos Aires, Ley 11.347 de residuos patogénicos/especiales); algunos próximos a vencer pueden devolverse al proveedor según acuerdos.",
 "El precio de venta al público (PVP) es el precio sugerido de venta en farmacia; los financiadores reconocen un porcentaje según convenio."
])
g("Sistema de salud y legislación", "Sistema de salud argentino y leyes relacionadas", [
 "Tres subsectores: público, seguridad social (obras sociales, controladas por la Superintendencia de Servicios de Salud, que fiscaliza el cumplimiento del PMO) y privado (prepagas, Ley 26.682).",
 "Ley 26.668 de producción pública de medicamentos (declara de interés nacional la producción de laboratorios públicos); Ley 25.649 de prescripción por nombre genérico; Ley 26.689 de enfermedades poco frecuentes (afectan a menos de 1 en 2000 personas; suelen ser crónicas, graves y con diagnóstico tardío).",
 "El gasto en salud incluye el público, el de seguridad social y el privado (de bolsillo y prepagas)."
])

def cls_ges(q):
    s=q.lower()
    for t,p in [("Comunicación con el paciente",r'comunica|escuch|diálogo|entrevista'),("Búsqueda de información",r'boolean|booleand|\band\b|\bnot\b|\bor\b|mesh|búsqueda|fuente|filtro|\batc\b|\bcie\b'),
                ("Farmacovigilancia y seguridad",r'farmacovig|fármacovig|adverso|reacci|esavi|notificaci|talidomida|error|prm|seguridad de (los )?pacientes|trazabilidad|falsific|naranjo|tarc'),
                ("Atención farmacéutica",r'atención farmac|seguimiento|adherencia|esquizofr|diabétic|aine'),
                ("Medicamentos esenciales y uso racional",r'esencial|uso racional|comité|valor intrínseco|eficacia terapéutica no|medicamento es una|medicamentos son una'),
                ("Gestión de la farmacia",r'refrigerador|heladera|pedido|stock|inventario|venc|caduc|pvp|eum|estudio de utilización'),
                ("Sistema de salud y legislación",r'ley|prepaga|subsector|sistema de salud|superintendencia|obras sociales|gasto|enfermedades raras|pmo|asimetr'),
                ("Comunicación con el paciente",r'comunica|escuch|diálogo|entrevista')]:
        if re.search(p,s): return t
    return "Medicamentos esenciales y uso racional"

def cls_aps(q):
    s=q.lower()
    for t,p in [("Indicadores de salud",r'tasa|indicador|mortalidad|natalidad'),("Epidemiología y vigilancia",r'snvs|vigilancia|asis|estudio|epidemiolog|notificación'),
                ("Medicamentos y farmacoepidemiología",r'urm|uso racional|medicamento|farmaco|25649|25.649|genérico|farmacéutico'),
                ("Derecho a la salud",r'derecho|consentimiento|secreto|fesp|funciones esenciales'),
                ("Sistemas de salud",r'bismarck|evans|medicaid|sistema de salud|beveridge|pmo|modelo'),
                ("Economía de la salud",r'meritori|equidad|externalidad|bien'),
                ("Organización y administración",r'organizaci|lineal|fayol|maslow|equipo|organigrama'),
                ("APS y promoción de la salud",r'aps|ottawa|lalonde|alma|salud|gerónima|milenio|determinante')]:
        if re.search(p,s): return t
    return "APS y promoción de la salud"

# --------------- FARMACOECONOMÍA ---------------
FEC = [{"t": "Economía de la salud", "tit": "Economía de la salud y del medicamento", "p": [
 "La economía estudia cómo asignar recursos escasos a necesidades ilimitadas. La economía de la salud aplica esos conceptos a la producción, distribución y consumo de bienes y servicios de salud. Ramas: microeconomía, macroeconomía; enfoque positivo (describe lo que es) y normativo (juicios sobre lo que debería ser). La política económica es la intervención del Estado para lograr objetivos económicos.",
 "Necesidades: primarias (vitales) y secundarias; individuales y colectivas. Costo de oportunidad: el valor de la mejor alternativa a la que se renuncia al elegir.",
 "Demanda de medicamentos: depende del precio, del ingreso, de los precios de sustitutos, de la prescripción médica (el que decide no paga ni consume), de la cobertura y de factores sociodemográficos y epidemiológicos. Elasticidad precio: la demanda de insulina es inelástica (bien necesario sin sustituto); la de suplementos dietarios, más elástica. Elasticidad ingreso > 1 indica bien de lujo; entre 0 y 1, bien normal necesario; < 0, bien inferior.",
 "Oferta: depende del precio, los costos de producción, la tecnología y la regulación. Costos fijos (no varían con la producción: alquiler, equipos), variables (materias primas), totales, medios y marginales; costo sanitario, directo e indirecto.",
 "Estructuras de mercado: competencia perfecta, monopolio (un oferente, por ejemplo por patente), oligopolio (pocos oferentes; típico del mercado farmacéutico por clases terapéuticas), competencia monopolística.",
 "Fallas del mercado: asimetría de información, externalidades, bienes públicos, monopolios, selección adversa (los de mayor riesgo buscan más seguro; el mercado la corrige con carencias, exámenes de ingreso o primas por riesgo) y riesgo moral. Fallas del Estado: ineficiencia, burocracia, captura.",
 "Patentes: dan exclusividad temporal (20 años) a una invención que sea novedosa, tenga actividad inventiva y aplicación industrial. Su obligatoriedad para medicamentos surgió con los acuerdos ADPIC/TRIPS de la OMC. Para que no impidan el acceso existen las licencias obligatorias, las importaciones paralelas y la producción pública.",
 "Políticas de contención de precios y gasto: prescripción por nombre genérico (Ley 25.649), listas positivas, precios de referencia, negociación de precios por un ente especializado, compras centralizadas.",
 "Evaluaciones económicas: costo-minimización (igual efectividad, se compara costo), costo-efectividad (unidades clínicas, razón incremental), costo-utilidad (AVAC/QALY) y costo-beneficio (todo en dinero)."]}]

RRHH = [{"t": "Recursos Humanos", "tit": "Gestión de recursos humanos", "p": [
 "La gestión de recursos humanos abarca planificación de la dotación, análisis y descripción de puestos, reclutamiento (interno o externo), selección (entrevistas, pruebas), inducción, capacitación y desarrollo, evaluación de desempeño, remuneración y beneficios, y clima y cultura organizacional.",
 "Motivación: Maslow (jerarquía de necesidades), Herzberg (factores higiénicos que evitan insatisfacción y factores motivadores), McGregor (teoría X e Y).",
 "Liderazgo: autocrático, democrático o participativo, laissez-faire; el liderazgo situacional adapta el estilo a la madurez del equipo. La comunicación interna, el trabajo en equipo y la gestión de conflictos son claves en una farmacia o servicio."]}]
