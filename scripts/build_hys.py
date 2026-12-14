"""Banco de Higiene y Saneamiento (Higiene y Salud Pública) armado a partir del material del Drive:
rejunte de parciales y finales (Aracama), «Parcial higiene.docx», «Ejercicios de desinfectantes»,
«Preguntas_higiene.docx» (temas del final), «Resumen HyS 2do parcial», «Resumen 2p HyS», «PARCIAL 1 HYS»
y las planillas de enfermedades."""
import json, random, sys

OUT = sys.argv[1]
M = 'higiene'
items = []
def add(**q):
    q['m'] = M
    items.append({k: v for k, v in q.items() if v not in (None, [], '')})

T_AGUA = 'Agua potable: calidad, análisis y potabilización'
T_POL = 'Polución de recursos hídricos y efluentes'
T_RES = 'Residuos sólidos y peligrosos'
T_DES = 'Desinfección y valoración de desinfectantes'
T_EPI = 'Enfermedades transmisibles: generalidades y profilaxis'
T_ENF = 'Enfermedades transmisibles: fichas por enfermedad'
T_AMB = 'Monitoreo de ambientes, superficies y personal'
T_CH = 'Controles higiénicos de alimentos, medicamentos y cosméticos'
SRC_R = 'Rejunte de parciales y finales (Aracama)'

# ------------------------------------------------------------------ opción múltiple de exámenes
mc = [
 (T_AGUA, 'Final 2017', 'Investigación de Pseudomonas aeruginosa en agua. ¿Qué opción es correcta?',
  ['Se enriquecen 10 mL de muestra en 90 mL de TSB', 'Se investiga la producción de nitrógeno en agua triptona con campanita a 42 °C',
   'En la prueba de oxidasa no debe verse cambio de color', 'Todas son correctas'], 0,
  'El enriquecimiento se hace en TSB y el aislamiento en agar cetrimide (37 °C, 24-48 h).',
  'La producción de N₂ se investiga en caldo nitrato (no en agua triptona), y la oxidasa positiva da color rosa-violáceo inmediato.'),
 (T_AGUA, 'Final 2017 · Parciales 2004 y 2015', 'Los microorganismos indicadores deben poseer las siguientes propiedades:',
  ['Ser fácilmente detectables y enumerables', 'Estar presentes siempre que los patógenos estén presentes', 'Sobrevivir más que los patógenos', 'A y B', 'Todas son correctas'], 4,
  'Un indicador debe ser fácil de detectar y contar, estar presente cuando hay patógenos (y aun sin ellos en medios contaminados), ausente en condiciones de higiene, sobrevivir más y resistir más que los patógenos.', None),
 (T_POL, 'Final 2017', 'La autodepuración de un recurso hídrico depende de:',
  ['El oxígeno disuelto disponible para los microorganismos aerobios que degradan la materia orgánica', 'La turbulencia', 'La temperatura', 'Todas son correctas', 'Ninguna es correcta'], 3,
  'El oxígeno disuelto, la turbulencia (aireación) y la temperatura (solubilidad del O₂ y velocidad metabólica) condicionan la autodepuración.', None),
 (T_DES, 'Final 2017', 'Factores que influyen en el proceso de desinfección:',
  ['Carga microbiana, concentración del desinfectante y tiempo de contacto', 'Temperatura, pH y estabilidad del desinfectante', 'Resistencia intrínseca del microorganismo y etapa de crecimiento', 'A y B son correctas', 'Todas son correctas'], 4,
  'Intervienen parámetros del desinfectante (concentración, tiempo, temperatura, pH, estabilidad, interferentes) y de los microorganismos (tipo, número, fase de desarrollo, localización, resistencia).', None),
 (T_DES, 'Recuperatorio 2.º parcial 2017', 'Ensayo de Kelsey-Sykes. ¿Qué afirmación es correcta?',
  ['Tamaño del inóculo: 1-3 × 10⁹ UFC/mL', 'Tiempo de contacto germicida: 10 minutos', 'Inactivación de la actividad residual: neutralización', 'Todas son correctas', 'Ninguna es correcta'], 2,
  'En Kelsey-Sykes el inóculo es 1-3 × 10⁸ UFC/mL (definido), el contacto es de 8 minutos y la actividad residual se inactiva por neutralización.',
  'El inóculo de 10⁹ y el contacto de 10 min son incorrectos.'),
 (T_DES, 'Recuperatorio 2.º parcial 2017', 'Ensayo según AFNOR (dilución-neutralización). ¿Qué afirmación es correcta?',
  ['Tamaño del inóculo: 1-3 × 10⁸ UFC/mL', 'Desinfectantes líquidos no miscibles en agua: 9 mL de cada dilución', 'Inactivación de la actividad residual: dilución y neutralización', 'Todas son correctas'], 2,
  'AFNOR: inóculo 1-3 × 10⁷/mL, desinfectantes miscibles en agua (9 mL de cada dilución), 5 min a 20-21 °C, inactivación por dilución y neutralización, criterio n ≤ N/10 (reducción de 5 log).',
  'El inóculo de 10⁸ corresponde a Kelsey-Sykes, y son líquidos miscibles, no inmiscibles.'),
 (T_CH, 'Recuperatorio 2.º parcial 2017', 'Recuento de Staphylococcus aureus en una sopa que no se cocina. ¿Qué es correcto?',
  ['NMP en caldo de Mossel y confirmación en agar violeta-bilis-glucosa', 'Siembra en agar Baird Parker, 48 h a 35-37 °C', 'Siembra en agar sulfito de bismuto: colonias negras con halo transparente', 'Enriquecimiento en TSB y aislamiento en Vogel-Johnson: colonias negras con halo amarillo', 'B y D son correctas'], 4,
  'S. aureus se aísla en Baird Parker (alimentos: colonias negras con halo por lecitinasa) o, tras enriquecer en TSB, en Vogel-Johnson (colonias negras por reducción de telurito, halo amarillo por fermentar manitol).',
  'El caldo de Mossel y el agar VBG son para enterobacterias; el sulfito de bismuto es para Salmonella.'),
 (T_CH, 'Recuperatorio 2.º parcial 2017', 'Investigación de Salmonella spp. en un producto farmacéutico categoría 3. ¿Cuál es la marcha correcta?',
  ['Preenriquecimiento en TSB → caldos tetrationato y selenito cistina → agar verde brillante y SPS', 'Preenriquecimiento en TSB → caldos tetrationato y selenito cistina → agar verde brillante y sulfito de bismuto', 'Preenriquecimiento en caldo lactosado → tetrationato y selenito → verde brillante y SPS', 'Preenriquecimiento en caldo lactosado → tetrationato y selenito → verde brillante y sulfito de bismuto', 'Ninguna es correcta'], 1,
  'Para productos farmacéuticos el homogenato (10 mL en 90 mL) se preenriquece en TSB; luego enriquecimiento selectivo (tetrationato, selenito cistina o Rappaport) 12-18 h y aislamiento en agar verde brillante y sulfito de bismuto. El caldo lactosado es el preenriquecimiento de alimentos; el SPS es para clostridios sulfito reductores.', None),
 (T_AMB, 'Recuperatorio 2.º parcial 2017', 'Control higiénico de ambientes y superficies. ¿Qué es correcto?',
  ['La vestimenta se controla con placa Rodac apenas el personal ingresa al área', 'Para manos se apoyan las yemas de los dedos sobre una placa con TSA, 48 h a 37 °C, y se cuentan colonias', 'La captación forzada de aire es un método cuantitativo', 'B y C son correctas', 'Todas son correctas'], 3,
  'El control de manos se hace por impresión de yemas en TSA; la captación forzada mide un volumen conocido de aire (UFC/m³), por eso es cuantitativa.',
  'La vestimenta se controla cuando el personal sale del área, no al entrar.'),
 (T_ENF, 'Recuperatorio 2.º parcial 2017', 'Disentería bacilar. ¿Qué es correcto?',
  ['Agente causal: Shigella dysenteriae, S. flexneri, S. boydii y S. sonnei', 'Reservorio: heces de persona infectada', 'Fuente de contaminación: agua o alimentos contaminados con heces', 'A y B son correctas', 'Todas son correctas'], 0,
  'Las cuatro especies de Shigella causan disentería bacilar; el reservorio es el hombre enfermo, las heces son la fuente de contaminación y el agua o los alimentos la fuente de infección.',
  'Confunde reservorio con fuente de contaminación y fuente de contaminación con fuente de infección.'),
 (T_EPI, 'Recuperatorio 2.º parcial 2017', 'Propiedades del agente causal:',
  ['Contagiosidad: capacidad de producir enfermedad en el infectado', 'Virulencia: capacidad de propagarse', 'Cantidad o concentración', 'A y B son correctas', 'Todas son correctas'], 2,
  'La dosis (cantidad) del agente condiciona la enfermedad. Infectividad es propagarse e invadir; patogenicidad, producir enfermedad; virulencia, producir casos graves o fatales.',
  'A y B intercambian definiciones.'),
 (T_ENF, 'Recuperatorio 2.º parcial 2017', 'Poliomielitis:',
  ['Reservorio: seres humanos enfermos', 'Fuente de contaminación: agua o alimentos contaminados con heces', 'Profilaxis: vacunas', 'A y C son correctas', 'Todas son correctas'], 3,
  'El reservorio es humano y la profilaxis, la vacuna (IPV/OPV). Las heces son la fuente de contaminación; el agua y los alimentos, la fuente de infección.', None),
 (T_AGUA, 'Primer parcial 2004', 'La metahemoglobinemia infantil se debe al consumo de agua con elevados niveles de:',
  ['Arsénico', 'Nitrato', 'Nitrito', 'A y B', 'B y C'], 4,
  'Los nitratos se reducen a nitritos (en boca o en el intestino del lactante, de menor acidez) y los nitritos oxidan la hemoglobina a metahemoglobina.', None),
 (T_POL, 'Primer parcial 2002', 'La eutrofización de un recurso hídrico se produce por el vertido de carga polutante que:',
  ['Aumenta la temperatura del recurso', 'Disminuye el oxígeno disuelto', 'Es tóxica para la cadena alimentaria', 'Es nutriente del fitoplancton (N y P: detergentes, fertilizantes)'], 3,
  'La eutrofización es el enriquecimiento con nitratos y fosfatos que dispara el crecimiento de algas.',
  'Aumentar la temperatura o bajar el OD hace perder capacidad autodepuradora; lo tóxico se asocia a bioacumulación y biomagnificación.'),
 (T_ENF, 'Primer parcial 2002', 'La amebiasis (disentería amebiana) es causada por:',
  ['Toxoplasma gondii', 'Giardia lamblia', 'Entamoeba histolytica', 'Ascaris lumbricoides'], 2,
  'Entamoeba histolytica es un protozoo que se transmite por agua o alimentos con quistes; incubación de 2-4 semanas.', None),
 (T_RES, 'Primer parcial 2002', 'El método de disposición de residuos sólidos de composting incluye:',
  ['Transformación aeróbica de la basura', 'Transformación anaeróbica de la basura', 'Incineración', 'A y B', 'Ninguna es correcta'], 0,
  'El compostaje es la degradación biológica aeróbica de la fracción orgánica hasta un producto estabilizado (compost).', None),
 (T_POL, 'Primer parcial 2002', 'La DBO permite:',
  ['Estimar la autodepuración de un recurso', 'Eliminar concentraciones elevadas de materia orgánica de un efluente', 'Determinar la concentración de materia orgánica biodegradable de un efluente', 'A y B', 'Todas son correctas'], 2,
  'La DBO mide el oxígeno que consumen los microorganismos para degradar la materia orgánica biodegradable: estima la carga orgánica. No elimina nada.', None),
 (T_POL, 'Primer parcial 2002', 'La eliminación de sólidos coloidales de un líquido residual puede realizarse mediante:',
  ['Rejas y tamices', 'Sedimentación', 'Flotación', 'Coagulación (seguida de sedimentación)'], 3,
  'Los coloides no sedimentan solos: hay que desestabilizarlos con coagulantes y luego decantar.', 'Rejas y tamices son para sólidos gruesos; sedimentación y flotación, para sólidos suspendidos.'),
 (T_POL, 'Primer parcial 2004 · Tema 1', 'El vuelco de un efluente industrial con temperatura produce:',
  ['Disminución del oxígeno disuelto', 'Aumento de la actividad metabólica de la cadena alimentaria', 'Aumento de la demanda béntica de oxígeno', 'B y C', 'Todas son correctas'], 4,
  'El calor baja la solubilidad del O₂ y acelera el metabolismo de toda la biota, incluida la del fondo: el OD cae por los dos lados.', None),
 (T_POL, 'Primer parcial 13/05/2015 · Tema 2', '¿Cuál es un efecto de las aguas residuales sobre los ecosistemas?',
  ['Aumento del oxígeno disuelto', 'Eutrofización', 'Aumento benéfico de la vida acuática', 'Ninguna es correcta'], 1,
  'La carga de nutrientes y materia orgánica produce eutrofización y baja del OD, además de cambios en el aspecto y olores.', None),
 (T_DES, 'Primer parcial 13/05/2015 · Tema 2', 'Un desinfectante ideal debe:',
  ['Ser de amplio espectro, de baja potencia microbicida y acción rápida', 'No ser inactivado por materia orgánica, ser compatible con detergentes y estable a la concentración de uso', 'No ser tóxico, ser inodoro y tener alta tensión superficial', 'No tener efecto residual'], 1,
  'Se busca alta potencia, amplio espectro, baja tensión superficial (para mojar bien), efecto residual, estabilidad, compatibilidad y que no lo inactive la materia orgánica.', None),
 (T_DES, 'Primer parcial 13/05/2015 · Tema 2', 'En relación con los desinfectantes, es cierto que:',
  ['La materia orgánica forma una barrera entre desinfectante y microorganismos y puede formar compuestos insolubles', 'Las radiaciones ionizantes y no ionizantes alteran la membrana plasmática', 'Los amonios cuaternarios son esterilizantes químicos'], 0,
  'La materia orgánica protege a los microorganismos y consume o inactiva el desinfectante.', 'Las radiaciones dañan el ADN; los amonios cuaternarios son desinfectantes de bajo nivel, no esterilizantes.'),
 (T_ENF, 'Primer parcial 2004', '¿Cuál es el agente causal de la fiebre tifoidea?',
  ['Salmonella enterica serotipo Typhi', 'Shigella dysenteriae', 'Vibrio cholerae', 'Escherichia coli O157:H7'], 0,
  'Bacilo gramnegativo, anaerobio facultativo, flagelado; reservorio estrictamente humano.', None),
]
for i, (t, src, q, o, c, w, wn) in enumerate(mc):
    add(id=f'HY-MC{i+1}', t=t, ex=['F'] if 'Final' in src else (['P2'] if '2.º' in src or 'Recu' in src else ['P1']),
        k='mc', q=q, o=o, c=c, a=o[c], w=w, wn=wn, src=src + ' · ' + SRC_R)

