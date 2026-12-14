# Valoración (Valoración biológica de medicamentos) — materia nueva, no está en el plan de Farmacia.
# Fuente: carpeta «Valoracion» del Drive: «RESUMEN 2 PARCIAL VALORACION» (Aracama y Díaz Varela, 2017),
# «8.Resumen de los métodos de IDENTIFICACIÓN Y PUREZA», los ensayos de Farmacopea Argentina escaneados
# (esterilidad cap. 370, endotoxinas cap. 330, pirógenos cap. 340, toxicidad anormal cap. 360),
# «8.ANAFILAXIA CLASE» y el material de eritropoyetina y heparina.
import json
K = 'valora'
T = {
 'id': 'Identidad, caracterización y pureza',
 'cuant': 'Cuantificación de proteínas, lípidos y azúcares',
 'sep': 'Cromatografía y electroforesis',
 'est': 'Ensayo de esterilidad (FA cap. 370)',
 'lal': 'Endotoxinas bacterianas y ensayo LAL (FA cap. 330)',
 'piro': 'Ensayo de pirógenos en conejos (FA cap. 340)',
 'tox': 'Toxicidad anormal y estudios de toxicidad (FA cap. 360)',
 'ana': 'Histamina, sustancias vasodepresoras y anafilaxia',
 'epo': 'Valoración de potencia: eritropoyetina',
}
teoria = [
 {'t': T['id'], 'tit': 'Qué se controla en un producto biológico', 'tb': [], 'p': [
  'En un producto biológico se controlan tres cosas distintas que conviene no mezclar. Identidad o caracterización: comprobar que la molécula es la que decimos que es. Pureza: comprobar que no trae lo que no debería. Potencia o valoración: medir cuánta actividad biológica tiene, siempre contra un estándar de referencia.',
  'Las pruebas de identidad se dividen en inespecíficas, que buscan un conjunto de características propias de la molécula (reacciones de color, absorción UV), y específicas, que identifican a esa molécula y no a otra (mapeo peptídico, electroforesis capilar, inmunoensayos).',
  'Mapeo peptídico o huella peptídica: se digiere la proteína con una proteasa específica, en general tripsina, y los péptidos resultantes se resuelven por HPLC en fase reversa, electroforesis o espectrometría de masa. El patrón de picos se compara contra un estándar o contra bases de datos. Se usa para caracterizar materia prima, para controlar lote a lote, para verificar que un proceso extractivo no arrastra lo que no debe y para detectar envejecimiento del producto (por ejemplo, desaminaciones).',
  'Mapeo oligosacarídico: con enzimas se separa la parte glicosilada de la parte proteica y la fracción de oligosacáridos se resuelve por HPLC contra un patrón. Sirve para caracterizar glicoproteínas, como la heparina de bajo peso molecular o la eritropoyetina, y da información sobre la vida media. Ojo con la eritropoyetina: remover el ácido siálico le saca justamente lo que le da vida media y actividad.',
  'Degradación de Edman: secuenciación química que marca y elimina solo el residuo N-terminal con fenilisotiocianato (PITC), lo libera como derivado de feniltiohidantoína y lo identifica por HPLC, dejando intactos los demás enlaces peptídicos. Repitiendo el ciclo se lee la secuencia aminoácido por aminoácido.',
  'Las impurezas se clasifican en relacionadas con el proceso (restos de la célula huésped, medio de cultivo, columnas) y relacionadas con el producto (agregados, formas degradadas, variantes). Para impurezas proteicas se usan electroforesis, SDS-PAGE, isoelectroenfoque, electroforesis bidimensional, mapeo peptídico, ELISA, cromatografía de exclusión molecular y fase reversa. Para impurezas no proteicas, HPLC, LAL y pirógenos. Para impurezas inespecíficas, los ensayos de inocuidad y de anafilaxia, más aspecto, pH, humedad residual y contenido.']},
 {'t': T['cuant'], 'tit': 'Métodos colorimétricos y de cuantificación', 'tb': [], 'p': [
  'Azúcares. Glucosa oxidasa: oxida la glucosa a D-gluconolactona y peróxido de hidrógeno; acoplada a peroxidasa permite leer color en espectrofotómetro, y es la base de las tiras reactivas de glucosa en orina y de los glucómetros. Fehling y Benedict: reacción redox donde el grupo aldehído del azúcar reductor reduce el Cu²⁺ a Cu⁺ y precipita óxido cuproso rojo ladrillo; no es específica (dan positivo fenoles, aminofenoles y ácido úrico). Molisch: el ácido sulfúrico deshidrata el azúcar a furfural, que se condensa con un fenol (α-naftol) y da un anillo violeta rojizo.',
  'Proteínas. Absorción a 280 nm: aprovecha el triptófano y la tirosina; es rápida y no la interfiere el sulfato de amonio, pero los ácidos nucleicos también absorben ahí y la muestra debe ser clara. Biuret: el ion cobre en medio alcalino reacciona con los enlaces peptídicos y da color azul-violeta proporcional al número de enlaces; es el método más simple, específico de enlace peptídico, pero poco sensible (necesita 2 a 4 mg de proteína). Lowry: Folin-Ciocalteu sobre el complejo de biuret; mucho más sensible, pero lo interfieren sacarosa, lípidos, buffer fosfato y azúcares reductores, y tarda más de una hora. Bradford: el azul brillante de Coomassie G-250 se une a la proteína y su máximo de absorción pasa de 465 a 595 nm; es rapidísimo (2 minutos) y muy sensible, no lo interfieren K⁺, Na⁺ ni Mg²⁺, pero sí los detergentes, y el color varía según la proteína.',
  'Nitrógeno total por Kjeldahl: digestión con ácido sulfúrico en ebullición, que destruye la materia orgánica y reduce el nitrógeno a amoníaco; después destilación alcalina y titulación. Es el método de referencia, pero cuenta todo el nitrógeno, también el no proteico.',
  'Lípidos. Soxhlet: extracción semicontinua con solvente orgánico y pesada del extracto. Chabrol-Charonnat: mide lípidos insaturados y colesterol. Rodamina 6G: reacción del colorante con los ácidos grasos.']},
 {'t': T['sep'], 'tit': 'Cómo se separa y se resuelve una mezcla', 'tb': [], 'p': [
  'Cromatografía en columna: separa los solutos por su velocidad de desplazamiento al ser arrastrados por una fase móvil a través de la fase estacionaria. Intercambio iónico: la matriz tiene carga neta y retiene a las moléculas de carga opuesta; se eluye cambiando el pH o la fuerza iónica. Exclusión molecular o filtración en gel: esferas porosas donde las moléculas chicas entran en los poros y se retrasan, así que eluyen primero las de mayor peso molecular; sirve para estimar peso molecular contra patrones y para detectar dímeros y agregados. Afinidad: la matriz lleva un ligando por el que la proteína buscada tiene afinidad; se eluye modificando pH o fuerza iónica.',
  'Electroforesis capilar: migración de partículas cargadas en un capilar de sílice fundida de 25 a 100 µm de diámetro interno y 30 a 100 cm de largo, con voltajes de 10 a 30 kV. Ventajas: altísima resolución (10⁵ a 10⁶ platos teóricos), volumen de muestra de nanolitros, análisis rápido, se le pueden acoplar los detectores de HPLC y hasta espectrometría de masa. Los hidroxilos de la sílice se disocian y dan al capilar carga negativa, lo que genera el flujo electroosmótico.',
  'PAGE, electroforesis en gel de poliacrilamida. En condiciones no desnaturalizantes la proteína conserva su conformación, así que después se pueden hacer estudios de actividad enzimática o de unión. En condiciones desnaturalizantes (SDS, urea, β-mercaptoetanol o DTT) la proteína pierde su estructura: con SDS todos los complejos quedan con carga negativa y migran según el tamaño, de modo que la de menor peso molecular corre primero y se puede calcular el peso molecular.',
  'Variantes: Western blot, que transfiere las proteínas del gel a una membrana para revelarlas con anticuerpos; isoelectroenfoque, que separa por punto isoeléctrico y resuelve diferencias de hasta 0,01 unidades de pI; inmunoelectroforesis, que combina electroforesis en agarosa con inmunodifusión y da bandas de precipitación; y electroforesis bidimensional, que corre dos separaciones sucesivas con criterios distintos, en general isoelectroenfoque y después SDS-PAGE, y es la de máxima resolución.']},
 {'t': T['est'], 'tit': 'Ensayo de esterilidad: Farmacopea Argentina capítulo 370', 'tb': [], 'p': [
  'Objetivo: verificar la ausencia de contaminación por microorganismos en productos esterilizados o preparados asépticamente. Un resultado conforme no prueba que todo el lote sea estéril: la condición de estéril se asegura con la validación del proceso de esterilización, no con este ensayo.',
  'Condiciones: el área de trabajo no debe estar expuesta a luz ultravioleta directa ni a agentes esterilizantes durante el ensayo, y hay que hacer monitoreo microbiológico del área mientras se trabaja.',
  'Antes del ensayo hay que hacer el ensayo de validación, que demuestra que el producto no tiene actividad bacteriostática ni fungistática (es decir, que no va a inhibir el crecimiento y dar un falso negativo). Se repite cada vez que cambia una condición del ensayo o la composición del producto.',
  'Método: salvo que la monografía diga otra cosa, se usa filtración por membrana, con poro no mayor a 0,45 µm. La muestra se filtra, la membrana se lava y se incuba en medios de cultivo adecuados durante 14 días. Si aparece turbidez en algún medio, hay desarrollo.',
  'Interpretación: sin desarrollo, cumple. Con desarrollo, no cumple, salvo que el ensayo pueda invalidarse, y solo se invalida por falla en el monitoreo ambiental, falla de técnica, desarrollo en los controles negativos o cuando la identificación del contaminante revela que el problema fue del material o de la técnica. Si se declara inválido, se repite con el mismo número de unidades: si en la repetición no hay desarrollo, cumple; si lo hay, no cumple.']},
 {'t': T['lal'], 'tit': 'Endotoxinas bacterianas y LAL: Farmacopea Argentina capítulo 330', 'tb': [], 'p': [
  'El reactivo LAL es un extracto acuoso de los amebocitos de la hemolinfa del cangrejo herradura americano (Limulus polyphemus): una cascada de serinoproteasas que, frente a endotoxina, termina formando un gel. Las endotoxinas son el lipopolisacárido de la membrana externa de las bacterias gram negativas, resisten la esterilización y son el pirógeno más frecuente.',
  'Ventaja frente al ensayo en conejos: es mucho más sensible, usa menos tiempo y menos muestra y permite cuantificar. Desventaja: solo detecta endotoxinas, mientras que el conejo detecta cualquier sustancia pirógena, incluidos hongos, virus y esteroides.',
  'λ (lambda) es la sensibilidad declarada del lote de reactivo, en UE/mL: la menor concentración de endotoxina capaz de formar un gel firme en las condiciones del ensayo (valores típicos: 0,03, 0,06 o 0,12 UE/mL).',
  'Confirmación de la sensibilidad del lote: se siembran por cuadruplicado (dos series por duplicado) las diluciones 2λ, 1λ, 0,5λ y 0,25λ de endotoxina de referencia, más controles negativos con agua LAL; se agregan 100 µL de reactivo a cada tubo y se incuba a 37 ± 1 °C durante 60 ± 2 minutos, en un lugar sin vibraciones. Positivo es un gel firme que se mantiene al invertir el tubo 180°; cualquier otra cosa, incluido un gel viscoso que se cae, es negativo. El punto final es la última dilución positiva de cada serie; se calcula la media geométrica de los puntos finales y el ensayo es válido si los controles con agua dan negativo y si esa media está entre 0,5λ y 2λ.',
  'Máxima dilución válida (MDV): la mayor dilución de la muestra en la que todavía se puede determinar el límite de endotoxina. Se calcula como MDV = (Le × C) / λ, donde Le es el límite de endotoxinas de farmacopea para ese producto y C la concentración del principio activo en la solución a ensayar.',
  'Ensayo de inhibición o intensificación: valida el método para un producto nuevo o cuando cambia la formulación, y sirve para elegir una dilución de trabajo donde la matriz no interfiera. Para que el ensayo sea válido hacen falta la sensibilidad confirmada, el control negativo con agua LAL negativo y el control positivo (muestra contaminada) positivo.',
  'Variantes del método: gelificación (la clásica, semicuantitativa, equipamiento sencillo y menos susceptible a inhibición), turbidimétrica (de punto final o cinética, sigue la turbidez por el aumento de coagulina, llega a 0,01 UE/mL, con amplio rango pero equipo caro) y cromogénica (un sustrato sintético incoloro unido a p-nitroanilina que, al cortarse, libera color amarillo proporcional a la endotoxina; sirve para plasma, sangre y otros fluidos, aunque el sustrato es inestable y el equipo caro).']},
 {'t': T['piro'], 'tit': 'Ensayo de pirógenos en conejos: Farmacopea Argentina capítulo 340', 'tb': [], 'p': [
  'Fundamento: medir el aumento de temperatura corporal de conejos provocado por la inyección intravenosa de una solución estéril del producto. Detecta cualquier sustancia pirógena, no solo endotoxinas: microorganismos enteros o partes de ellos, virus y moléculas orgánicas no biológicas.',
  'Animales: conejos blancos adultos, machos o hembras, de no menos de 1,5 kg, del mismo sexo, bien alimentados y sin pérdida de peso, libres de antibióticos (para no tener falsos negativos) y acostumbrados al cepo, dos horas por día durante una semana. Durante dos semanas previas se les controla la temperatura y no debe variar más de 0,6 °C. Se usan conejos que hayan tenido al menos 3 días desde un ensayo negativo o 14 días desde uno positivo.',
  'Material: todo estéril y libre de pirógenos; el vidrio se despirogeniza por calor seco (30 minutos a 300 °C, 1 hora a 250 °C o 3 horas a 180 °C) y el agua debe ser apta para inyectables.',
  'Procedimiento: los animales se privan de alimento y agua desde la noche anterior. La solución se lleva a unos 37 °C y se inyecta en la vena marginal de la oreja, en no más de 10 minutos y sin pasar de 10 mL/kg. La temperatura inicial de cada conejo es el promedio de dos mediciones tomadas 30 y 60 minutos antes; si entre esas dos mediciones hay una diferencia mayor a 0,2 °C, el conejo no se usa. La temperatura máxima es la mayor registrada en las 3 horas posteriores, y la respuesta del animal es la diferencia entre máxima e inicial (si da negativa, se toma como cero). El ensayo es válido si entre el conejo más frío y el más caliente no hay más de 1 °C, con temperaturas entre 38 y 39,8 °C.',
  'Criterio de aceptación en dos etapas. Etapa 1: con 3 conejos, ninguno debe subir 0,5 °C o más; si al menos uno lo hace, se pasa a la etapa 2. Etapa 2: se agregan 5 conejos y, sobre los 8 totales, no más de 3 deben superar los 0,5 °C y la suma de los aumentos de los 8 no debe pasar de 3,3 °C. Si no cumple, se rechaza el lote.']},
 {'t': T['tox'], 'tit': 'Toxicidad anormal y estudios de toxicidad: capítulo 360', 'tb': [], 'p': [
  'El ensayo de toxicidad anormal busca una reactividad biológica inaceptable o inesperada; es un ensayo límite, no cuantitativo.',
  'Para productos en general: 5 ratones sanos de 20 ± 3 g no usados en otros ensayos, con 0,5 mL por vía endovenosa. Cumple si todos sobreviven y no más de uno presenta signos externos de reacción inesperada. Si muere uno, o si más de uno presenta signos, se repite con al menos 10 ratones de 20 ± 1 g y cumple si a las 48 horas todos sobreviven sin signos.',
  'Para productos biológicos (no se aplica a sangre entera, glóbulos rojos, plaquetas ni plasma): no menos de 2 cobayos de 400 ± 40 g y no menos de 2 ratones de 22 ± 2 g, con 7 días de observación por especie, pesando a cada animal antes y al final; 0,5 mL en ratones y 5 mL en cobayos. Cumple si todos sobreviven, no hay respuestas inesperadas y el peso no es menor al del comienzo. Si no cumple, se repite en la especie que falló, y si sobrevivió al menos el 50 % contando ensayo original y repetición, se repite con el doble de animales.',
  'Toxicidad aguda: mide el efecto de una dosis única muy alta; el punto final es la muerte y el resultado se expresa como DL50. Se observa 14 días y después se sacrifica y autopsia; en general 5 grupos de 10 animales de cada sexo, en rata o ratón y por al menos dos vías. En perro y animales de tamaño similar el punto final no es la muerte sino la dosis que produce efectos adversos severos.',
  'Toxicidad subaguda, subcrónica y crónica: administración diaria durante 15 días a 4 semanas (subaguda), unos 3 meses (subcrónica) o 6 meses a 1 año (crónica), según cuánto vaya a durar el tratamiento en el ser humano. Siempre en dos especies, una de ellas no roedora: en rata al menos 10 animales de cada sexo por dosis y en perro al menos 4 de cada sexo, con 4 o 5 niveles de dosis incluido el vehículo. Suelen agregarse dos grupos satélite (vehículo y dosis alta) que no se sacrifican al final, sino que se dejan una o dos semanas para ver si las lesiones revierten. Se controlan a diario aspecto, comportamiento, peso, consumo de agua y alimento, y se hacen electrocardiograma y examen oftalmoscópico; al final se analizan sangre y orina y se autopsia con examen macroscópico e histológico.']},
 {'t': T['ana'], 'tit': 'Histamina, sustancias vasodepresoras y anafilaxia', 'tb': [], 'p': [
  'El ensayo de histamina y sustancias vasodepresoras es un ensayo de seguridad, un ensayo límite de impurezas sobre materia prima. La histamina puede venir arrastrada desde el material de partida, y el animal estresado también la libera. Hay que verificar que no supere el intervalo que acepta la farmacopea para ese producto.',
  'Se usa cobayo porque es la especie más sensible a la histamina. El ensayo se valida con histamina estándar, y la muestra se ensaya al final.',
  'Las reacciones de hipersensibilidad tipo I, o anafilácticas, están mediadas por anticuerpos citotrópicos, los que se fijan a las células. En la anafilaxia espontánea participa la IgE y en la experimental, la IgG.',
  'Anafilaxia activa: el mismo animal genera los anticuerpos y después desencadena la reacción. La primera inyección del antígeno es la fase de sensibilización y la segunda, por vía intravenosa, la fase de desencadenamiento. Anafilaxia pasiva: un animal produce los anticuerpos, se los inyecta a otro y a ese segundo se le aplica el antígeno desencadenante; hay que esperar un período de latencia para que los anticuerpos se fijen a las células. Si los dos animales son de la misma especie el anticuerpo es homocitotrópico (IgE) y si son de especies distintas, heterocitotrópico (IgG).',
  'Según cuántos órganos participen, la respuesta es generalizada o local. En la generalizada, la liberación masiva de mediadores puede llevar al shock anafiláctico y a la muerte del animal; los síntomas dependen de qué mediadores libere cada especie.']},
 {'t': T['epo'], 'tit': 'Eritropoyetina: caracterización, seguridad y potencia', 'tb': [], 'p': [
  'La eritropoyetina es una hormona glicoproteica de 165 aminoácidos y unos 30.600 de peso molecular, que se obtiene por ADN recombinante y se usa en el tratamiento de las anemias porque estimula la eritropoyesis en la médula ósea. Su producción fisiológica responde a la hipoxia tisular. Tiene 8 isoformas y una potencia de no menos de 100.000 UI por mg de sustancia activa. Las modificaciones postraduccionales, sobre todo la glicosilación con ácido siálico, son las que le dan vida media y actividad.',
  'Junto con la heparina es el ejemplo de producto donde se combinan los tres tipos de ensayo: seguridad, caracterización y valoración de potencia.',
  'Seguridad: LAL para endotoxinas bacterianas, que es el que limita su aplicación endovenosa, y esterilidad por filtración por membrana o siembra directa.',
  'Caracterización, siempre por métodos específicos: degradación de Edman para los primeros aminoácidos de la secuencia; electroforesis capilar para identificar y cuantificar las 8 isoformas (se lee a 214 nm y se comparan los picos del electroferograma contra una solución de referencia); mapeo peptídico con tripsina y HPLC contra estándar; SDS-PAGE con inmunotransferencia; y cromatografía de exclusión molecular para dímeros y agregados de mayor masa. El mapeo oligosacarídico se podría hacer, pero no conviene, porque remueve el ácido siálico.',
  'Valoración de potencia: los tres métodos son ensayos indirectos de 3+3 de rectas paralelas contra un estándar de referencia, y se analizan por ANOVA. Método de Krystal (in vitro): se trata ratones con fenilhidrazina dos días, se extirpa el bazo 48 horas después, se hace una suspensión y se la incuba con tres concentraciones de eritropoyetina; la eritropoyesis se mide por incorporación de timidina marcada. Método policitémico (in vivo): ratones en cámara hipobárica a 0,5 atm, 23 horas por día durante 15 días, para agotar las reservas de hierro; después se inyectan las tres dosis de estándar y de muestra, a las 48 horas hierro radiactivo y a las 48 horas siguientes se mide en sangre el hierro incorporado a los glóbulos rojos con cámara gamma. Método normocitémico (in vivo): mismas condiciones, pero con dosis altas, para forzar la salida de reticulocitos; a las 72 horas se extrae sangre y se cuentan los reticulocitos teñidos con azul de metileno en cámara de Neubauer, o con naranja de tiazol.']},
]
SR = 'Resumen del 2.º parcial de Valoración (Aracama y Díaz Varela, carpeta Valoracion del Drive) y los capítulos de Farmacopea Argentina de esa misma carpeta'
OJ = 'No salió de un examen: es una pregunta de práctica que armó Claude con el material de la cátedra (en la carpeta no hay parciales ni finales con respuestas).'
items = []
def it(k, tk, q, **kw):
    x = {'id': f'vl-{len(items)+1:03d}', 'm': K, 'k': k, 't': T[tk], 'q': q, 'src': SR, 'ojo': OJ}
    x.update(kw); x['t0'] = x['t']; items.append(x)

