# Farmacotecnia III (5.º año) — materia nueva. Teoría con palabras propias a partir de
# «RESUMEN TECNIA III» (Aracama), «RESUMEN 1° PARCIAL TECNIA 3», «resumen 2 parcial» y las clases FIII 1-16
# (carpeta 35.Farmacotecnia III). No hay exámenes legibles: las preguntas son de práctica.
import json
K = 'ftec3'
T = {
 'pol': 'Polvos, molienda y mezclado',
 'ff': 'Formas farmacéuticas a partir de polvos',
 'exc': 'Excipientes',
 'comp': 'Compresión y comprimidos',
 'ctrl': 'Controles de comprimidos',
 'rec': 'Recubrimiento',
 'lib': 'Liberación modificada (repetida, prolongada, sostenida y programada)',
 'par': 'Parches transdérmicos',
 'aer': 'Aerosoles',
 'nano': 'Liposomas y nanopartículas',
}
teoria = [
 {'t': T['pol'], 'tit': 'Polvos: tamaño de partícula, polimorfismo, densidad, molienda y mezclado', 'tb': [], 'p': [
  'Un polvo es un sólido dividido en partículas, en farmacia entre 1 y 1000 µm (por debajo de unos 100 µm se habla de tamaño coloidal). Puede fluir y mezclarse con otros polvos, siempre que los tamaños sean parecidos.',
  'Para lograr una mezcla homogénea (igual concentración de cada componente en todo el volumen, y que se mantenga en el tiempo) importan: el tamaño de partícula (más chico disuelve y se absorbe mejor, pero aumenta las cargas superficiales y la adherencia entre partículas; a veces se aprovecha para retrasar la liberación, como el metronidazol adsorbido en arcilla para que actúe en el intestino); el polimorfismo (las formas menos estables o amorfas disuelven más rápido; con el tiempo pasan a formas más estables y menos solubles; el estearato de magnesio laminar puede volverse espicular y dejar de lubricar); la densidad, que es el mayor obstáculo para la homogeneidad; y las cargas de superficie (potencial z), que se controlan con dióxido de silicio coloidal.',
  'Molienda: reduce el tamaño de grano buscando partículas chicas e iguales. Molino de martillos para cristales, de cuchillas para material vegetal (cortezas), de bolas para afinar lo ya molido y coloidal para llegar a pocos micrones (pomadas oftálmicas). Después se tamiza o se mide el tamaño por difracción láser (Coulter).',
  'Mezclado: las mezcladoras planetarias giran sobre sí y en órbita (tipo batidora); las de volteo (doble cono, en V) usan la gravedad y son las adecuadas para polvos de distinta densidad, porque en una planetaria el más denso se va al fondo. Reglas: empezar por el componente de menor peso e ir sumando; respetar el tiempo óptimo, porque mezclar de más produce segregación; en drogas heroicas (digoxina, levotiroxina) se agrega un colorante en seco y la mezcla se considera homogénea cuando el color es parejo; agregar SiO₂ coloidal (0,5-1 %) para que la mezcla no se desarme por rozamiento al moverla.']},
 {'t': T['ff'], 'tit': 'Formas farmacéuticas que se construyen con polvos', 'tb': [], 'p': [
  'Polvos a granel (solo mezclados). De concentración determinada: el polvo vulnerario, de uso tópico sobre heridas superficiales para desinfectar y acelerar la cicatrización. No es estéril (los talcos traen esporulados), así que no se usa en heridas con sangrado profuso. Composición típica: óxido de zinc 10-25 % (cicatrizante), talco 1-2 %, SiO₂ 0,5-1 %, almidón y lactosa como diluyente hasta 100 %; puede llevar un antibiótico, corticoide o antimicótico al 1 %.',
  'De dosis determinada: papeles (porciones envueltas que se usan completas, por ejemplo colestiramina, una resina que no se puede comprimir), sellos (obleas de almidón que enmascaran el sabor; se conservan mal por la humedad) y cápsulas duras (gelatina al 20-30 % endurecida con formaldehído; las blandas contienen líquidos).',
  'Polvos pretratados. Granulado: la mezcla se humecta con un aglutinante (almidón 5 % en agua o PVP 10-15 % en alcohol), se fuerza por un tamiz, se seca dejando 2-5 % de humedad y se vuelve a tamizar en seco. Su objetivo es fijar la mezcla para que no se segregue; suele ser un paso previo al comprimido. Caramelos: polvo incluido en una masa de azúcar moldeada, de uso desleíble y acción local en las fauces. Píldoras: masa plástica de polvos con un adherente (extracto de genciana), en desuso. Comprimidos: mezcla de polvos comprimida en una unidad que contiene una dosis.']},
 {'t': T['exc'], 'tit': 'Excipientes de los comprimidos', 'tb': [], 'p': [
  'Un excipiente es una sustancia auxiliar sin actividad farmacológica que permite dar la forma farmacéutica. Debe ser inerte, compatible con el principio activo, estable y no perjudicar la biodisponibilidad.',
  'Diluyentes (dan peso, fluidez y compactibilidad): lactosa (monohidrato, anhidra o spray-dried, esta última con parte amorfa y mejor compresibilidad; incompatible con aminas primarias y secundarias por reacción de Maillard), celulosa microcristalina (Avicel, se deforma plásticamente y comprime muy bien; también es desintegrante), manitol y sorbitol (refrescantes, no cariogénicos, para masticables y sublinguales), almidones y fosfato de calcio (abrasivo, alcalino, incompatible con tetraciclinas).',
  'Aglutinantes o ligantes: PVP, hidroxipropilcelulosa, almidón en pasta, gelatina. Desintegrantes: almidón, almidón pregelatinizado y los superdesintegrantes croscarmelosa sódica, crospovidona y glicolato sódico de almidón (actúan por capilaridad e hinchamiento, a bajas concentraciones).',
  'Lubricantes: deslizantes (SiO₂ coloidal, talco) que mejoran el flujo; antiadherentes; y antifricción, sobre todo el estearato de magnesio (0,25-1 %, nunca más: es hidrófobo, recubre los gránulos y retrasa la disgregación y la disolución, más cuanto más se mezcla). Otros: colorantes (lacas alumínicas, óxidos de hierro), edulcorantes, surfactantes (lauril sulfato de sodio) y polímeros de cubierta o de matriz (HPMC, acrilatos). Los co-procesados combinan dos excipientes en la misma partícula para mejorar su desempeño.']},
 {'t': T['comp'], 'tit': 'Compresión: métodos y máquinas', 'tb': [], 'p': [
  'Un comprimido se forma porque las partículas quedan unidas bajo presión: por el sistema cristalino (cristales que se deforman y unen), por fibras y polímeros que se entrecruzan (celulosa microcristalina), por adhesivos (granulados con PVP), por sinterizado (fusión superficial por el calor de fricción; problema con drogas de bajo punto de fusión como el ibuprofeno) o por fuerzas de Van der Waals (betalactámicos).',
  'Compresión directa: mezclar y comprimir sin otro paso. Requiere excipientes de compresión directa (celulosa microcristalina, lactosa spray-dried), un superdesintegrante, SiO₂ y estearato de magnesio.',
  'Granulación por vía húmeda, para activos que no comprimen bien: 1) mezclar activo, diluyente, deslizante y el 80 % del desintegrante; 2) humectar con el aglutinante (PVP 15 % en alcohol); 3) granular por tamiz; 4) secar a 40-60 °C dejando 5-10 % de humedad; 5) ajustar el granulado por tamiz en seco; 6) agregar el 20 % restante de desintegrante (extragranular, acelera la liberación) y el estearato de magnesio; 7) comprimir. No sirve para drogas sensibles a la humedad.',
  'Granulación por vía seca, para activos sensibles a la humedad o al calor (betalactámicos): se precomprime la mezcla en pastillones (o se lamina entre rodillos), se muelen y el granulado seco con lubricante se comprime.',
  'Máquinas: excéntricas (uno o dos juegos de matriz y punzón, mayor presión, para pruebas piloto) y rotativas (16 o múltiplos de 16 juegos, uso industrial continuo). Durante la compresión hay deformación elástica y plástica; si se supera la presión crítica el comprimido se rompe en capas (decapado o capping).']},
 {'t': T['ctrl'], 'tit': 'Ensayos de control de comprimidos', 'tb': [], 'p': [
  'Organolépticos: forma y distribución del color. Fisicoquímicos: uniformidad de peso y uniformidad de contenido (dosis). Si el peso es uniforme pero la dosis no, el problema está en el mezclado.',
  'Farmacotécnicos: dureza (fuerza de ruptura en un durómetro) y friabilidad (pérdida de peso por desgaste en el friabilómetro: (peso inicial − peso final)/peso inicial × 100; límite 1 %). Ambas se relacionan con la conservación y el manipuleo.',
  'Desintegración: en un desintegrador a ~37 °C con movimiento y medios que imitan el estómago e intestino; se mide cuánto tardan en desarmarse 6 comprimidos (la farmacopea tolera hasta unos 30-40 minutos en convencionales). Disolución: vasos termostatizados con paletas o canastillos y un medio que simula el fluido digestivo; se mide la droga disuelta (por espectrofotometría) y cada unidad debe alcanzar el valor Q especificado.']},
 {'t': T['rec'], 'tit': 'Recubrimiento: grageado con azúcar y cubiertas fílmicas', 'tb': [], 'p': [
  'Objetivos: proteger de la luz y la humedad, enmascarar sabor, separar dos activos incompatibles, hacer que se absorban en distintos tramos del tubo digestivo, dar gastrorresistencia o programar la liberación. Los núcleos a recubrir son biconvexos para que la cubierta se deslice mejor. Se trabaja en pailas o bombos.',
  'Grageado con azúcar (confitado), en 4 etapas: aislamiento (goma laca en alcohol, impide que el agua del jarabe llegue al núcleo), engrosamiento o subcubierta (jarabe caliente con gelatina, talco o dióxido de titanio, lacas alumínicas y conservantes, con polvos separadores talco-carbonato de calcio para que no se peguen), alisado (jarabe más diluido para emparejar) y lustre (cera disuelta en un solvente volátil). Permite incluir activo en la cubierta, pero es lento, artesanal y aumenta mucho el peso.',
  'Cubierta fílmica: capa delgada de polímeros (acrilatos tipo Eudragit, HPMC) con plastificante (PEG), opacificante (TiO₂) y lacas, aplicada por pulverización en paila perforada con aire de temperatura y humedad controladas. Es automatizable, reproducible y agrega poco peso. Según el polímero se disuelve a pH ácido, a pH básico (entérica, gastrorresistente) o no depende del pH.']},
 {'t': T['lib'], 'tit': 'Formas de liberación modificada por vía oral', 'tb': [], 'p': [
  'Acción repetida: dos dosis en una toma; un núcleo con cubierta gastrorresistente dentro de un comprimido externo convencional. Primero actúa la dosis externa y luego la del núcleo. Requiere que la droga se absorba igual en todo el tubo digestivo (ejemplo: propranolol de 12 a 24 horas).',
  'Acción prolongada o retardada: se prolonga la latencia; por ejemplo aspirina con cubierta entérica para que no dañe el estómago, o liberación más lenta para reducir efectos adversos.',
  'Acción sostenida: liberar la misma cantidad de droga por unidad de tiempo durante un período (cinética de orden cero). Se usan matrices: hidrofílica (HPMC, metilcelulosa, sin desintegrante: se hidrata, forma un gel y la droga sale por difusión a medida que entra agua), hidrofóbica o lipídica (ceras o ácidos grasos, la libera la erosión o las lipasas; poco predecible) e inerte o rígida (plástico poroso de acrilatos; el líquido entra por canales, disuelve la droga y sale; usada en hierro).',
  'Acción programada, bomba osmótica (OROS): núcleo con sustancias osmóticas (NaCl, KCl, azúcares) recubierto por una membrana semipermeable de acetato de celulosa con un orificio hecho con láser. El agua entra por la membrana y empuja la droga en solución por el orificio a velocidad constante, casi independiente del pH y la motilidad. Funciona bien con drogas medianamente solubles (nifedipina); para las poco solubles se usa el sistema push-pull (bicapa con un compartimiento osmótico que empuja); conviene tomarla con un vaso de agua y la cubierta vacía se elimina en las heces.']},
 {'t': T['par'], 'tit': 'Sistemas transdérmicos (parches)', 'tb': [], 'p': [
  'Depósito de principio activo que cede la droga por difusión a través de la piel intacta (no mucosas) en concentraciones terapéuticas durante un tiempo determinado. Pocas drogas atraviesan la piel solas: se necesita lipofilicidad adecuada, bajo peso molecular y potencia alta. La difusión aumenta con la superficie de contacto y la concentración en el depósito; se agregan promotores de la absorción (limoneno, borneol, alcohol). El parche deja de funcionar cuando se igualan las concentraciones.',
  'Estructura común: capa externa impermeable (respaldo), depósito, adhesivo hipoalergénico y lámina protectora que se retira antes de usar; se envasan en sobres de aluminio. Tipos: monolítico o matricial (la droga dispersa en una matriz polimérica rígida; ejemplo nitroglicerina), de membrana o reservorio (la droga en un gel dentro de una bolsita con una membrana que controla la velocidad; ejemplos progesterona y nicotina) y droga en adhesivo (el propio adhesivo es el depósito; diclofenac, piroxicam, fentanilo). Problema: drogas muy lipofílicas como el fentanilo forman depósito en la grasa subcutánea y prolongan el efecto al retirar el parche.']},
 {'t': T['aer'], 'tit': 'Aerosoles', 'tb': [], 'p': [
  'No son una forma farmacéutica en sí, sino una tecnología para administrar un fluido (solución, suspensión o emulsión) dividiéndolo en gotas y distribuyéndolo en una superficie o volumen conocidos. Aumentan el rendimiento de una aplicación tópica o permiten dosificar por vía inhalatoria.',
  'Partes: concentrado (la forma farmacéutica propiamente dicha), propelente y envase. Propelentes: gases comprimidos (N₂, CO₂; la presión baja a medida que se usa) o gases licuados (butano-propano, hidrofluoroalcanos; mientras quede líquido la presión es constante). Deben ser inertes con el concentrado.',
  'Envase: recipiente resistente a la presión (aluminio de una pieza, el más usado en farmacia; hojalata, sensible a la oxidación; vidrio recubierto o plástico solo para presiones bajas), con barniz interno epoxi. La válvula define la dirección, el tamaño de gota, la dispersión y la presión de salida: continua o dosificadora (con una precámara que libera una dosis fija por pulsación, como los inhaladores). Controles: patrón de pulverización, dosis por pulsación, hermeticidad y prueba de retrollama en los propelentes inflamables.']},
 {'t': T['nano'], 'tit': 'Formas de acción dirigida: liposomas y nanopartículas', 'tb': [], 'p': [
  'Buscan que el principio activo llegue sobre todo al sitio donde tiene que actuar, para bajar la dosis total y los efectos adversos.',
  'Liposomas: vesículas de fosfolípidos (bicapa, como la membrana celular) de tamaño uniforme, de 70 a 400 nm, unilamelares o multilamelares. Los activos hidrosolubles van en el núcleo acuoso y los lipofílicos en la bicapa. Entregan su contenido por fusión con la membrana o por fagocitosis; se les pueden unir marcadores (anticuerpos, ligandos) para dirigirlos, o PEG para que el sistema reticuloendotelial no los capte (liposomas furtivos). Se preparan emulsionando fosfolípidos con el activo y seleccionando el tamaño (centrifugación, extrusión). Ejemplos: anfotericina B liposomal (menos nefrotóxica), doxorrubicina y vincristina. Su principal problema es la inestabilidad: coalescencia y crecimiento de tamaño con el tiempo.',
  'Nanopartículas: sistemas de 10 a 1000 nm (nanoesferas matriciales, nanocápsulas, micelas poliméricas, dendrímeros) que pueden mejorar la solubilidad y la biodisponibilidad, proteger péptidos y ácidos nucleicos de la degradación y dirigir la droga hacia tejidos específicos (por ejemplo, la mayor permeabilidad de los vasos tumorales). Sus riesgos toxicológicos todavía se están estudiando.']},
]
SR1 = 'Pregunta de práctica armada con los resúmenes de Farmacotecnia III del Drive (Aracama y 1.er parcial)'
SR2 = 'Pregunta de práctica armada con el resumen del 2.º parcial y las clases FIII del Drive'
SRX = 'Pregunta de práctica armada con la clase «FIII Clase 7 Excipientes»'
OJ = 'No salió de un examen: es una pregunta de práctica que armó Claude con el material de la cátedra.'
items = []
def it(k, t, q, src, **kw):
    x = {'id': f'ft3-{len(items)+1:03d}', 'm': K, 'k': k, 't': T[t], 'q': q, 'src': src, 'ojo': OJ}
    x.update(kw); x['t0'] = x['t']; items.append(x)