# -------- opción múltiple con varias correctas
ms = [
 (T_EPI, 'Primer parcial', 'Cadena epidemiológica. Seleccioná las afirmaciones correctas:',
  ['El reservorio puede ser animado o inanimado y en él el agente debe permanecer sin reproducirse',
   'Las vías de salida son sinónimo de fuente de infección',
   'El agente causal es un elemento o fuerza (biológico, químico, físico, mecánico) que en un ambiente apropiado y en contacto con un huésped susceptible puede originar enfermedad',
   'La vía de entrada es sinónimo de fuente de contaminación',
   'Tanto la fuente de contaminación como la de infección son intermediarios en la transmisión indirecta'], [2, 4],
  'En el reservorio el agente se reproduce y se perpetúa (si no se reproduce es un depósito). La vía de entrada es por donde ingresa al huésped (piel, mucosas); la fuente de contaminación es quien pasa el agente al intermediario (fuente de infección).'),
 (T_POL, 'Primer parcial', 'Polución orgánica de un recurso: elegí las descripciones correctas de cada zona.',
  ['Zona oligosapróbica: OD normal, DBO muy baja, amoníaco muy bajo, nitratos muy altos y algas normales',
   'Zona de degradación: OD bajo, DBO muy alta, amoníaco alto, nitratos muy altos y algas bajas',
   'Zona de recuperación: OD alto, DBO baja, amoníaco bajo, nitrato alto y algas muy altas',
   'Zona polisapróbica: OD normal, DBO muy baja, amoníaco muy bajo, nitrato muy alto y algas normales',
   'Zona mesosapróbica: OD muy bajo, DBO alta, amoníaco muy alto, nitrato bajo y algas altas'], [0, 2, 4],
  'En la zona de degradación los nitratos todavía están bajos (el N está como amoníaco); la polisapróbica es la de máxima carga orgánica, con OD muy bajo y DBO muy alta.'),
 (T_POL, '2.º parcial 2014', 'Determinaciones en líquidos residuales. Marcá las correctas:',
  ['Las sustancias reactivas a la o-toluidina estiman la concentración de detergentes', 'Los sólidos sedimentables se miden en el cono de Imhoff', 'Las sustancias solubles en éter estiman grasas y aceites', 'La demanda de oxígeno puede evaluarse con DBO, DQO, DTeO o DTO'], [0, 1, 2, 3],
  'La clave del rejunte marca «Todas son correctas»: sólidos sedimentables en cono de Imhoff, grasas y aceites como sustancias solubles en éter, y la demanda de oxígeno por DBO, DQO, DTeO o DTO. Ojo: fuera de la cátedra, la o-toluidina se conoce sobre todo como reactivo de cloro residual; si te lo preguntan, seguí la clave de la cátedra.'),
]
for i, (t, src, q, o, c, w) in enumerate(ms):
    add(id=f'HY-MS{i+1}', t=t, ex=['P2'] if '2.º' in src else ['P1'], k='ms', q=q, o=o, c=c,
        a='Correctas: ' + ', '.join('abcde'[j] for j in c), w=w, src=src + ' · ' + SRC_R)