it('mc', 'id', 'Un ensayo de identidad, uno de pureza y uno de potencia responden preguntas distintas. ¿Cuál de estas corresponde a la potencia?',
   o=['¿La molécula es la que digo que es?', '¿Trae algo que no debería traer?', '¿Cuánta actividad biológica tiene frente a un estándar?',
      '¿Está estéril?'], c=2, a='Cuánta actividad biológica tiene, siempre contra un estándar de referencia')
it('ms', 'id', 'Sobre el mapeo peptídico, señalá lo correcto:',
   o=['Se digiere la proteína con una proteasa específica, en general tripsina', 'Los péptidos se resuelven por HPLC, electroforesis o espectrometría de masa',
      'El patrón se compara contra un estándar o contra bases de datos', 'Sirve para el control lote a lote',
      'Separa la fracción glicosilada de la proteica'], c=[0, 1, 2, 3], a='Todas menos la última',
   w='Separar la parte glicosilada de la proteica es el mapeo oligosacarídico, no el peptídico.')
it('mc', 'id', '¿Por qué no conviene hacer mapeo oligosacarídico a la eritropoyetina?',
   o=['Porque remueve el ácido siálico, que es lo que le da vida media y actividad', 'Porque la eritropoyetina no está glicosilada',
      'Porque el método no tiene sensibilidad suficiente', 'Porque destruye la secuencia de aminoácidos'],
   c=0, a='Porque le saca el ácido siálico',
   w='Sin ácido siálico la molécula se metaboliza y se elimina mucho más rápido, así que el ensayo arruinaría justo la propiedad que se quiere caracterizar.')