it('mc', 'pol', '¿Cuál es el factor que más dificulta lograr una mezcla homogénea de polvos?', SR1,
   o=['La diferencia de densidad entre los polvos', 'El color de los polvos', 'El uso de dióxido de silicio coloidal', 'El orden en que se pesan'], c=0, a='La diferencia de densidad',
   w='Con densidades distintas el polvo más pesado tiende a ir al fondo (segregación). Por eso se eligen mezcladoras de volteo y se controla el tiempo de mezclado.')
it('ms', 'pol', 'Señalá las reglas correctas para preparar una mezcla homogénea de polvos:', SR1,
   o=['Empezar por el componente de menor peso e ir agregando los de mayor peso', 'Mezclar el mayor tiempo posible: cuanto más, mejor', 'Agregar un colorante en seco cuando la droga está en muy baja proporción', 'Agregar SiO₂ coloidal para evitar que la mezcla se segregue al moverla', 'Usar mezcladora planetaria cuando las densidades son muy distintas'],
   c=[0, 2, 3], a='Empezar por el de menor peso, colorante testigo y SiO₂ coloidal',
   w='Toda mezcla tiene un tiempo óptimo: pasarlo produce segregación. Con densidades distintas conviene la mezcladora de volteo (doble cono o V).')
it('mc', 'pol', '¿Qué molino se usa típicamente para material vegetal como cortezas?', SR1,
   o=['De cuchillas', 'De martillos', 'De bolas', 'Coloidal'], c=0, a='De cuchillas', w='Martillos para cristales, bolas para afinar polvos ya molidos y coloidal para llegar a pocos micrones (pomadas oftálmicas).')