# ------------------------------------------------------------------ verdadero / falso
vf = [
 (T_POL, 'Los desagües urbanos o cloacales son un grave problema de contaminación por su materia orgánica, patógenos y detergentes.', True, 'Aportan carga orgánica (baja el OD), patógenos fecales y nutrientes.'),
 (T_POL, 'La capacidad autodepuradora de un curso de agua se favorece por la llegada de otras aguas con menor concentración de sustancias orgánicas.', True, 'Diluyen la carga y aportan turbulencia y oxígeno.'),
 (T_POL, 'La eutrofización es un fenómeno que aumenta el oxígeno disuelto porque crecen algas fotosintéticas.', False, 'Disminuye el OD: la alfombra de algas bloquea la luz, mueren las capas inferiores y su degradación consume el oxígeno hasta dejar condiciones anaerobias (SH₂, metano).'),
 (T_POL, 'La DQO indica el oxígeno que consumen los microorganismos al metabolizar aeróbicamente la materia orgánica biodegradable.', False, 'Esa es la DBO. La DQO es el oxígeno necesario para oxidar químicamente toda la materia oxidable (biodegradable o no).'),
 (T_AGUA, 'El sabor y el color no tienen relevancia al analizar la potabilidad de una muestra de agua.', False, 'Son características físicas que el CAA exige (inodora, incolora, sabor inobjetable).'),
 (T_POL, 'Los vertidos industriales a los cursos de agua no tienen importancia para la salud pública porque no producen enfermedades.', False, 'Detergentes, fenoles, metales y pesticidas son tóxicos y afectan la salud y los ecosistemas.'),
 (T_AGUA, 'El Código Alimentario Argentino es una fuente de tipo consultiva.', True, 'Así lo responde la cátedra en los parciales 2015 y 2017.'),
 (T_POL, 'Las aguas subterráneas se contaminan con mayor facilidad que las superficiales.', False, 'Las superficiales se contaminan con más facilidad, pero tienen mayor capacidad autodepuradora.'),
 (T_POL, 'La polución térmica se produce por un aumento de la temperatura del agua y disminuye el oxígeno disuelto.', True, 'A mayor temperatura, menor solubilidad de los gases.'),
 (T_AGUA, 'Para determinar arsénico en agua, se libera como arsina, que produce una mancha en tiras impregnadas con bromuro de mercurio.', True, 'Método de Gutzeit.'),
 (T_AGUA, 'Los nitratos se determinan por espectrofotometría UV a 220 nm.', True, 'Se corrige la materia orgánica con una lectura a 275 nm.'),
 (T_AGUA, 'La dureza se determina con EDTA y se expresa como sales de magnesio.', False, 'Se expresa como mg/L de CaCO₃ (titulación con EDTA, negro de eriocromo T, pH 10).'),
 (T_AGUA, 'La metahemoglobinemia infantil es atribuible a altos contenidos de nitritos en el agua.', True, 'Los nitritos oxidan la hemoglobina; en lactantes, con menor acidez gástrica, los nitratos se reducen a nitritos.'),
 (T_AGUA, 'Los cloruros se titulan con nitrato de plata y cromato de potasio sin necesidad de ajustar el pH.', False, 'El pH debe estar entre 7 y 8,3: más alto precipita AgOH y más bajo el cromato pasa a dicromato y falla el indicador.'),
 (T_AGUA, 'La curva de calibración de fluoruros (SPADNS) tiene pendiente positiva.', False, 'Es de pendiente negativa: a más fluoruro, menos color (menor absorbancia).'),
 (T_AGUA, 'El aumento paulatino de cloruros en el historial de una fuente de agua sugiere contaminación por excretas.', True, 'Los cloruros son un indicador químico de contaminación fecal.'),
 (T_AGUA, 'Con DPD o KI solo pueden determinarse las formas combinadas de cloro.', False, 'Permiten determinar cloro libre, combinado y total.'),
 (T_POL, 'Los contaminantes del agua solo pueden ser sustancias químicas.', False, 'También biológicos (bacterias, virus, parásitos, excretas) y físicos (calor, sólidos).'),
 (T_POL, 'El vertido de un exceso de fertilizantes inorgánicos produce eutrofización y muerte de la vida acuática.', True, 'Aporta N y P.'),
 (T_POL, 'El OD y la DBO son buenos índices para medir contaminación por desechos inorgánicos.', False, 'Miden contaminación orgánica (biodegradable).'),
 (T_POL, 'La sobreexplotación de un acuífero puede provocar intrusión salina.', True, 'En zonas costeras el agua de mar avanza sobre el acuífero.'),
 (T_AGUA, 'El mayor riesgo microbiano del agua se relaciona con la contaminación por excrementos humanos o animales.', True, 'Por eso se buscan indicadores de contaminación fecal.'),
 (T_POL, 'La eutrofización es la capacidad de un curso de agua de asimilar cargas contaminantes sin modificar su equilibrio.', False, 'Eso es la capacidad autodepuradora.'),
 (T_POL, 'Las aguas calientes y estáticas aumentan la concentración de oxígeno disuelto.', False, 'La disminuyen: menos solubilidad y menos aireación.'),
 (T_AGUA, 'La mayoría de los químicos del agua de consumo son peligrosos solo por exposición prolongada, excepto el nitrato.', True, 'El nitrato tiene efecto agudo (metahemoglobinemia).'),
 (T_AGUA, 'A mayor concentración de fluoruros, mayor absorbancia, porque la curva es de pendiente negativa.', False, 'Pendiente negativa significa que a mayor concentración, menor absorbancia.'),
 (T_DES, 'En los desinfectantes, la materia orgánica genera una barrera para el contacto con los microorganismos y forma compuestos insolubles.', True, 'Por eso se limpia antes de desinfectar.'),
 (T_EPI, 'La higiene tiene por objeto solo la conservación de la salud.', False, 'También mejorarla y prevenir enfermedades.'),
 (T_AGUA, 'Cloruros y dureza no afectan la salud del consumidor pero sí la aceptabilidad del agua.', True, 'Son parámetros de aceptabilidad (sabor, incrustaciones).'),
 (T_POL, 'La eutrofización se produce por aumento de microorganismos aerobios al entrar fósforo al ecosistema.', False, 'Se debe al aporte masivo de N y P en un ecosistema de renovación lenta (un lago), que dispara el crecimiento de algas.'),
 (T_AGUA, 'La desinfección del agua con hipoclorito es más efectiva a pH ácido.', True, 'A pH ácido predomina el HClO (no disociado), mucho más bactericida que el ion hipoclorito.'),
 (T_AGUA, 'Una causa de contaminación del agua en zonas rurales puede ser un pozo de abastecimiento mal construido.', True, 'Por filtración desde pozos ciegos o superficie.'),
 (T_RES, 'La ley 24.051 regula la temperatura de manipulación de los residuos peligrosos.', False, 'Define y categoriza los residuos peligrosos y regula su generación, transporte, tratamiento y disposición.'),
 (T_RES, 'El manejo de residuos implica hacer segregación de los mismos.', True, 'Separar en origen por tipo y peligrosidad.'),
 (T_RES, 'Residuo es todo material que, pese a tener valor de uso directo, es descartado por su propietario.', False, 'Es todo material que no tiene valor de uso directo y es descartado por su propietario.'),
]
for i, (t, q, c, w) in enumerate(vf):
    add(id=f'HY-VF{i+1}', t=t, ex=['P1'], k='vf', q=q, c=c, a='Verdadero' if c else 'Falso', w=w, src=SRC_R + ' · Parcial higiene')