it('open', 'id', 'Explicá en qué consiste la degradación de Edman y para qué se usa.',
   a='Es una secuenciación química que lee la proteína aminoácido por aminoácido desde el extremo N-terminal. Se hace reaccionar el péptido con fenilisotiocianato (PITC), '
     'que marca el residuo N-terminal; ese residuo se libera como derivado de feniltiohidantoína y se identifica por HPLC, sin romper los demás enlaces peptídicos. '
     'El nuevo residuo N-terminal queda expuesto y se repite el ciclo. En caracterización de biológicos se usa para confirmar los primeros aminoácidos de la secuencia, '
     'por ejemplo los primeros 15 de la eritropoyetina.')
it('ms', 'id', 'Clasificá correctamente los ensayos de impurezas:',
   o=['Impurezas proteicas: SDS-PAGE, isoelectroenfoque, ELISA, mapeo peptídico', 'Impurezas no proteicas: HPLC, LAL, ensayo de pirógenos',
      'Impurezas inespecíficas: test de inocuidad y prueba de anafilaxia', 'Impurezas proteicas: ensayo de esterilidad'],
   c=[0, 1, 2], a='Las tres primeras',
   w='La esterilidad no es un ensayo de impurezas: verifica ausencia de microorganismos viables.')
it('mc', 'cuant', '¿En qué se basa el método de Bradford?',
   o=['El azul de Coomassie G-250 se une a la proteína y su máximo de absorción pasa de 465 a 595 nm',
      'El cobre en medio alcalino reacciona con los enlaces peptídicos', 'Se mide la absorción del triptófano y la tirosina a 280 nm',
      'Se digiere la muestra con ácido sulfúrico y se titula el amoníaco'], c=0, a='Unión del Coomassie G-250, con corrimiento a 595 nm',
   w='Es muy rápido (2 minutos) y sensible, y no lo interfieren K⁺, Na⁺ ni Mg²⁺, pero sí los detergentes, y el color cambia según la proteína.')