it('vf', 'pol', '«Las formas cristalinas más estables de un polimorfo son las que se disuelven más rápido.»', SR1,
   c=False, a='Falso', w='Las formas menos estables (metaestables o amorfas) tienen más energía y se disuelven más rápido. Con el tiempo pueden pasar a la forma estable y la disolución empeora.')
it('open', 'pol', '¿Cómo se verifica en la práctica que una mezcla de polvos con una droga heroica (por ejemplo, digoxina) es homogénea?', SR1,
   a='Se agrega un colorante en seco en muy baja proporción (menor que la de la droga) y se mezcla hasta que el color queda parejo en toda la masa. Si el componente de menor proporción está bien distribuido, se infiere que los demás también lo están. Luego se confirma con el ensayo de uniformidad de contenido.')
it('ms', 'ff', 'Sobre el polvo vulnerario, señalá lo correcto:', SR1,
   o=['Se usa sobre heridas superficiales para desinfectar y acelerar la cicatrización', 'Es estéril, así que sirve en heridas con sangrado profuso', 'Lleva óxido de zinc como cicatrizante', 'Puede incorporar un antibiótico, corticoide o antimicótico al 1 %', 'Se administra por vía oral'],
   c=[0, 2, 3], a='Uso tópico en heridas superficiales, óxido de zinc y posible activo al 1 %',
   w='No es estéril (el talco puede traer esporulados), por eso no se usa en heridas con sangrado abundante.')