# ------------------------------------------------------------------ desarrollo de parciales
op = [
 (T_DES, ['P2'], 'Indique qué es un desinfectante y las características que debe cumplir.',
  'La desinfección elimina o destruye los agentes infecciosos fuera del organismo por aplicación directa de un medio químico o físico; un buen desinfectante reduce 5 log (99,999 %). Requisitos: efectividad, no generar resistencia, no ser corrosivo ni dejar residuos, inodoro y seguro para el personal y el ambiente.', 'Parcial higiene'),
 (T_AGUA, ['P1'], 'Investigación en agua de bacterias heterótrofas aerobias y anaerobias facultativas: protocolo y límite del CAA.',
  'Recuento en placa por siembra en profundidad: 1 mL de muestra en TSA fundido a 44-46 °C, incubación 48 h a 35-37 °C. Límite del CAA: ≤ 500 UFC/mL. En reservorios domiciliarios, si se supera y el resto de los parámetros cumple, solo se exige higienizar el reservorio y repetir el recuento.', 'Parcial higiene'),
 (T_AGUA, ['P1'], 'Análisis fisicoquímico. Muestra 1: límpida, sin olor, pH 7,5, fluoruros ≤ 0,01 mg/L, cloro residual ≤ 0,01 mg/L, sulfatos 650 mg/L, dureza 800 mg/L. ¿Es potable según el CAA?',
  'No apta: sulfatos (> 400 mg/L) y dureza (> 400 mg/L como CaCO₃) superan el máximo, el cloro residual está por debajo del mínimo de 0,2 mg/L y el fluoruro por debajo del rango (0,6-1,7 mg/L según la temperatura media).', 'Parcial higiene'),
 (T_AGUA, ['P1'], 'Muestra 2: límpida, sin olor, pH 7,2, fluoruros 0,10 mg/L, cloro residual 2,10 mg/L, sulfatos 150 mg/L, dureza 300 mg/L. ¿Es potable según el CAA?',
  'Cumple pH, sulfatos, dureza y cloro residual (≥ 0,2 mg/L), pero el fluoruro (0,10 mg/L) está debajo del mínimo de 0,6 mg/L: no cumple el CAA en ese parámetro.', 'Parcial higiene'),
 (T_AGUA, ['P1'], 'Muestra 3: límpida, sin olor, pH 5,2, fluoruros 0,8 mg/L, cloro residual 0,4 mg/L, sulfatos 50 mg/L, dureza 200 mg/L. ¿Es potable según el CAA?',
  'No apta por pH: 5,2 está fuera del rango 6,5-8,5. El resto cumple.', 'Parcial higiene'),
 (T_POL, ['P1'], 'Defina brevemente: bioacumulación, residuo peligroso, tiempo de contacto y fuente puntual de contaminación.',
  'Bioacumulación: acumulación de sustancias en organismos vivos a concentraciones mayores que en el medio, creciente a lo largo de la cadena trófica. Residuo peligroso: por su naturaleza (tóxico, corrosivo, inflamable, explosivo, infeccioso, ecotóxico) puede dañar la salud o el ambiente. Tiempo de contacto: lo que un desinfectante debe permanecer sobre la superficie para ser efectivo; el tiempo de reducción decimal (D) reduce la población un 90 %. Fuente puntual: emisión en un punto identificable (descarga de una industria o planta de tratamiento).', 'Parcial higiene'),
 (T_AGUA, ['P1'], 'Relacione: A coagulación · B desinfección · C desripiado y desarenado · D captación/tamización, con: 1 eliminar sólidos discretos (piedras, arena) · 2 inactivar patógenos · 3 eliminar elementos grandes antes del bombeo · 4 agregar reactivos para desestabilizar coloides.',
  'A-4, B-2, C-1, D-3.', 'Parcial higiene'),
 (T_DES, ['P2'], 'Brote de Listeria monocytogenes en una planta de verduras: se usará cresol (fenólico) en superficies. ¿Qué método de evaluación usaría? Esquematice el protocolo.',
  'Coeficiente de fenol: series de tubos con 5 mL de diluciones de cresol y de fenol (1/60 a 1/100); cada tubo se inocula con 0,5 mL de cultivo de 24 h en TSB; a los 5, 10 y 15 min se repica una alícuota a 10 mL de TSB estéril; incubar 24-48 h y leer turbidez. La mayor dilución del cresol que mata en 10 min pero no en 5 min, dividida por la del fenol con igual resultado, es el coeficiente. Un buen desinfectante tiene coeficiente > 1. Luego se confirma la concentración en uso con AFNOR o Kelsey-Sykes.', 'Parcial higiene'),
 (T_AGUA, ['P1'], 'Explique cómo se toma una muestra de agua de canilla para análisis microbiológico.',
  'Con guantes: limpiar el exterior de la canilla con alcohol 70°; dejar correr 1-2 min con caudal fuerte y cerrar; flamear si es metálica; abrir, descartar la primera porción (caliente) y con flujo no turbulento llenar un frasco estéril (con tiosulfato si hay cloro) y cerrarlo enseguida. Rotular (quién, dónde, fecha y hora) y conservar a 4 °C, máximo 12 h hasta el análisis.', SRC_R),
 (T_AGUA, ['P1'], 'Describa la investigación de ausencia de Pseudomonas aeruginosa en agua de abastecimiento.',
  'Enriquecer 100 mL de muestra en TSB (37 °C, 24 h); aislar en agar cetrimide (37 °C, 24-48 h) y observar pigmento; repicar a TSA inclinado para cultivo puro y realizar: producción de N₂ en caldo nitrato con campanita a 42 °C 24 h; oxidasa (rosa-violáceo inmediato); King A (piocianina, se extrae con cloroformo en medio amoniacal) y King B (fluoresceína bajo UV). El CAA exige ausencia en 100 mL.', SRC_R),
 (T_AGUA, ['P1'], 'Describa la determinación del grupo coliforme por NMP en agua y su límite según el CAA.',
  'Tres series de tubos con caldo MacConkey y campanita de Durham: 10 mL de muestra en tubos de doble concentración, 1 mL y 0,1 mL en simple concentración; 37 °C 24-48 h. Son positivos los que viran (ácido) y forman gas; con la combinación se lee el NMP en tablas. Límite: ≤ 3 coliformes/100 mL. Para fecales/E. coli se repica a MacConkey a 44,5 °C y agua triptona (indol con Kovacs): ausencia en 100 mL.', SRC_R),
 (T_AGUA, ['P1'], 'Explique la cloración en exceso del punto de ruptura (breakpoint).',
  'Al agregar cloro, primero se consume en oxidar sustancias reductoras y forma cloraminas (cloro combinado); al seguir agregando, las cloraminas se destruyen y el residual cae hasta un mínimo: el breakpoint. Pasado ese punto, el cloro agregado aparece como cloro libre en proporción directa. Se clora por encima para asegurar la desinfección y mantener residual libre en la distribución. La cantidad consumida hasta lograr el residual es la demanda de cloro.', SRC_R),
 (T_AGUA, ['P1'], 'Ordene las etapas de potabilización del agua superficial.',
  'Captación → rejas/tamices → desarenado → coagulación-floculación → decantación (sedimentación) → filtración → desinfección (cloración) → almacenamiento y distribución.', SRC_R),
 (T_POL, ['P1'], '¿Qué tratamiento aplicaría a cada contaminante de un líquido residual: sólidos gruesos, suspendidos, coloidales, inorgánicos disueltos y orgánicos biodegradables y no biodegradables?',
  'Gruesos: desbaste (rejas, tamices), desarenadores, trituradores. Suspendidos: sedimentación, flotación, filtración al vacío. Coloidales: coagulación y sedimentación, adsorción. Inorgánicos disueltos: evaporación, precipitación, intercambio iónico, ósmosis inversa. Orgánicos biodegradables: aerobios (lagunas de oxidación, lechos percoladores, barros activados) y anaerobios (digestión de lodos). No biodegradables: ozonización, oxidación fotoquímica.', SRC_R),
 (T_POL, ['P1'], 'Defina DBO, describa su fundamento y cómo se calcula.',
  'Es el oxígeno que consume una biomasa para degradar la materia orgánica biodegradable de una muestra en un tiempo dado (DBO5: 5 días a 20 °C, en oscuridad). Se hacen diluciones de la muestra con agua saturada de O₂ (con nutrientes y siembra); se mide el OD inicial y, tras 5 días, el final. DBO = (OD inicial − OD final) × factor de dilución, usando las diluciones que consumieron entre el 40 y el 70 % del oxígeno. Mayor DBO, mayor contaminación orgánica (< 3 mg/L baja; > 15 mg/L alta).', SRC_R + ' · Preguntas del final'),
 (T_POL, ['P1'], 'Explique el proceso de eutrofización antrópica acelerada, sus efectos y consecuencias.',
  'Aporte excesivo de nitratos y fosfatos (fertilizantes, detergentes, efluentes) → proliferación de algas que forman una alfombra superficial → no llega luz a las capas inferiores y mueren los organismos fotosintéticos y aerobios → la materia orgánica muerta se acumula en el fondo y su degradación agota el OD → predominan anaerobios que producen SH₂ y metano: agua turbia, malolorida, sin vida acuática.', SRC_R),
 (T_POL, ['P1'], '¿Qué ocurre con el oxígeno de un lago cuando se vierte un líquido caliente?',
  'Baja el oxígeno disuelto porque disminuye la solubilidad de los gases y, a la vez, se acelera el metabolismo de la biota (mayor consumo de O₂, también en el fondo). Pierde capacidad autodepuradora y puede llegar a condiciones anaerobias.', 'Preguntas del final'),
 (T_POL, ['P1'], 'Nombre en orden las zonas del proceso de autodepuración de un recurso hídrico.',
  'Zona de degradación → zona de descomposición activa (polisapróbica, OD mínimo) → zona de recuperación (mesosapróbica) → zona de aguas limpias (oligosapróbica). El OD cae y luego se recupera; el amoníaco sube y se oxida a nitratos; las algas reaparecen en la recuperación.', SRC_R),
 (T_RES, ['P1'], 'Defina residuo peligroso, la ley que lo regula y cómo se diferencia de un residuo patógeno. Mencione dos métodos de tratamiento.',
  'Residuo peligroso: el que puede causar daño directo o indirecto a seres vivos o contaminar el ambiente (tóxico, inflamable, corrosivo, reactivo, ecotóxico); lo regula la Ley 24.051. Los patógenos son los que pueden transmitir enfermedades (residuos hospitalarios, cultivos, cortopunzantes). Tratamientos: incineración controlada, tratamiento fisicoquímico (neutralización, oxidación), estabilización/encapsulamiento y relleno de seguridad.', SRC_R),
 (T_RES, ['P1'], 'Describa el enterramiento sanitario (relleno sanitario) como método de disposición de residuos sólidos.',
  'Se elige un terreno sin acuíferos cercanos ni riesgo de inundación; se impermeabiliza el fondo y se colectan lixiviados y gases. Los residuos se depositan en capas, se compactan y se cubren diariamente con tierra. La degradación anaerobia genera biogás (metano) y lixiviados que deben tratarse. Al cerrarlo se cubre y foresta; luego pueden asentarse construcciones livianas.', SRC_R),
 (T_EPI, ['P1'], 'Indique las formas de transmisión indirecta de las enfermedades transmisibles con un ejemplo de cada una.',
  'Hay separación en tiempo y espacio entre reservorio y huésped. Por vehículos (objetos inanimados): agua (cólera, fiebre tifoidea, polio), alimentos (botulismo), suelo (anquilostomiasis, tétanos). Por vectores: mecánicos (moscas) o biológicos; total si el ciclo completo ocurre en el vector (Chagas) y parcial si parte ocurre en un mamífero (paludismo). Por aire: núcleos de gotitas o aerosoles (tuberculosis) y polvo.', SRC_R),
 (T_EPI, ['P1'], 'Enumere las medidas de profilaxis a nivel del huésped susceptible y del reservorio.',
  'Huésped: higiene personal y de la vivienda, educación sanitaria, nutrición, inmunización activa (vacunas) o pasiva (inmunoglobulinas), quimioprofilaxis. Reservorio humano: diagnóstico precoz, notificación obligatoria, tratamiento, aislamiento, cuarentena, vigilancia y búsqueda de portadores. Reservorio animal: diagnóstico, tratamiento o sacrificio. Ambiente: desinfección y control.', SRC_R),
 (T_AMB, ['P2'], 'Diseñe el monitoreo ambiental de un área de control microbiológico de 6 × 6 m (mesadas, pileta, picos de gas, estufa, baños termostáticos y un cuarto con flujo laminar; trabajan un técnico y dos profesionales).',
  'Aire: sedimentación espontánea (placas de TSA abiertas durante el trabajo, en la zona central, junto a mesadas y dentro del flujo laminar; cualitativo, UFC/tiempo) y captación forzada (impactador o frasco lavador con agua peptonada y fluxómetro; cuantitativo, UFC/m³). Superficies lisas (mesadas, interior del flujo): placas de contacto RODAC con neutralizante. Irregulares (canillas, picos de gas, picaportes, manijas): hisopado con caldo neutralizante. Personal: impresión de yemas en TSA y RODAC sobre la vestimenta al salir del área. Incubar 48 h a 30-35 °C (bacterias) y luego 72 h más o SDA para hongos. Comparar con límites de alerta y acción.', 'ParcialesHyS · Problema del tema 4'),
 (T_CH, ['P2'], 'Explique qué representan n, c, m y M en un plan de muestreo y qué tipo de plan es.',
  'Plan por atributos de tres clases. n: número de unidades analizadas; c: número máximo de unidades que pueden estar entre m y M; m: límite aceptable (debajo, calidad aceptable); M: límite inaceptable que ninguna unidad puede superar. El lote se rechaza si alguna supera M o si más de c superan m. A mayor n con c fijo, más estricto.', SRC_R + ' · 2.º parcial 2014'),
 (T_CH, ['P2'], '¿Cómo prepara el homogenato para el control higiénico de un producto?',
  'Cosméticos y fármacos: 10 g o mL + 90 mL de diluyente (buffer fosfato pH 7,2 o peptona-NaCl), dilución 1/10, con neutralizante de conservantes, tensioactivo (polisorbato 80) si es insoluble o graso, perlas de vidrio y, si hace falta, calor suave (≤ 40-45 °C). Alimentos: 25 g + 225 mL de solución fisiológica (o 50 + 450). Debe quedar a pH neutro y sembrarse dentro de la hora.', 'Resumen 2p HyS'),
 (T_DES, ['P2'], 'Compare los métodos de valoración de desinfectantes: coeficiente de fenol, AFNOR y Kelsey-Sykes.',
  'Coeficiente de fenol: inóculo no definido, contacto 5-10-15 min, inactivación por dilución, compara con fenol 5 %; da una relación, no la concentración de uso. AFNOR (dilución-neutralización): 5 cepas (S. aureus, E. faecalis, E. coli, P. aeruginosa, M. smegmatis), inóculo 1-3 × 10⁷/mL, 5 min a 20 °C, inactivación por dilución y neutralización; criterio n ≤ N/10 con 100 < N < 400 (reducción de 5 log); da la CMB. Kelsey-Sykes (capacidad): inóculo 1-3 × 10⁸/mL en tres adiciones, contacto 8 min, con interferentes orgánicos y agua dura, inactivación por neutralización; criterio: ≤ 5 UFC/5 gotas tras el 2.º inóculo.', SRC_R),
]
for i, (t, ex, q, a, src) in enumerate(op):
    add(id=f'HY-OP{i+1}', t=t, ex=ex, k='open', q=q, a=a, src=src)