it('mc', 'cuant', '¿Cuál de estos métodos de cuantificación de proteínas es el menos sensible y requiere entre 2 y 4 mg de proteína por ensayo?',
   o=['Biuret', 'Lowry', 'Bradford', 'Absorción a 280 nm'], c=0, a='Biuret',
   w='A cambio es el más simple y el más específico de enlace peptídico: no cuenta nitrógeno de fuentes no proteicas, cosa que sí pasa con la lectura UV y con Kjeldahl.')
it('ms', 'cuant', 'Sobre la cuantificación de proteínas por absorción a 280 nm, señalá lo correcto:',
   o=['Aprovecha el triptófano y la tirosina', 'Es más sensible que el biuret', 'No la interfiere el sulfato de amonio',
      'Los ácidos nucleicos también absorben en esa región', 'La turbidez no afecta el resultado'],
   c=[0, 1, 2, 3], a='Todas menos la de la turbidez',
   w='La solución tiene que estar clara e incolora: la turbidez da resultados erráticos.')
it('mc', 'cuant', 'En la reacción de Fehling, ¿qué indica un precipitado rojo ladrillo?',
   o=['Presencia de azúcares reductores', 'Presencia de proteínas', 'Presencia de lípidos insaturados', 'Ausencia de glucosa'],
   c=0, a='Azúcares reductores',
   w='El grupo aldehído reduce el Cu²⁺ a Cu⁺ y precipita óxido cuproso. No es específica: también dan positivo fenoles, aminofenoles y ácido úrico.')