it('mc', 'ff', '¿Cuál es el objetivo principal de granular una mezcla de polvos?', SR1,
   o=['Fijar la mezcla para que no se segregue y mejorar su flujo y compresión', 'Esterilizar la mezcla', 'Aumentar la velocidad de disolución en la boca', 'Eliminar el principio activo que no se mezcló'], c=0,
   a='Fijar la mezcla', w='Los gránulos contienen todos los componentes unidos por el aglutinante: la proporción se mantiene, fluyen mejor y se comprimen mejor.')
it('mc', 'ff', '¿Por qué un granulado no se seca hasta sequedad total?', SR1,
   o=['Porque se necesita conservar un poco de humedad para mantener la adhesión de las partículas', 'Porque el alcohol no se evapora', 'Porque el calor destruiría siempre el principio activo', 'Para que el granulado se disgregue en el secador'], c=0,
   a='Para mantener la adhesión', w='Se deja una humedad residual (en el material de la cátedra, 2-10 %) para que el gránulo no se desarme y se comprima bien.')
it('mc', 'ff', '¿Qué forma farmacéutica se usa para administrar colestiramina, una resina que no puede comprimirse?', SR1,
   o=['Papeles (sobres con polvo a dosis determinada)', 'Comprimidos recubiertos', 'Parches', 'Supositorios'], c=0, a='Papeles', w='Son porciones de polvo envueltas que se usan completas.')