# ------------------------------------------------------------------ problemas de desinfectantes
probs = [
 ('Coeficiente de fenol. Fenol 5 %: diluciones 1/60, 1/70, 1/80, 1/90, 1/100 → 5 min: − − + + + · 10 min: − − − + + · 15 min: − − − + +. Desinfectante X: 1/250, 1/300, 1/350, 1/400, 1/450 → 5 min: − − + + + · 10 min: − − − + + · 15 min: − − − + +. ¿Es válido? Calcule el coeficiente.',
  [('Validez', 'Al diluir aparece crecimiento, al aumentar el tiempo desaparece y no hay saltos (un tubo sin crecimiento seguido de uno con crecimiento a mayor tiempo).', None, 'Ambos ensayos son válidos.'),
   ('Diluciones de corte', 'Busco la mayor dilución que muestra crecimiento a 5 min pero no a 10 min.', None, 'Fenol 1/80 · X 1/350'),
   ('Coeficiente', 'Se divide la dilución del desinfectante por la del fenol.', 'CF = 350 / 80', 'CF ≈ 4,4: X a 1/350 es unas 4 veces más activo que el fenol 5 %')],
  'CF ≈ 4,4 (válido). La concentración de prueba para AFNOR o Kelsey-Sykes parte de esa dilución.'),
 ('Coeficiente de fenol con fenol: 5 min − − + + + · 10 min − − − + + · 15 min − − + + + (1/60 a 1/100). ¿Es válido?',
  [('Lectura', 'En 1/80 no hay crecimiento a 10 min pero sí a 15 min.', None, 'Ensayo inválido: un organismo muerto a 10 min no puede crecer a 15 min.')],
  'Inválido.'),
 ('Fenol: 5 min − − − + + · 10 min − − − + + · 15 min − − − + +. ¿Es válido? ¿Qué haría?',
  [('Lectura', 'Es coherente, pero ninguna dilución cumple «crece a 5 min y no a 10 min»: el corte está entre 1/80 y 1/90.', None, 'Válido, sin dilución útil: ensayar una dilución intermedia entre 1/80 y 1/90.')],
  'Válido; repetir con una dilución entre 1/80 y 1/90.'),
 ('Fenol: 5 min − − + + + · 10 min − − − − + · 15 min − − − − + (1/60 a 1/100). ¿Qué dilución se usa?',
  [('Lectura', 'Cumplen el criterio 1/80 y 1/90; se toma la de mayor dilución.', None, '1/90')],
  'Válido; se usa 1/90.'),
 ('Fenol 5 %: 5 min − − + + + · 10 min − − − − + · 15 min − − − − + (1/60-1/100). Desinfectante Z: 1/200, 1/300, 1/400, 1/500, 1/600 → 5 min − + + + + · 10 min − − − + + · 15 min − − − − +. Calcule el coeficiente.',
  [('Validez', 'Ambos son coherentes en dilución y tiempo.', None, 'Válido'),
   ('Cortes', 'Mayor dilución que crece a 5 y no a 10 min.', None, 'Fenol 1/90 · Z 1/400'),
   ('Coeficiente', None, 'CF = 400 / 90', 'CF ≈ 4,4')],
  'CF = 400/90 ≈ 4,4: Z a 1/400 es unas 4 veces más activo que el fenol 5 %.'),
 ('AFNOR. Diluciones 1/120, 1/100, 1/80, 1/60 (n) y control N: S. aureus 360/30/21/0 (N 278); E. faecalis > 300/112/7/0 (N 131); E. coli 150/40/9/0 (N 149); P. aeruginosa > 300/79/12/0 (N 182); M. smegmatis 93/0/0/0 (N 165). ¿Cuál es la CMB?',
  [('Validez', 'Los N deben estar entre 100 y 400 y el crecimiento debe bajar al aumentar la concentración.', '100 < N < 400', 'Válido'),
   ('Criterio', 'En cada cepa, n ≤ N/10 (reducción de 5 log).', 'n ≤ N/10', 'A 1/80: 21 ≤ 27,8; 7 ≤ 13,1; 9 ≤ 14,9; 12 ≤ 18,2; 0 ≤ 16,5'),
   ('Conclusión', 'A 1/100 falla, por ejemplo, S. aureus (30 > 27,8).', None, 'CMB = 1/80')],
  'La concentración mínima bactericida es 1/80.'),
 ('Kelsey-Sykes con un desinfectante de concentración bactericida 1/80. Diluciones 1/100, 1/80, 1/60: 1.er inóculo 250, 50, 0 UFC/5 gotas · 2.º inóculo 3/5 gotas, 100 UFC, 2 UFC · 3.er inóculo 5/5, 5/5, 1/5 gotas. ¿Qué concentración cumple?',
  [('Validez', 'Más concentración, menos crecimiento; más inóculos, más crecimiento.', None, 'Válido'),
   ('Criterio', 'Se evalúa el 2.º inóculo: debe haber ≤ 5 UFC/5 gotas.', None, 'Solo 1/60 cumple (2 UFC)')],
  'La concentración efectiva en condiciones de suciedad es 1/60.'),
]
for i, (q, steps, a) in enumerate(probs):
    s = [{k: v for k, v in zip(('t', 'e', 'f', 'r'), st) if v} for st in steps]
    add(id=f'HY-PR{i+1}', t=T_DES, ex=['P2'], k='prob', q=q, s=s, a=a, src='Ejercicios de desinfectantes · ' + SRC_R)

# ------------------------------------------------------------------ temas del final oral
oral = [
 'Tratamiento de residuos hasta su disposición final y clasificación; Clostridium tetani.', 'Calidad de agua (Pseudomonas) y botulismo del lactante.',
 'Potabilización de agua y toxoinfección.', 'DBO5 (cálculos y explicación) y malaria.', 'Tipos de enfermedades transmitidas por alimentos y efecto de un vertido caliente sobre un recurso hídrico.',
 'Ensayo de Kelsey-Sykes, un alternativo, y enfermedades de contagio directo con ejemplos.', 'AFNOR vs. fenol, y Chagas.', 'Toxoplasmosis y glutaraldehído.',
 'Enfermedad por vector parcial e indicador de contaminación fecal y su determinación.', 'Enfermedad por vector total y comparación Kelsey-Sykes vs. fenol.', 'Todo AFNOR y tétanos.',
 'Toxoinfección y eutrofización.', 'Potabilización de agua y sífilis.', 'Control higiénico en área cosmética e infección alimentaria.',
 'Chagas y métodos para sustancias orgánicas disueltas en líquidos residuales.', 'Comparación AFNOR vs. Kelsey-Sykes y enfermedad por suelo.', 'Controles de gotas oftálmicas y enfermedad de transmisión directa no sexual.',
 'Enfermedad de transmisión directa y autodepuración.', 'Controles de fármaco categoría III y enfermedades de transmisión directa.', 'Diferencias entre DBO y DBO5.',
 'Importancia higiénico-sanitaria de la determinación de nitrógeno e intoxicación alimentaria.', 'Aceptabilidad microbiana del agua potable y enfermedad por vector.',
 'Ensayo de Salmonella en mayonesa y enfermedad parasitaria por vector.', 'Control de agua y enfermedad parasitaria transmitida por agua.', 'Enfermedad viral transmitida por agua y determinación de fluoruros con su importancia.',
 'Compostaje y enfermedad viral por agua.']