it('mc', 'cuant', 'El método de Kjeldahl tiene una limitación importante. ¿Cuál es?',
   o=['Cuantifica todo el nitrógeno, también el no proteico', 'Solo sirve para lípidos', 'Es poco reproducible',
      'Necesita equipamiento muy costoso'], c=0, a='Interfieren los compuestos nitrogenados no proteicos',
   w='Aun así se usa como método de referencia, porque es aplicable a muchos tipos de producto.')
it('mc', 'sep', 'En cromatografía de exclusión molecular, ¿qué eluye primero?',
   o=['Las moléculas de mayor peso molecular', 'Las de menor peso molecular', 'Las de carga positiva', 'Las más polares'],
   c=0, a='Las de mayor peso molecular',
   w='Las chicas entran en los poros de las esferas y se retrasan; las grandes solo circulan entre las esferas, donde el flujo es más rápido. Por eso sirve para detectar dímeros y agregados.')
it('ms', 'sep', 'Sobre la electroforesis capilar, señalá lo correcto:',
   o=['Se hace en un capilar de sílice fundida de diámetro interno chico', 'Alcanza 10⁵ a 10⁶ platos teóricos',
      'Requiere volúmenes de muestra de nanolitros', 'Puede acoplarse a espectrometría de masa',
      'Usa voltajes bajos, de unos 50 V'], c=[0, 1, 2, 3], a='Todas menos la del voltaje',
   w='Se trabaja con voltajes altos, de 10 a 30 kV.')
it('mc', 'sep', 'En SDS-PAGE, ¿qué determina la migración de las proteínas?',
   o=['Solamente el tamaño molecular', 'La carga propia de cada proteína', 'El punto isoeléctrico', 'La actividad enzimática'],
   c=0, a='El tamaño molecular',
   w='El SDS les da a todas carga negativa y densidad de carga pareja, así que la separación queda librada al tamaño y se puede calcular el peso molecular. La de menor peso corre primero.')
it('mc', 'sep', '¿Qué técnica separa compuestos anfóteros según su punto isoeléctrico, con resolución de hasta 0,01 unidades de pI?',
   o=['Isoelectroenfoque', 'SDS-PAGE', 'Western blot', 'Cromatografía de afinidad'], c=0, a='Isoelectroenfoque')
it('open', 'sep', '¿En qué consiste una electroforesis bidimensional y por qué tiene tanta resolución?',
   a='Se corren dos electroforesis sucesivas sobre la misma muestra con criterios de separación distintos: en la primera dimensión se separa por un parámetro '
     '(lo habitual es el isoelectroenfoque, es decir, por punto isoeléctrico) y en la segunda por otro (en general SDS-PAGE, por tamaño). '
     'Como las dos propiedades son independientes, dos proteínas que coinciden en pI casi nunca coinciden también en peso molecular: por eso la combinación resuelve '
     'mezclas muy complejas que una sola dimensión no separa.')