it('ms', 'exc', 'Señalá los superdesintegrantes:', SRX,
   o=['Croscarmelosa sódica', 'Crospovidona', 'Glicolato sódico de almidón', 'Estearato de magnesio', 'Polivinilpirrolidona'], c=[0, 1, 2], a='Croscarmelosa, crospovidona y glicolato sódico de almidón',
   w='Actúan por capilaridad e hinchamiento a concentraciones bajas (2-5 %). El estearato de magnesio es lubricante y la PVP, aglutinante.')
it('mc', 'exc', '¿Por qué el estearato de magnesio no debe superar ~1 % ni mezclarse demasiado tiempo?', SRX,
   o=['Porque es hidrófobo, recubre las partículas y retrasa la disgregación y la disolución', 'Porque es tóxico', 'Porque aumenta demasiado la dureza al humedecerse', 'Porque reacciona con la lactosa'], c=0, a='Es hidrófobo y retrasa la disgregación',
   w='Forma una película sobre gránulos y superficie del comprimido; también puede bajar la dureza.')
it('vf', 'exc', '«La lactosa es incompatible con drogas que tienen aminas primarias o secundarias.»', SRX,
   c=True, a='Verdadero', w='Es un azúcar reductor: con aminas da la reacción de Maillard (pardeamiento y degradación).')