for i, q in enumerate(oral):
    add(id=f'HY-OR{i+1}', t='Temas del final oral (pares de la cátedra)', ex=['F'], k='open', q='Tema de final: ' + q,
        a='Preparalo combinando las fichas y resúmenes de Teoría: cada par junta un tema de saneamiento (agua, efluentes, residuos, desinfectantes o controles) con una enfermedad transmisible. Para la enfermedad respondé siempre: agente causal, reservorio, fuente de contaminación e infección, mecanismo, síntomas, tratamiento y profilaxis.',
        src='Preguntas_higiene.docx (temas tomados en finales)')

# ------------------------------------------------------------------ enfermedades: fichas y preguntas generadas
E = [
 ('Fiebre tifoidea', 'Agua', 'Salmonella enterica serotipo Typhi (bacilo gramnegativo, anaerobio facultativo, flagelado)', 'Estrictamente humano', 'Heces y orina de enfermos o portadores crónicos', 'Agua potable contaminada, hielo, moluscos, mala higiene de manos de manipuladores', 'Invasión intracelular; forma biofilms en la vesícula biliar (portador crónico)', 'Síndrome febril prolongado (39-40 °C escalonado), astenia, cefalea, dolor abdominal, constipación o diarrea; incubación 8-14 días', 'Antibióticos', 'Saneamiento y agua segura, control de manipuladores, lavado de manos; vacuna para grupos de riesgo (laboratorio, viajeros, contactos)'),
 ('Cólera', 'Agua', 'Vibrio cholerae O1 y O139 (productores de enterotoxina)', 'Ser humano; agua dulce o marina', 'Heces y vómitos de enfermos', 'Agua o alimentos contaminados, mariscos crudos', 'La toxina activa la adenilato ciclasa del enterocito: se bloquea la absorción de Na⁺, sale Cl⁻ y agua a la luz', 'Diarrea acuosa masiva «agua de arroz» sin fiebre, vómitos, calambres, deshidratación y shock', 'Rehidratación oral o IV; antibióticos como complemento', 'Agua potable, saneamiento, higiene de alimentos, desinfección concurrente (heces y vómitos) y terminal'),
 ('Disentería bacilar (shigelosis)', 'Agua', 'Shigella dysenteriae, S. flexneri, S. boydii y S. sonnei (toxina Shiga)', 'Hombre enfermo', 'Heces', 'Vía fecal-oral directa o por agua y alimentos contaminados', 'Invade la mucosa del colon (rectosigmoides)', 'Diarrea mucosanguinolenta, fiebre, vómitos, cólicos; incubación 1-3 días', 'Antibióticos e hidratación', 'Agua segura, higiene de manos y alimentos'),
 ('Disentería amebiana', 'Agua', 'Entamoeba histolytica (protozoo)', 'Hombre', 'Heces con quistes', 'Agua o alimentos con quistes (trofozoítos y quistes)', 'Invasión intestinal y extraintestinal (puede diseminarse al hígado)', 'Diarrea, fiebre, dolor abdominal; incubación 2-4 semanas', 'Antiparasitarios', 'Agua segura, saneamiento, higiene alimentaria'),
 ('Leptospirosis', 'Agua', 'Leptospira interrogans (espiroqueta gramnegativa, aerobia estricta, extremos en gancho)', 'Ratas, ratones, perros, bovinos y porcinos', 'Orina de animales infectados', 'Agua o suelo húmedo contaminados, a través de piel lesionada y mucosas', 'Leptospiremia y diseminación a hígado, riñón, pulmón y meninges; vasculitis', 'Forma leve: fiebre, cefalea, mialgias. Grave (Weil): ictericia, insuficiencia renal, hemorragias', 'Antibióticos', 'Control de roedores, botas y guantes, evitar aguas estancadas, vacunar animales; doxiciclina en grupos de riesgo'),
 ('Hepatitis A', 'Agua', 'Virus de la hepatitis A', 'Hombre', 'Heces', 'Agua y alimentos contaminados (fecal-oral)', 'Replicación hepática con daño inmunomediado', 'Ictericia, fatiga, náuseas, coluria', 'De sostén', 'Vacuna, agua segura, redes cloacales, higiene de manos'),
 ('Poliomielitis', 'Agua', 'Poliovirus 1, 2 y 3 (enterovirus, ARN, sin envoltura)', 'Ser humano', 'Heces (3-6 semanas) y secreciones nasofaríngeas', 'Agua y alimentos contaminados con heces', 'Se replica en orofaringe e intestino, invade ganglios y en el 1-2 % llega al SNC: destruye motoneuronas', 'Abortiva (fiebre, cefalea), meningitis aséptica o paralítica: parálisis flácida aguda asimétrica', 'No hay cura: soporte y rehabilitación', 'Vacunas IPV (inyectable) y OPV (oral), saneamiento'),
 ('Botulismo', 'Alimentos', 'Clostridium botulinum (bacilo grampositivo, anaerobio, esporulado)', 'Suelo, sedimentos e intestino de animales', 'Suelo y sedimentos', 'Conservas caseras, enlatados o fermentados mal procesados (toxina preformada); en el lactante, esporas (miel)', 'La neurotoxina bloquea la liberación de acetilcolina en la placa motora: parálisis flácida descendente', 'Visión borrosa, sequedad bucal, disfagia, disartria, debilidad descendente hasta parálisis respiratoria', 'Antitoxina precoz y soporte ventilatorio', 'Esterilización correcta de conservas, desechar latas abombadas, no dar miel a menores de 1 año'),
 ('Intoxicación estafilocócica', 'Alimentos', 'Staphylococcus aureus (enterotoxinas termoestables)', 'Personas (piel, fosas nasales, heridas) y animales', 'Manipuladores portadores (tos, estornudos, manos)', 'Pastelería con crema, sándwiches de jamón, mayonesas, lácteos', 'Toxina preformada que actúa como superantígeno (intoxicación)', 'Inicio rápido (1-6 h): vómitos intensos, náuseas, calambres, diarrea', 'Rehidratación', 'Higiene de manipuladores y alimentos fuera de 5-60 °C'),
 ('Enfermedad por Bacillus cereus', 'Alimentos', 'Bacillus cereus (toxina emética y enterotoxinas diarreicas)', 'Suelo', 'Malas prácticas de manufactura', 'Alimentos mal refrigerados (arroz recalentado)', 'Toxina emética preformada o enterotoxina producida en el intestino', 'Forma emética (vómitos a las pocas horas) o diarreica', 'De sostén', 'Refrigeración rápida y correcta de alimentos cocidos'),
 ('E. coli enterohemorrágica', 'Alimentos', 'Escherichia coli productora de toxina Shiga (O157:H7)', 'Ganado vacuno sano y otros rumiantes', 'Heces de animales o humanos infectados', 'Carne picada poco cocida, leche cruda, agua no segura, contacto fecal-oral', 'La toxina Shiga inactiva la subunidad 60S ribosomal y daña el endotelio (sobre todo renal)', 'Diarrea que pasa a sanguinolenta; síndrome urémico hemolítico: anemia hemolítica, plaquetopenia, insuficiencia renal', 'Hidratación; se desaconsejan antibióticos y antiperistálticos (aumentan la liberación de toxina)', 'Cocción completa, evitar contaminación cruzada, higiene de manos'),
 ('Toxoplasmosis', 'Alimentos', 'Toxoplasma gondii (protozoo intracelular obligado)', 'Felinos (ciclo sexual); hombre, aves y mamíferos como intermediarios', 'Heces de gato con ooquistes', 'Carne cruda o poco cocida con quistes, verduras, agua o suelo con ooquistes, placenta', 'Taquizoítos (fase aguda), quistes tisulares y ooquistes', 'Casi siempre asintomática; adenopatías. Grave en inmunodeprimidos. Congénita: aborto, hidrocefalia, calcificaciones, coriorretinitis', 'Pirimetamina + sulfadiazina', 'Cocción de carnes, lavar verduras, evitar heces de gato (sobre todo embarazadas)'),
 ('Triquinosis', 'Alimentos', 'Trichinella spiralis (nematodo)', 'Cerdo, jabalí, roedores', 'Faena domiciliaria y chacinados caseros', 'Carne de cerdo o de caza mal cocida', 'Larvas maduran en el intestino; las nuevas migran y se enquistan en músculo estriado', 'Fase intestinal: diarrea. Muscular: fiebre, mialgias, edema palpebral; puede dar miocarditis', 'Antiparasitarios y corticoides', 'Cocción completa, control sanitario de la carne (digestión artificial)'),
 ('Anquilostomiasis', 'Suelo', 'Ancylostoma duodenale y Necator americanus (nematodos)', 'Ser humano infectado', 'Suelo como depósito de larvas', 'Larvas del suelo que penetran la piel (pies descalzos)', 'Ciclo de Loss: piel → pulmón → tráquea → intestino; se fijan al yeyuno y succionan sangre', 'Prurito cutáneo, tos, dolor epigástrico, anemia ferropénica', 'Antihelmínticos', 'Calzado, disposición sanitaria de excretas, desparasitación'),
 ('Tétanos', 'Suelo', 'Clostridium tetani (bacilo grampositivo, anaerobio estricto, esporulado, «palillo de tambor»)', 'Hombre y animales (intestino)', 'Tierra, heces animales, material sucio', 'Heridas contaminadas con esporas (zona anaerobia)', 'La tetanospasmina viaja por transporte axonal retrógrado y bloquea la liberación de GABA y glicina', 'Trismus, risa sardónica, rigidez y espasmos generalizados', 'Inmunoglobulina antitetánica, metronidazol, limpieza de la herida', 'Vacunación con refuerzo cada 10 años. No es contagiosa'),
 ('Dengue', 'Vectores', 'Virus del dengue (Flaviviridae, 4 serotipos)', 'Ser humano (primates en ciclos selváticos)', 'Picadura del mosquito', 'Hembra de Aedes aegypti infectada', 'Replicación en monocitos y macrófagos, liberación de citoquinas y aumento de la permeabilidad vascular', 'Fiebre, dolor retroocular, mialgias, exantema; grave: extravasación de plasma y sangrados', 'Soporte e hidratación; paracetamol (no AINEs)', 'Eliminar criaderos (descacharrización), repelentes, vacuna'),
 ('Chagas', 'Vectores', 'Trypanosoma cruzi (protozoo flagelado)', 'Más de 150 especies de mamíferos', 'Heces de la vinchuca', 'Heces del vector frotadas en la herida o mucosas; transfusión, congénita, oral', 'Tripomastigotes invaden células y se replican como amastigotes; daño directo e inmunomediado. Vector biológico total', 'Signo de Romaña, chagoma; crónico: miocardiopatía, megacolon, megaesófago', 'Benznidazol o nifurtimox', 'Control de la vinchuca, mejora de viviendas, tamizaje en sangre y embarazadas'),
 ('Paludismo (malaria)', 'Vectores', 'Plasmodium spp. (protozoo)', 'Ser humano infectado', 'No aplica: transmisión por vector', 'Hembra de Anopheles infectada; transfusión, trasplante, congénita', 'Esporozoítos → fase hepática → invasión de eritrocitos con lisis cíclica (24, 48 o 72 h). Vector biológico parcial', 'Escalofríos, fiebre alta y sudoración cíclicos; anemia', 'Antipalúdicos (cloroquina según especie)', 'Control del mosquito, quimioprofilaxis en viajeros, diagnóstico precoz'),
 ('Tuberculosis', 'Directa', 'Mycobacterium tuberculosis (aerobio estricto, crecimiento lento, BAAR)', 'Humano', 'Secreciones respiratorias de personas con TB activa', 'Aerosoles (núcleos de gotitas) inhalados', 'Sobrevive en macrófagos alveolares y forma granulomas; puede reactivarse años después', 'Tos crónica, hemoptisis, fiebre vespertina, sudoración nocturna, pérdida de peso', '4 antibióticos 2 meses y 2 antibióticos 4 meses', 'Diagnóstico precoz, notificación, aislamiento, BCG'),
 ('Sífilis', 'Directa', 'Treponema pallidum (espiroqueta)', 'Exclusivamente humano', 'Lesiones activas y fluidos', 'Contacto sexual o transmisión vertical', 'Endarteritis obliterante: necrosis local y úlcera (chancro)', 'Chancro duro; secundaria con exantema palmoplantar; terciaria: gomas, neurosífilis, cardiovascular', 'Penicilina intramuscular', 'Preservativo, control prenatal, educación'),
 ('Hepatitis B', 'Directa', 'Virus de la hepatitis B (ADN con envoltura)', 'Ser humano', 'Sangre y fluidos corporales', 'Sexual, perinatal, agujas o material contaminado', 'Replicación en hepatocitos con daño inmunomediado', 'Ictericia, fatiga, coluria; puede ser asintomática o crónica', 'Antivirales (tenofovir, entecavir)', 'Vacunación universal y del recién nacido, bioseguridad'),
 ('Hantavirus', 'Otras', 'Hantavirus (virus ARN)', 'Roedores silvestres', 'Orina, saliva y heces de roedores', 'Inhalación de aerosoles de excretas de roedores', 'Infecta el endotelio y aumenta la permeabilidad: edema pulmonar', 'Fiebre, mialgias, luego dificultad respiratoria', 'Soporte (internación, asistencia respiratoria)', 'Control de roedores, ventilar y mojar con lavandina antes de barrer lugares cerrados'),
]
VIAS = {'Agua': 'Transmitida por agua', 'Alimentos': 'Transmitida por alimentos', 'Suelo': 'Transmitida por suelo', 'Vectores': 'Transmitida por vectores', 'Directa': 'Transmisión directa', 'Otras': 'Otras (aire, roedores)'}
rnd = random.Random(7)
fichas_by = {}
for e in E:
    n, via, ag, res, fc, fi, mec, sin, trat, prof = e
    fichas_by.setdefault(VIAS[via], []).append({'n': n, 'E': f'Agente causal: {ag}. Reservorio: {res}. Fuente de contaminación: {fc}. Fuente de infección: {fi}.',
                                                'M': mec, 'C': sin, 'L': f'Tratamiento: {trat}. Profilaxis: {prof}.'})