it('mc', 'est', '¿Qué método se usa por defecto en el ensayo de esterilidad, salvo que la monografía indique otra cosa?',
   o=['Filtración por membrana', 'Siembra por transferencia directa', 'Recuento en placa', 'Turbidimetría'],
   c=0, a='Filtración por membrana',
   w='Con membrana de poro no mayor a 0,45 µm, que retiene bacterias y hongos.')
it('mc', 'est', '¿Cuánto dura la incubación del ensayo de esterilidad?',
   o=['14 días', '48 horas', '7 días', '28 días'], c=0, a='14 días')
it('ms', 'est', '¿En cuáles de estas situaciones puede invalidarse un ensayo de esterilidad que dio desarrollo?',
   o=['Falla en el monitoreo ambiental', 'Falla de técnica', 'Desarrollo microbiano en los controles negativos',
      'La identificación del contaminante revela fallas de material o técnica', 'Al laboratorio no le conviene el resultado'],
   c=[0, 1, 2, 3], a='Las cuatro primeras',
   w='Si se invalida, se repite con el mismo número de unidades: sin desarrollo en la repetición, cumple; con desarrollo, no cumple.')
it('mc', 'est', '¿Para qué sirve el ensayo de validación previo al de esterilidad?',
   o=['Para demostrar que el producto no tiene actividad bacteriostática ni fungistática', 'Para calibrar la membrana',
      'Para medir la carga microbiana inicial', 'Para confirmar la sensibilidad del medio de cultivo'],
   c=0, a='Para descartar actividad bacteriostática o fungistática del producto',
   w='Si el producto inhibiera el crecimiento, un lote contaminado podría dar un falso negativo. Se repite cada vez que cambia una condición del ensayo o la formulación.')
it('vf', 'est', 'Un resultado conforme en el ensayo de esterilidad prueba que todo el lote es estéril.',
   c=False, a='Falso',
   w='El ensayo se hace sobre una muestra: confirma que el producto cumple el requisito, pero la condición de estéril se asegura con la validación del proceso de esterilización o del procesamiento aséptico.')
it('mc', 'lal', '¿De dónde se obtiene el reactivo LAL y qué detecta?',
   o=['De los amebocitos de la hemolinfa del cangrejo herradura; detecta endotoxinas de bacterias gram negativas',
      'Del plasma de conejo; detecta cualquier pirógeno', 'De cultivos de E. coli; detecta hongos',
      'De sangre de cobayo; detecta histamina'], c=0, a='Amebocitos del Limulus polyphemus; endotoxinas',
   w='Son una cascada de serinoproteasas que, frente al lipopolisacárido, terminan formando un gel.')
it('ms', 'lal', 'Compará el ensayo LAL con el ensayo de pirógenos en conejos:',
   o=['El LAL es más sensible', 'El LAL usa menos tiempo y menos muestra', 'El LAL permite cuantificar',
      'El LAL detecta cualquier sustancia pirógena', 'El conejo detecta también hongos, virus y esteroides'],
   c=[0, 1, 2, 4], a='Todas menos que el LAL detecte cualquier pirógeno',
   w='Esa es justamente la desventaja del LAL: solo ve endotoxinas. Si el pirógeno es de otro origen, el LAL no lo encuentra.')
it('mc', 'lal', '¿Qué es λ en el ensayo de endotoxinas?',
   o=['La sensibilidad declarada del lote de reactivo LAL, en UE/mL', 'El límite de endotoxinas del producto',
      'La longitud de onda de lectura', 'La máxima dilución válida'], c=0, a='La sensibilidad del lote de reactivo',
   w='Es la menor concentración de endotoxina capaz de formar un gel firme en las condiciones del ensayo; valores típicos: 0,03, 0,06 o 0,12 UE/mL.')
it('mc', 'lal', 'En el método de gelificación, ¿qué se considera un resultado positivo?',
   o=['Un gel firme que se mantiene al invertir el tubo 180°', 'Cualquier aumento de la viscosidad',
      'La aparición de color amarillo', 'El aumento de la turbidez'], c=0, a='Gel firme que resiste la inversión del tubo',
   w='Un gel viscoso que se cae al invertir el tubo se informa como negativo.')
it('prob', 'lal', 'Un producto tiene un límite de endotoxinas de farmacopea Le = 0,5 UE/mg, la solución a ensayar contiene 10 mg/mL de principio activo '
   'y el lote de reactivo LAL tiene λ = 0,03 UE/mL. Calculá la máxima dilución válida.',
   pi='La MDV dice hasta dónde se puede diluir la muestra sin perder la capacidad de detectar el límite.',
   d=['Le = 0,5 UE/mg', 'C = 10 mg/mL', 'λ = 0,03 UE/mL'],
   s=[{'t': 'Fórmula', 'f': 'MDV = (Le × C) / λ', 'r': 'Le por la concentración, dividido la sensibilidad'},
      {'t': 'Reemplazo', 'c': 'MDV = (0,5 UE/mg × 10 mg/mL) / 0,03 UE/mL = 5 / 0,03', 'r': 'MDV ≈ 167'}],
   a='MDV ≈ 167, es decir que la muestra se puede diluir hasta 1:167 y todavía detectar el límite de endotoxinas. Diluir más que eso invalida la determinación.',
   x='Diluir sirve para alejarse de las interferencias de la matriz (inhibición o intensificación), pero la MDV es el techo.')
it('mc', 'lal', 'El ensayo de inhibición o intensificación se hace:',
   o=['Al validar el método para un producto nuevo o cuando cambia la formulación', 'En cada lote de producto terminado',
      'Solo cuando el resultado da positivo', 'Una vez al año'], c=0, a='Como validación del método para ese producto',
   w='Sirve además para elegir la dilución de trabajo en la que la matriz no interfiere.')