it('mc', 'exc', '¿Qué excipiente es un diluyente que se deforma plásticamente, permite la compresión directa y además ayuda a la desintegración?', SRX,
   o=['Celulosa microcristalina', 'Estearato de magnesio', 'Talco', 'Lauril sulfato de sodio'], c=0, a='Celulosa microcristalina',
   w='Avicel forma uniones por puente de hidrógeno al comprimirse y por capilaridad favorece la entrada de agua.')
it('open', 'exc', 'Nombrá las funciones de los excipientes de un comprimido y un ejemplo de cada una.', SRX,
   a='Diluyente (lactosa, celulosa microcristalina, manitol): da volumen y peso. Aglutinante (PVP, almidón en pasta, HPC): une las partículas. Desintegrante (almidón, croscarmelosa): hace que el comprimido se desarme. Lubricantes: deslizante (SiO₂ coloidal, talco), antiadherente y antifricción (estearato de magnesio). Otros: colorantes (lacas alumínicas), edulcorantes, surfactantes (lauril sulfato) y polímeros de cubierta (HPMC, acrilatos).')
it('ms', 'comp', 'Sobre la granulación por vía húmeda, señalá lo correcto:', SR1,
   o=['Se usa para activos que no se pueden comprimir en forma directa', 'Es la vía de elección para betalactámicos', 'Una parte del desintegrante se agrega dentro del granulado y otra afuera', 'El estearato de magnesio se agrega al final, antes de comprimir', 'Se seca hasta humedad cero'],
   c=[0, 2, 3], a='Activos que no comprimen directo; desintegrante intra y extragranular; lubricante al final',
   w='Los betalactámicos son sensibles a la humedad: van por vía seca. El secado deja humedad residual.')
it('mc', 'comp', '¿Qué método de compresión es de elección para activos sensibles a la humedad, como los betalactámicos?', SR1,
   o=['Granulación por vía seca (precompresión o compactación con rodillos)', 'Granulación por vía húmeda con agua', 'Granulación con PVP en alcohol', 'Ninguno: no pueden comprimirse'], c=0, a='Vía seca',
   w='Se precomprime en pastillones o se lamina con rodillos, se muele y se comprime.')
it('mc', 'comp', 'El decapado (capping) de un comprimido se debe principalmente a:', SR1,
   o=['Exceso de presión por encima de la presión crítica de la mezcla', 'Falta de colorante', 'Exceso de desintegrante', 'Uso de lactosa anhidra'], c=0, a='Exceso de presión',
   w='El comprimido se separa en capas. Toda mezcla tiene una fuerza de compresión ideal; también influyen el aire atrapado y la recuperación elástica.')
it('mc', 'comp', 'Diferencia entre máquinas de comprimir excéntricas y rotativas:', SR1,
   o=['Las excéntricas tienen 1-2 juegos de punzones y se usan en pruebas piloto; las rotativas tienen muchos juegos y se usan en producción', 'Las rotativas son manuales', 'Las excéntricas producen más comprimidos por hora', 'No hay diferencias'], c=0, a='Excéntricas para piloto, rotativas para producción')
it('ms', 'comp', 'Mecanismos por los que las partículas quedan unidas en un comprimido:', SR1,
   o=['Entrecruzamiento de fibras y polímeros', 'Adhesivos o aglutinantes', 'Sinterizado (fusión superficial por el calor de fricción)', 'Fuerzas de Van der Waals', 'Evaporación del principio activo'], c=[0, 1, 2, 3], a='Fibras, adhesivos, sinterizado y Van der Waals')
it('mc', 'ctrl', 'Un lote de comprimidos cumple uniformidad de peso pero no uniformidad de contenido. ¿Dónde está el problema más probable?', SR1,
   o=['En el mezclado', 'En la compresión', 'En el envase', 'En el ensayo de friabilidad'], c=0, a='En el mezclado',
   w='Si todos pesan lo mismo pero la dosis varía, la droga no quedó distribuida de forma pareja en la mezcla.')
it('prob', 'ctrl', 'En un ensayo de friabilidad, 20 comprimidos pesan 6,520 g antes y 6,471 g después. ¿Cumplen con el límite del 1 %?', SR1,
   a='Friabilidad = 0,75 %: cumplen',
   s=[{'t': 'Pérdida de peso', 'e': '6,520 − 6,471', 'r': '0,049 g'}, {'t': 'Porcentaje', 'f': '(Pi − Pf)/Pi × 100', 'e': '0,049/6,520 × 100', 'r': '0,75 % < 1 %'}])
it('ms', 'ctrl', 'Señalá los ensayos farmacotécnicos o de biodisponibilidad de los comprimidos:', SR1,
   o=['Dureza', 'Friabilidad', 'Desintegración', 'Disolución', 'Distribución del color'], c=[0, 1, 2, 3], a='Dureza, friabilidad, desintegración y disolución',
   w='La distribución del color es un control organoléptico.')