agents = [e[2] for e in E]
for i, e in enumerate(E):
    n, via, ag, res, fc, fi, mec, sin, trat, prof = e
    others = [a for a in agents if a != ag]
    o = rnd.sample(others, 3) + [ag]
    rnd.shuffle(o)
    add(id=f'HY-EN{i+1}A', t=T_ENF, ex=['P2'], k='mc', q=f'{n}: ¿cuál es el agente causal?', o=o, c=o.index(ag), a=ag,
        w=f'Reservorio: {res}. Fuente de infección: {fi}.', src='Resumen HyS 2.º parcial y planilla de enfermedades')
    vias = ['Agua', 'Alimentos', 'Suelo', 'Vectores', 'Directa']
    if via in vias:
        add(id=f'HY-EN{i+1}V', t=T_ENF, ex=['P2'], k='mc', q=f'Según la clasificación de la cátedra, {n} es una enfermedad…',
            o=[VIAS[v] for v in vias], c=vias.index(via), a=VIAS[via], w=f'Fuente de infección: {fi}.', src='Listado de enfermedades transmisibles por grupo')
    add(id=f'HY-EN{i+1}F', t=T_ENF, ex=['P2'], k='open', q=f'Complete la ficha de {n}: agente causal, reservorio, fuentes de contaminación e infección, mecanismo, síntomas, tratamiento y profilaxis.',
        kp=[f'Agente: {ag}', f'Reservorio: {res}', f'Fuente de contaminación: {fc}', f'Fuente de infección: {fi}', f'Mecanismo: {mec}', f'Síntomas: {sin}', f'Tratamiento: {trat}', f'Profilaxis: {prof}'],
        src='Resumen HyS 2.º parcial')