it('ms', 'lal', '¿Qué hace falta para que un ensayo de endotoxinas sea válido?',
   o=['Que la media geométrica del punto final esté entre 0,5λ y 2λ', 'Que el control con agua LAL dé negativo',
      'Que el control positivo (muestra contaminada) dé positivo', 'Que la muestra dé negativa'],
   c=[0, 1, 2], a='Las tres primeras',
   w='Que la muestra dé negativa es el resultado, no una condición de validez: primero se valida el ensayo y recién después se interpreta la muestra.')
it('mc', 'lal', '¿Cuál de las variantes del LAL usa un sustrato sintético unido a p-nitroanilina?',
   o=['Cromogénica', 'Gelificación', 'Turbidimétrica', 'Nefelométrica'], c=0, a='La cromogénica',
   w='Al activarse la cascada, la enzima coagulante libera la p-nitroanilina y aparece color amarillo proporcional a la endotoxina. Sirve para plasma y sangre, pero el sustrato es inestable y el equipo es caro.')
it('mc', 'piro', 'En el ensayo de pirógenos, ¿por qué los conejos deben estar libres de antibióticos?',
   o=['Para evitar falsos negativos', 'Para evitar falsos positivos', 'Porque los antibióticos bajan la temperatura basal',
      'Porque interfieren con la lectura del termómetro'], c=0, a='Para evitar falsos negativos')
it('prob', 'piro', 'En la etapa 1 del ensayo de pirógenos, los 3 conejos suben 0,3 °C, 0,6 °C y 0,2 °C. ¿Qué corresponde hacer y con qué criterio se decide después?',
   pi='El criterio de la etapa 1 es que ningún conejo alcance los 0,5 °C.',
   d=['Etapa 1: 3 conejos · respuestas 0,3 · 0,6 · 0,2 °C', 'Criterio etapa 1: ninguno debe subir 0,5 °C o más'],
   s=[{'t': 'Evaluar la etapa 1', 'e': 'Uno de los conejos subió 0,6 °C, por encima del umbral.', 'r': 'No cumple la etapa 1: hay que pasar a la etapa 2'},
      {'t': 'Etapa 2', 'e': 'Se agregan 5 conejos, de modo que son 8 en total.',
       'r': 'Cumple si no más de 3 de los 8 superan los 0,5 °C y si la suma de los 8 aumentos no pasa de 3,3 °C'}],
   a='Se pasa a la etapa 2 agregando 5 conejos. Sobre los 8 totales, el producto cumple si no más de 3 superan los 0,5 °C y la suma de los aumentos no supera 3,3 °C. '
     'Si no cumple, se rechaza el lote entero.')
it('ms', 'piro', 'Sobre las condiciones del ensayo de pirógenos, señalá lo correcto:',
   o=['Se inyecta en la vena marginal de la oreja', 'No se debe pasar de 10 mL/kg ni tardar más de 10 minutos',
      'La solución se lleva a unos 37 °C antes de inyectar', 'Los animales se privan de alimento y agua desde la noche anterior',
      'Se usan conejos de distinto sexo para tener más variabilidad'], c=[0, 1, 2, 3], a='Todas menos la del sexo',
   w='Justamente se usan todos del mismo sexo, para reducir la variabilidad.')
it('mc', 'piro', 'Si entre las dos mediciones previas de temperatura (a los 60 y a los 30 minutos) un conejo varía más de 0,2 °C:',
   o=['Ese conejo no se puede usar', 'Se promedian igual las dos temperaturas', 'Se repite el ensayo con todo el grupo',
      'Se lo considera respuesta positiva'], c=0, a='Ese conejo queda fuera del ensayo')
it('mc', 'piro', '¿Cómo se despirogeniza el material de vidrio?',
   o=['Por calor seco: 30 min a 300 °C, 1 h a 250 °C o 3 h a 180 °C', 'Por autoclave a 121 °C durante 15 minutos',
      'Con alcohol al 70 %', 'Con óxido de etileno'], c=0, a='Calor seco',
   w='El autoclave esteriliza pero no destruye las endotoxinas, que son termorresistentes.')
it('mc', 'tox', 'En el ensayo de toxicidad anormal para productos en general, ¿cuál es el criterio de aceptación?',
   o=['Todos los animales sobreviven y no más de uno presenta signos externos de reacción inesperada',
      'Mueren menos del 50 % de los animales', 'Ningún animal pierde peso', 'La DL50 supera el valor de farmacopea'],
   c=0, a='Todos sobreviven y no más de uno con signos',
   w='Se usan 5 ratones de 20 ± 3 g con 0,5 mL por vía endovenosa. Si muere uno o si más de uno tiene signos, se repite con al menos 10 ratones de 20 ± 1 g.')
it('mc', 'tox', 'El ensayo de toxicidad anormal para productos biológicos NO se aplica a:',
   o=['Sangre entera, glóbulos rojos, plaquetas y plasma', 'Vacunas', 'Hormonas recombinantes', 'Antibióticos inyectables'],
   c=0, a='Sangre entera, glóbulos rojos, plaquetas y plasma')
it('mc', 'tox', 'En los estudios de toxicidad subcrónica y crónica, las administraciones exigen:',
   o=['Al menos dos especies, una de ellas no roedora', 'Una sola especie, siempre rata', 'Tres especies roedoras',
      'Solo ensayos in vitro'], c=0, a='Dos especies, una no roedora',
   w='En rata, al menos 10 animales de cada sexo por dosis; en perro, al menos 4 de cada sexo. La subcrónica dura unos 3 meses y la crónica de 6 meses a 1 año, según cuánto vaya a durar el tratamiento en el ser humano.')
it('mc', 'tox', '¿Para qué sirven los grupos satélite en un estudio de toxicidad a dosis repetidas?',
   o=['Para ver si las lesiones revierten: no se sacrifican al final, se los deja una o dos semanas de recuperación',
      'Para calcular la DL50', 'Para comparar vías de administración', 'Para reemplazar al grupo control'],
   c=0, a='Para evaluar la reversibilidad de las lesiones',
   w='Suelen ser dos: uno con vehículo y otro con la dosis más alta.')