it('ms', 'rec', 'Objetivos del recubrimiento de comprimidos:', SR1,
   o=['Proteger de la luz y la humedad', 'Separar dos principios activos incompatibles', 'Lograr gastrorresistencia o liberación en un tramo del intestino', 'Enmascarar sabores', 'Aumentar siempre la velocidad de disolución'], c=[0, 1, 2, 3], a='Todas menos aumentar siempre la disolución')
it('open', 'rec', 'Describí las etapas del grageado con azúcar.', SR1,
   a='1) Aislamiento: goma laca en alcohol para que el agua del jarabe no llegue al núcleo. 2) Engrosamiento (subcubierta): jarabe caliente con gelatina, talco o TiO₂, colorante y conservantes, con polvos separadores para que no se peguen, hasta lograr el peso deseado. 3) Alisado: jarabe más diluido para que todas queden parejas. 4) Lustre o pulido: cera en un solvente volátil.')
it('ms', 'rec', 'Ventajas de la cubierta fílmica frente al grageado con azúcar:', SR1,
   o=['Se puede automatizar y es reproducible', 'Agrega poco peso', 'Permite cubiertas entéricas con acrilatos dependientes del pH', 'Permite incluir principio activo en grandes cantidades en la cubierta', 'Es más lenta'], c=[0, 1, 2], a='Automatizable, poco peso, permite cubiertas entéricas',
   w='Incluir activo en la cubierta es una ventaja del grageado con azúcar.')
it('mc', 'rec', '¿Qué función cumple el PEG en una cubierta fílmica?', SR2,
   o=['Plastificante: mejora la flexibilidad y el poder cubritivo del film', 'Opacificante', 'Colorante', 'Desintegrante'], c=0, a='Plastificante', w='El opacificante es el TiO₂ y los colorantes, las lacas alumínicas.')
it('mc', 'lib', '¿Qué se busca con una forma de acción sostenida?', SR2,
   o=['Liberar la misma cantidad de droga por unidad de tiempo (cinética de orden cero)', 'Dar dos dosis separadas en una sola toma', 'Solo retrasar el comienzo del efecto', 'Dirigir la droga a un tejido'], c=0, a='Liberación de orden cero',
   w='Dos dosis en una toma es acción repetida; retrasar el comienzo es acción retardada; dirigir a un tejido es acción dirigida.')
it('ms', 'lib', 'Sobre las matrices de liberación sostenida, señalá lo correcto:', SR2,
   o=['La matriz hidrofílica (HPMC) se hidrata y forma un gel por el que difunde la droga', 'La matriz lleva desintegrante para que se desarme rápido', 'La matriz rígida de acrilatos libera la droga por canales y no se desarma', 'La matriz lipídica depende de la erosión o de las lipasas', 'Todas las matrices se disuelven en el estómago en minutos'],
   c=[0, 2, 3], a='Hidrofílica forma gel; la rígida libera por canales; la lipídica depende de erosión o lipasas')
it('open', 'lib', 'Explicá cómo funciona una bomba osmótica oral (OROS) y qué ventaja tiene.', SR2,
   a='Es un núcleo con la droga y agentes osmóticos (NaCl, KCl, azúcares) recubierto por una membrana semipermeable de acetato de celulosa con un orificio hecho con láser. El agua del tubo digestivo entra por la membrana y genera presión osmótica que expulsa la solución de droga por el orificio a velocidad constante (orden cero). Ventaja: la liberación no depende del pH, la motilidad ni el estado del paciente. Funciona mejor con drogas medianamente solubles (nifedipina); para las poco solubles se usa el sistema push-pull bicapa.')
it('mc', 'lib', 'El comprimido de acción repetida consiste en:', SR2,
   o=['Un núcleo con cubierta gastrorresistente dentro de un comprimido externo convencional: dos dosis en una toma', 'Una matriz hidrofílica', 'Una bomba osmótica', 'Un comprimido efervescente'], c=0, a='Núcleo gastrorresistente dentro de un comprimido convencional',
   w='Requiere que la droga se absorba con eficacia similar en todo el tubo digestivo.')
it('ms', 'par', 'Sobre los parches transdérmicos, señalá lo correcto:', SR2,
   o=['Se aplican sobre piel intacta, no en mucosas', 'Cualquier droga puede usarse en un parche', 'La difusión depende de la superficie, la concentración en el depósito y la lipofilicidad', 'Se agregan promotores como limoneno o alcohol', 'Liberan la droga por bomba osmótica'], c=[0, 2, 3], a='Piel intacta; superficie, concentración y lipofilicidad; promotores',
   w='Muy pocas drogas atraviesan la piel: deben ser potentes, de bajo peso molecular y con lipofilicidad adecuada.')