# ------------------------------------------------------------------ teoría
teoria = [
 {'t': T_AGUA, 'tit': 'Agua potable: qué exige el Código Alimentario Argentino',
  'p': ['Agua potable es la apta para la alimentación y el uso doméstico: inodora, incolora y de sabor inobjetable, sin microorganismos patógenos ni sustancias químicas en concentraciones peligrosas.',
        'Los microorganismos indicadores revelan que pudo haber patógenos: deben estar presentes en medios contaminados aun sin patógenos, ausentes en condiciones de higiene, sobrevivir y resistir más que los patógenos, ser inocuos y fáciles de contar. Los clásicos son los coliformes totales, los fecales (termotolerantes), E. coli y los enterococos.',
        'Los componentes inorgánicos que afectan la salud son, entre otros, amoníaco, arsénico, cadmio, cianuro, cobre, cromo, fluoruro, manganeso, mercurio, nitrato, nitrito, plata y plomo. Cloruros y dureza afectan la aceptabilidad, no la salud.'],
  'tb': [{'t': 'Parámetros, métodos y límites del CAA', 'h': ['Parámetro', 'Método', 'Límite CAA'], 'rows': [
      ['Bacterias heterótrofas', 'Recuento en TSA por siembra en profundidad', '≤ 500 UFC/mL'],
      ['Coliformes totales', 'NMP en caldo MacConkey con campanita', '≤ 3/100 mL'],
      ['Coliformes fecales / E. coli', 'Repique a 44,5 °C y agua triptona (indol)', 'Ausencia en 100 mL'],
      ['Pseudomonas aeruginosa', 'TSB → cetrimide → TSA → nitrato 42 °C, oxidasa, King A y B', 'Ausencia en 100 mL'],
      ['pH', 'Tira o pHmetro', '6,5-8,5'],
      ['Turbiedad', 'Nefelometría', '≤ 3 NTU'],
      ['Cloruros', 'AgNO₃ con cromato a pH 7-8,3', '≤ 350 mg/L'],
      ['Cloro residual', 'DPD a 515 nm', '≥ 0,2 mg/L'],
      ['Amoníaco', 'Espectrofotometría 640 nm', '≤ 0,2 mg/L'],
      ['Nitritos', 'Espectrofotometría 543 nm', '≤ 0,10 mg/L'],
      ['Nitratos', 'UV 220 nm (corrección a 275 nm)', '≤ 45 mg/L'],
      ['Fluoruros', 'SPADNS a 570 nm (pendiente negativa)', '0,6-1,7 mg/L según temperatura'],
      ['Sulfatos', 'Turbidimetría con BaCl₂ a 420 nm', '≤ 400 mg/L'],
      ['Dureza total', 'EDTA con negro de eriocromo T a pH 10', '≤ 400 mg/L CaCO₃'],
  ]}]},
 {'t': T_POL, 'tit': 'Contaminación del agua, eutrofización y tratamiento de efluentes',
  'p': ['Las aguas superficiales se contaminan con más facilidad pero se autodepuran mejor; el caudal diluye, la turbulencia airea y el calor baja el oxígeno disuelto. Las fuentes pueden ser puntuales (un punto identificable) o difusas.',
        'La contaminación puede ser física (calor, sólidos), química (orgánica: hidrocarburos, solventes, pesticidas, detergentes; inorgánica: metales, sales, ácidos) o biológica. Lo biodegradable lleva a eutrofización; lo no biodegradable, a bioacumulación.',
        'DBO: oxígeno que necesitan los microorganismos para degradar la materia orgánica biodegradable (DBO5, 5 días a 20 °C). DQO: oxígeno para oxidar químicamente toda la materia oxidable. DBO < 3 mg/L, contaminación baja; 3-15, media; > 15, alta.',
        'El tratamiento de efluentes sigue el orden pretratamiento (rejas, tamices, desarenado), primario (sedimentación, flotación), secundario (biológico: barros activados, lechos percoladores, lagunas) y terciario (acondicionamiento, remoción de nutrientes o no biodegradables).'],
  'tb': [{'t': 'Zonas de autodepuración', 'h': ['Zona', 'OD', 'DBO', 'Amoníaco', 'Nitratos', 'Algas'], 'rows': [
      ['Degradación', 'Bajo', 'Muy alta', 'Alto', 'Bajos', 'Bajas'],
      ['Polisapróbica (descomposición activa)', 'Mínimo', 'Muy alta', 'Muy alto', 'Bajos', 'Ausentes'],
      ['Mesosapróbica (recuperación)', 'En aumento', 'Baja', 'Bajo', 'Altos', 'Muy altas'],
      ['Oligosapróbica (aguas limpias)', 'Normal', 'Muy baja', 'Muy bajo', 'Altos', 'Normales'],
  ]}]},
 {'t': T_DES, 'tit': 'Desinfección: definiciones, mecanismos y valoración',
  'p': ['Desinfección: eliminar agentes infecciosos fuera del organismo por un medio físico o químico. Antisepsia: aplicarlo sobre piel o mucosas. Esterilización: destruir toda forma de vida. Sanitización: reducir a niveles seguros (99,9 %).',
        'Mecanismos: alteración del ADN (radiaciones UV e ionizantes; alquilantes como glutaraldehído, formaldehído, óxido de etileno), de proteínas y enzimas (calor, ácidos y álcalis, oxidantes como peróxido y yodo, metales pesados) y de la membrana (alcoholes, fenoles, amonios cuaternarios, jabones).',
        'Grado alto: destruye toda forma de vida bacteriana, incluidas esporas en tiempos largos (glutaraldehído 2 %, ortoftalaldehído, ácido peracético, hipoclorito > 5000 ppm). Intermedio: no destruye esporas (alcohol 70 %, fenol 5 %). Bajo: no destruye esporas, micobacterias ni algunos virus y hongos (amonios cuaternarios).',
        'Factores: tiempo de contacto, concentración (coeficiente de dilución), temperatura, pH, estabilidad, formulación, interferentes (materia orgánica, agua dura) y, del microorganismo, tipo, número, fase de desarrollo, localización y resistencia (intrínseca o adquirida por mutación, plásmidos o transposones).'],
  'tb': [{'t': 'Métodos de valoración de desinfectantes', 'h': ['Criterio', 'Coeficiente de fenol', 'AFNOR (dilución-neutralización)', 'Kelsey-Sykes (capacidad)'], 'rows': [
      ['Inóculo', 'No definido', '1-3 × 10⁷/mL, 5 cepas', '1-3 × 10⁸/mL, 3 adiciones'],
      ['Contacto', '5, 10 y 15 min', '5 min a 20 °C', '8 min'],
      ['Inactivación', 'Dilución', 'Dilución y neutralización', 'Neutralización'],
      ['Criterio', 'Mata a 10 y no a 5 min; CF = dil. desinfectante / dil. fenol', 'n ≤ N/10 con 100 < N < 400 (5 log)', '≤ 5 UFC/5 gotas tras el 2.º inóculo'],
      ['Resultado', 'Relación con el fenol 5 %', 'Concentración mínima bactericida', 'Concentración eficaz con suciedad y agua dura'],
  ]}]},
 {'t': T_EPI, 'tit': 'Enfermedades transmisibles: la cadena epidemiológica',
  'p': ['Cadena: agente causal en un reservorio → puerta de salida → vía de transmisión (directa o indirecta) → puerta de entrada → huésped susceptible. Reservorio: donde el agente se reproduce y perpetúa (si solo persiste sin reproducirse es un depósito). Fuente de infección: desde donde pasa al huésped. Fuente de contaminación: quien pasa el agente al intermediario.',
        'Propiedades del agente: infectividad (propagarse e invadir), patogenicidad (producir enfermedad), virulencia (casos graves o fatales) y adaptabilidad. Portadores: sanos, en incubación, convalecientes, crónicos.',
        'Transmisión indirecta: por vehículos (agua, alimentos, suelo, objetos), por vectores mecánicos o biológicos (total: Chagas; parcial: paludismo) y por aire (núcleos de gotitas y polvo). Directa: contacto, gotas de Pflügge, sexual, vertical.',
        'Enfermedades transmitidas por alimentos: intoxicación (toxina preformada, como botulismo o S. aureus), infección (el microorganismo, como Salmonella) y toxoinfección (microorganismo que produce toxina en el intestino, como C. perfringens o B. cereus diarreico).',
        'Endemia: presencia continua en una zona. Epidemia: casos por encima de lo esperado. Pandemia: epidemia en varios países. Brote: dos o más casos relacionados. Emergente: nueva o extendida a nuevas zonas; reemergente: reaparece tras haber disminuido.']},
 {'t': T_AMB, 'tit': 'Monitoreo microbiológico de ambientes, superficies y personal',
  'p': ['Busca verificar la calidad del aire y superficies en la zona de proceso, prevenir contaminaciones y liberaciones de lotes contaminados y evaluar la limpieza y sanitización. Las áreas controladas usan filtros HEPA (99,97 % para 0,3 µm) o ULPA (99,9995 % para 0,12 µm). El ser humano libera 5-15 g de partículas por día: es el principal contaminante.',
        'Aire: sedimentación espontánea (placas abiertas; cualitativo, UFC/tiempo; no perturba el flujo laminar) y captación forzada (impactador centrífugo, filtración en gelatina o frasco lavador con agua peptonada; cuantitativa, UFC/m³).',
        'Superficies: placas de contacto RODAC para superficies lisas, hisopado para irregulares y lavado-plaqueo para grandes superficies o zonas inaccesibles. Siempre remover los residuos de medio que quedan. Personal: impresión de yemas y RODAC sobre la vestimenta al salir.',
        'Medios: TSA con neutralizantes (48 h para bacterias y 72 h más para hongos) y SDA para hongos. Neutralizantes: lecitina + polisorbato 80 + histidina (aldehídos, fenoles), lecitina + polisorbato (amonios cuaternarios), tiosulfato (halogenados), lecitina (clorhexidina).',
        'Límites de alerta (media + 2 DE) y de acción (media + 3 DE). Si se superan: investigar causa raíz (mantenimiento, limpieza, parámetros físicos, entrenamiento), identificar género y especie y aplicar acciones correctivas.']},
 {'t': T_CH, 'tit': 'Controles higiénicos de alimentos, medicamentos y cosméticos',
  'p': ['La contaminación depende de factores intrínsecos (formulación, conservantes, pH, actividad de agua, nutrientes) y extrínsecos (materias primas, agua, envases, equipos, personal, BPF). Puede dar alteraciones observables (color, olor, separación de fases) o no observables (pérdida de conservante o de actividad, patógenos, toxinas).',
        'Criterio microbiológico: método, límite y plan de muestreo. Mandatorio (no puede excederse; lo fija la autoridad) o consultivo (alerta de fallas). Planes por variables (dos categorías, para medicamentos) o por atributos de dos o tres clases (n, c, m, M; para alimentos).',
        'Normas: CAA para alimentos; Disp. ANMAT 6967/2022 para medicamentos no estériles (incluye complejo Burkholderia cepacia en productos acuosos y Candida albicans en vía vaginal; aw < 0,6 permite reducir frecuencia); Disp. 1108/99 para cosméticos (tipo 1: ≤ 5 × 10² UFC/g; tipo 2: ≤ 5 × 10³; ausencia de coliformes, P. aeruginosa, S. aureus y clostridios sulfito reductores en talcos).',
        'Recuentos: en placa (30-300 UFC), por NMP para recuentos bajos o en 10 placas. Presencia o ausencia: (pre)enriquecimiento → aislamiento en medio selectivo y diferencial → cultivo puro → pruebas bioquímicas y serológicas.'],
  'tb': [{'t': 'Medios y colonias características', 'h': ['Microorganismo', 'Medios', 'Qué se ve'], 'rows': [
      ['S. aureus', 'TSB → Vogel-Johnson o Baird Parker (alimentos) → caldo cerebro-corazón → coagulasa', 'Colonias negras (telurito); halo amarillo por manitol (VJ) o halo de lecitinasa (BP)'],
      ['P. aeruginosa', 'TSB → cetrimide → King A y B, oxidasa, nitrato a 42 °C', 'Pigmento verde, fluorescencia UV, oxidasa +'],
      ['Coliformes', 'Caldo lactosado verde brillante bilis (37 y 44 °C) → VRB o EMB', 'Gas en campanita; colonias rojas con halo (VRB) o brillo metálico (E. coli en EMB)'],
      ['Salmonella', 'Caldo lactosado (alimentos) o TSB → tetrationato / Rappaport → verde brillante y sulfito de bismuto → TSI, lisina, urea', 'Colonias rosas con halo rojo (VB); negras con brillo metálico (SB); TSI K/A con SH₂'],
      ['Clostridios sulfito reductores', 'Tioglicolato con shock térmico → SPS', 'Colonias negras (sulfuro de hierro)'],
      ['Hongos y levaduras', 'Agar Sabouraud dextrosado 25 °C, 5-7 días', 'pH ácido o antibióticos inhiben bacterias'],
  ]}]},
]
for via, fichas in fichas_by.items():
    teoria.append({'t': 'Fichas · ' + via, 'tit': f'{via}: {len(fichas)} enfermedades', 'fichas': fichas})

out = {'key': M, 'items': items, 'teoria': teoria, 'exams': [], 'lessons': {}}
json.dump(out, open(OUT, 'w'), ensure_ascii=False, separators=(',', ':'))
from collections import Counter
print(len(items), Counter(q['k'] for q in items), Counter(q['t'] for q in items))