it('mc', 'tox', 'En el ensayo de toxicidad aguda, el punto final del estudio es:',
   o=['La muerte del animal, y el resultado se expresa como DL50', 'La pérdida de peso', 'El cambio de comportamiento',
      'La alteración del hemograma'], c=0, a='La muerte, expresada como DL50',
   w='En perro y animales de tamaño similar, en cambio, el punto final no es la muerte sino la dosis que produce efectos adversos severos. La observación dura 14 días y después se autopsia.')
it('mc', 'ana', '¿Por qué se usa el cobayo en el ensayo de histamina y sustancias vasodepresoras?',
   o=['Porque es la especie más sensible a la histamina', 'Porque es más barato', 'Porque no produce histamina propia',
      'Porque tolera volúmenes grandes'], c=0, a='Por su alta sensibilidad a la histamina')
it('mc', 'ana', 'En la anafilaxia experimental en animales, el anticuerpo involucrado es:',
   o=['IgG', 'IgE', 'IgM', 'IgA'], c=0, a='IgG',
   w='La IgE es la de la anafilaxia espontánea. En la pasiva, además, si los dos animales son de la misma especie el anticuerpo es homocitotrópico (IgE) y si son de especies distintas, heterocitotrópico (IgG).')
it('open', 'ana', 'Diferenciá anafilaxia activa de anafilaxia pasiva.',
   a='En la activa se usa un solo animal: se le inyecta el antígeno para que genere anticuerpos (fase de sensibilización) y más tarde se le vuelve a inyectar el mismo antígeno, '
     'por lo general por vía intravenosa, para desencadenar la reacción (fase de desencadenamiento). '
     'En la pasiva se usan dos animales: uno produce los anticuerpos, esos anticuerpos se inyectan al segundo y recién después se le aplica a ese segundo el antígeno desencadenante. '
     'En la pasiva hay que respetar un período de latencia para que los anticuerpos alcancen a fijarse a las células.')
it('mc', 'epo', '¿Cuál es la potencia mínima declarada para la eritropoyetina?',
   o=['No menos de 100.000 UI por mg de sustancia activa', 'No menos de 1.000 UI/mg', 'No menos de 10 UI/mg',
      'No menos de 1.000.000 UI/mg'], c=0, a='100.000 UI/mg')
it('mc', 'epo', '¿Qué técnica se usa para identificar y cuantificar las 8 isoformas de la eritropoyetina?',
   o=['Electroforesis capilar', 'SDS-PAGE', 'Cromatografía de afinidad', 'Kjeldahl'], c=0, a='Electroforesis capilar',
   w='Se lee a 214 nm, por los aminoácidos, y se comparan los picos del electroferograma de la muestra contra los de la solución de referencia, calculando el porcentaje de cada isoforma por el área.')
it('ms', 'epo', 'Sobre los métodos de valoración de potencia de la eritropoyetina, señalá lo correcto:',
   o=['Los tres son ensayos indirectos de 3+3 de rectas paralelas', 'El método de Krystal es in vitro, sobre suspensión de bazo',
      'El policitémico mide hierro radiactivo incorporado a los glóbulos rojos', 'El normocitémico cuenta reticulocitos',
      'Se analizan con una prueba de chi cuadrado'], c=[0, 1, 2, 3], a='Todas menos la del chi cuadrado',
   w='El análisis estadístico de un ensayo de rectas paralelas es ANOVA.')
it('open', 'epo', 'Describí el método policitémico de valoración de la eritropoyetina.',
   a='Es un ensayo in vivo, indirecto, de 3+3 de rectas paralelas. Se usan ratones machos jóvenes, en 6 grupos. Primero se los coloca en cámara hipobárica a 0,5 atm, '
     '23 horas por día durante 15 días (la hora restante es para limpieza y acondicionamiento), de modo que la hipoxia agote las reservas de hierro circulante. '
     'Pasadas 48 horas en condiciones normales, se inyectan tres concentraciones (baja, media y alta) de estándar y de muestra, calculadas equidistantes y en progresión geométrica. '
     'A las 48 horas se aplica hierro radiactivo por vía intraperitoneal y 48 horas después se extrae sangre y se mide con cámara gamma el hierro incorporado a los glóbulos rojos, '
     'que es proporcional a la actividad de la eritropoyetina. Después se calcula la potencia por ANOVA.')
it('mc', 'epo', 'En el método normocitémico, ¿qué se cuenta y con qué se tiñe?',
   o=['Reticulocitos, con azul de metileno o naranja de tiazol', 'Glóbulos rojos maduros, con Giemsa',
      'Plaquetas, con tinta china', 'Leucocitos, con Gram'], c=0, a='Reticulocitos',
   w='Se usan dosis altas de eritropoyetina para forzar a la médula a liberar reticulocitos, el estadio inmaduro del glóbulo rojo, y se cuentan a las 72 horas en cámara de Neubauer.')
it('ms', 'epo', '¿Qué ensayos de seguridad se le hacen a la eritropoyetina antes de liberarla?',
   o=['LAL, para endotoxinas bacterianas', 'Esterilidad', 'Mapeo peptídico', 'Electroforesis capilar'],
   c=[0, 1], a='LAL y esterilidad',
   w='El mapeo peptídico y la electroforesis capilar son ensayos de caracterización, no de seguridad. El LAL es el ensayo que condiciona la aplicación endovenosa.')

data = {'key': K, 'items': items, 'teoria': teoria, 'exams': [], 'lessons': {}}
json.dump(data, open(f'site/data/{K}.json', 'w'), ensure_ascii=False)
b = json.load(open('site/bank.json'))
b['materias'] = [m for m in b['materias'] if m['key'] != K]
b['materias'].append({'key': K, 'nombre': 'Valoración (Valoración biológica de medicamentos)', 'corto': 'Valoración',
                      'color': '#00796b', 'n': len(items), 'nt': len(teoria)})
for x in b.get('otras', []):
    if x['nombre'].startswith('Valora'): x['key'] = K
json.dump(b, open('site/bank.json', 'w'), ensure_ascii=False)
p = json.load(open('site/pref.json')); p['vl-'] = K; json.dump(p, open('site/pref.json', 'w'), ensure_ascii=False)
print(len(items), 'items ·', len(teoria), 'temas')