it('open', 'par', 'Compará los tres tipos de parche según cómo se construye el depósito y dá un ejemplo de cada uno.', SR2,
   a='Monolítico o matricial: la droga dispersa en una matriz polimérica (rígida), que controla la difusión; ejemplo nitroglicerina. De membrana o reservorio: la droga en un gel dentro de una bolsita con una membrana que regula la velocidad; ejemplos nicotina y progesterona. Droga en adhesivo: el propio adhesivo contiene la droga; ejemplos diclofenac, piroxicam y fentanilo. Todos tienen respaldo impermeable, adhesivo y lámina protectora, y se envasan en sobres de aluminio.')
it('mc', 'par', '¿Por qué hay que tener cuidado con los parches de fentanilo aun después de retirarlos?', SR2,
   o=['Porque, por ser muy lipofílico, forma depósito en la grasa subcutánea y el efecto se prolonga', 'Porque el parche sigue liberando aire', 'Porque el fentanilo no atraviesa la piel', 'Porque el adhesivo es tóxico'], c=0, a='Forma depósito en la grasa subcutánea')
it('ms', 'aer', 'Sobre los aerosoles, señalá lo correcto:', SR2,
   o=['Son una tecnología para administrar una forma farmacéutica fluida, no una forma farmacéutica en sí', 'Constan de concentrado, propelente y envase con válvula', 'Con gas comprimido la presión baja a medida que se usa', 'Con gas licuado la presión se mantiene mientras quede líquido', 'El envase de plástico es el más usado para alta presión'], c=[0, 1, 2, 3], a='Todas menos la del plástico',
   w='Para presiones altas se usa aluminio; el plástico solo resiste presiones bajas.')
it('mc', 'aer', '¿Qué parte del aerosol determina la dirección, el tamaño de gota y la dosis por pulsación?', SR2,
   o=['La válvula', 'El propelente', 'El concentrado', 'El barniz interno'], c=0, a='La válvula', w='Las válvulas dosificadoras tienen una precámara que libera un volumen fijo por pulsación.')
it('mc', 'aer', '¿Qué control de calidad es obligatorio en aerosoles con propelentes inflamables (butano-propano)?', SR2,
   o=['La prueba de retrollama', 'La friabilidad', 'La desintegración', 'La uniformidad de peso de comprimidos'], c=0, a='Prueba de retrollama', w='Al encender el chorro y dejar de accionar la válvula, la llama debe apagarse y no volver hacia el envase.')
it('ms', 'nano', 'Sobre los liposomas, señalá lo correcto:', SR2,
   o=['Son vesículas de fosfolípidos en bicapa, similares a la membrana celular', 'Pueden ser unilamelares o multilamelares', 'Un problema es la coalescencia: con el tiempo aumentan de tamaño', 'La anfotericina B liposomal es menos nefrotóxica', 'Son de tamaño milimétrico'], c=[0, 1, 2, 3], a='Todas menos el tamaño milimétrico',
   w='Miden decenas a cientos de nanómetros.')
it('open', 'nano', '¿Qué ventajas buscan las formas de acción dirigida como liposomas y nanopartículas?', SR2,
   a='Concentrar la droga en el tejido o célula blanco (con ligandos, anticuerpos o aprovechando la permeabilidad de los vasos tumorales), bajar la dosis total y los efectos adversos, proteger activos frágiles (péptidos, ácidos nucleicos) de la degradación, mejorar la solubilidad y la biodisponibilidad y prolongar la circulación (por ejemplo, liposomas recubiertos con PEG que evaden el sistema reticuloendotelial).')

data = {'key': K, 'items': items, 'teoria': teoria, 'exams': [], 'lessons': {}}
json.dump(data, open(f'site/data/{K}.json', 'w'), ensure_ascii=False)
b = json.load(open('site/bank.json'))
b['materias'] = [m for m in b['materias'] if m['key'] != K]
b['materias'].append({'key': K, 'nombre': 'Farmacotecnia III', 'corto': 'Farmacotecnia III', 'color': '#00838f', 'n': len(items), 'anio': 5, 'nplan': 35, 'nt': len(teoria)})
for x in b['plan']:
    if x['n'] == 35: x['key'] = K
json.dump(b, open('site/bank.json', 'w'), ensure_ascii=False)
p = json.load(open('site/pref.json')); p['ft3'] = K; json.dump(p, open('site/pref.json', 'w'), ensure_ascii=False)
print(len(items), len(teoria))
