# -*- coding: utf-8 -*-
# Inmunología, segunda tanda de clases grabadas: «Inmunodeficiencias y uso de gammaglobulinas», «Reacciones de
# hipersensibilidad 2026», «Inmunidad antitumoral» y clases 6 a 8 del curso de verano 2021. Transcritas con faster-whisper.
import json
K = 'inmuno'
d = json.load(open(f'site/data/{K}.json')); items = d['items']; n0 = len(items)
GEN, INN, IG, LT, HS, VAC, CO, ID, TR, TU, MO, IZ = ('Inmunología general', 'Inmunidad innata e inflamación', 'Inmunoglobulinas y linfocitos B',
    'Linfocitos T y presentación antigénica', 'Hipersensibilidad y autoinmunidad', 'Vacunas, trasplante e inmunodiagnóstico',
    'Sistema del complemento', 'Inmunodeficiencias', 'Inmunología de trasplantes', 'Inmunidad antitumoral', 'Anticuerpos monoclonales y biológicos', 'Inmunización activa y pasiva')
SR26 = 'Clases grabadas de Inmunología 2026 (inmunodeficiencias y gammaglobulinas; hipersensibilidad; antitumoral), transcritas'
SR21 = 'Clases grabadas de Inmunología (curso de verano 2021, clases 6 a 8), transcritas'
OJ = 'La idea sale de lo que explica la docente en la clase grabada; el enunciado de la pregunta lo armamos nosotros.'
OJQ = 'Pregunta de repaso que la docente plantea al final de la clase grabada, con la respuesta que da ella.'
existing = {i['q'] for i in items}
def add(k, t, q, a, src=SR26, ojo=OJ, **kw):
    if q in existing: return
    o = {'id': f'inm-{len(items)+1:03d}', 'm': K, 'k': k, 't': t, 'q': q, 'a': a, 'src': src, 'ojo': ojo}
    o.update(kw); o['t0'] = t; items.append(o)
def vf(t, q, c, x, **kw): add('vf', t, q, ('Verdadero. ' if c else 'Falso. ') + x, c=c, **kw)
def mc(t, q, ops, c, x, **kw): add('mc', t, q, ops[c], o=ops, c=c, x=x, **kw)

# ---------- Inmunodeficiencias y gammaglobulinas (2026) ----------
add('open', ID, '¿Qué diferencia hay entre inmunodeficiencia e inmunosupresión?',
    'La inmunodeficiencia (o inmunodepresión) es un déficit patológico del sistema inmune: algún componente no funciona bien. La inmunosupresión es llevar el sistema inmune a cero a propósito, con fármacos, como en el trasplante o en una enfermedad autoinmune grave que no responde a otros tratamientos. '
    'La docente insiste en no confundir los términos: a la inmunodeficiencia se le puede decir inmunodepresión, pero no inmunosupresión.')
vf(ID, 'Las inmunodeficiencias primarias son más frecuentes en varones, en una proporción de alrededor de 5 a 1.', True,
   'Porque muchas están ligadas al cromosoma X: al varón le alcanza con un X afectado, mientras que la mujer tendría que heredar los dos.')
vf(ID, 'Una inmunodeficiencia aumenta el riesgo de infecciones y de cáncer, pero no el de enfermedades autoinmunitarias.', False,
   'También aumenta el riesgo de autoinmunidad, porque la autotolerancia también depende del sistema inmune y queda disminuida. Por eso hay inmunodeficiencias primarias asociadas a enfermedades autoinmunes concretas.')
add('open', ID, 'Entre las señales de alarma de la OMS para sospechar una inmunodeficiencia primaria en un bebé, ¿cuál remarca la docente como «súper importante» y por qué?',
    'La que dice que aparecen complicaciones con las vacunas vivas. Las vacunas vivas atenuadas se replican; en un niño inmunocompetente no pasa nada, pero en uno inmunodeficiente puede producirse la enfermedad contra la que se vacuna. Si un bebé se contagia sarampión al recibir la triple viral al año, es una gran señal de alarma. '
    'Es la misma razón por la que las vacunas vivas están contraindicadas en inmunodeficientes e inmunosuprimidos. Otras señales: ocho o más otitis en un año, dos o más sinusitis o neumonías en un año, infecciones graves o por gérmenes poco comunes, necesidad de antibióticos intravenosos, abscesos recurrentes, aftas o muguet persistentes, y antecedentes familiares.')
mc(ID, 'En el síndrome de hiper-IgM, ¿está indicada la gammaglobulina de pool?', ['Sí, porque la gammaglobulina de pool es IgG, que el paciente no produce', 'No, porque el paciente sí produce anticuerpos',
    'No, porque el defecto está en los fagocitos', 'Sí, pero solo como inmunomodulador'], 0,
    'El paciente produce mucha IgM pero no hace cambio de isotipo. La gammaglobulina de pool es IgG, así que suple justamente lo que falta. La regla de la docente: siempre que no se sintetice IgG propia, se administra gammaglobulina de pool, acompañada de antibióticos.')
mc(ID, 'En la enfermedad granulomatosa crónica, ¿qué tratamiento corresponde?', ['Gammaglobulina de pool', 'Interferón gamma, antibióticos profilácticos y, como posible cura, trasplante de médula ósea',
    'Gammaglobulina hiperinmune', 'Ninguno, es asintomática'], 1,
    'El defecto está en los fagocitos, que no degradan lo que ingieren y forman granulomas. Los linfocitos y los anticuerpos funcionan bien, así que la gammaglobulina no tiene sentido. El interferón gamma potencia al fagocito.')
vf(ID, 'Las personas mayores de 60 años y las embarazadas se consideran inmunodeficientes.', True,
   'Entran entre las inmunodeficiencias secundarias, junto con la malnutrición, las infecciones (VIH, influenza, citomegalovirus, Epstein-Barr), el estrés intenso, los cánceres diseminados, los inmunosupresores, los traumas y las cirugías.')
mc(ID, '¿Cuál de estos ítems corresponde a las inmunodeficiencias secundarias?', ['Son hereditarias', 'Se curan con trasplante de médula ósea',
    'Pueden producirse en respuesta a infecciones virales y a tratamientos inmunosupresores', 'Son más raras que las primarias'], 2,
    'Vienen de factores externos y son mucho más frecuentes que las primarias. Una inmunodeficiencia asociada a la toma de ciclosporina, por ejemplo, es secundaria.', ojo=OJQ)
add('open', IZ, 'La gammaglobulina de pool, ¿es inmunización activa o pasiva? ¿De dónde se obtiene, para qué se usa y qué hay que tener en cuenta al indicarla?',
    'Es inmunización pasiva: se administra el producto final de la respuesta inmune, los anticuerpos, y el sistema inmune del paciente no hace nada. Todo anticuerpo que se administre es inmunización pasiva, incluidos los monoclonales. '
    'Se obtiene del plasma de muchos donantes sanos con el calendario de vacunación completo, así que contiene IgG contra una amplia gama de antígenos. Se usa como terapia de reemplazo en inmunodeficiencias primarias o secundarias sin producción propia de IgG, y como terapia inmunomoduladora en situaciones sin otro tratamiento disponible, aunque ahí no se entiende bien el mecanismo. '
    'A tener en cuenta: frena la producción propia de IgG, así que tiene que haber un déficit real para indicarla. Su vida media es de unas cuatro semanas, por eso se aplica cada cuatro semanas. Las reacciones adversas son poco frecuentes, sobre todo reacciones a la perfusión y cutáneas.')
add('open', IZ, '¿Qué diferencia hay entre las gammaglobulinas intravenosas locales e importadas, y qué aportaron las subcutáneas?',
    'En Argentina, alrededor de la mitad del mercado la produce el laboratorio de hemoderivados de la Universidad Nacional de Córdoba, que es mucho más económica. Las importadas tienen la misma dosis en menos volumen, lo que acorta el tiempo de perfusión; se reservan para pacientes que hacen muchas reacciones a la perfusión. '
    'Las intravenosas obligan a ir cada cuatro semanas al hospital de día. Las subcutáneas permiten el tratamiento ambulatorio, pero requieren una bomba de perfusión con velocidad fija: el paciente aprende a usarla primero frente al equipo de salud y después puede hacerlo en su casa si no tiene complicaciones. Se empezaron a usar de verdad con la pandemia, para sacar pacientes de los hospitales.')
add('open', IZ, '¿Qué es la gammaglobulina anti-Rh, cuándo se indica y por qué hay que repetirla en cada embarazo?',
    'Es una gammaglobulina específica contra el antígeno Rh, para madres Rh negativas que esperan un bebé Rh positivo. '
    'Sin ella, en el parto los glóbulos rojos Rh positivos del bebé pasan a la madre, que los reconoce como extraños y genera anticuerpos anti-Rh. El primer bebé nace bien, pero en el siguiente embarazo esos anticuerpos atacan los glóbulos rojos del feto y causan la enfermedad hemolítica del recién nacido. '
    'La gammaglobulina neutraliza los glóbulos rojos Rh positivos del bebé antes de que la madre los reconozca, así que no se sensibiliza. Hoy se da una dosis entre el sexto y el séptimo mes, por si hay una pérdida placentaria antes del parto, y otra inmediatamente después del parto. Como tiene vida media corta, hay que repetirla en cada embarazo.')
add('prob', IZ, 'Un adulto llega a la guardia con una herida. Para cada caso, indicá si corresponde vacuna antitetánica (dT), gammaglobulina antitetánica, ambas o nada: (a) historia de vacunación desconocida, herida menor y limpia; (b) historia desconocida, herida posiblemente tetanígena; (c) esquema completo, última dosis hace menos de 5 años, herida tetanígena; (d) esquema completo, última dosis hace 6 a 10 años, herida tetanígena; (e) esquema completo, última dosis hace más de 10 años, herida menor.',
    '(a) Solo vacuna. (b) Vacuna y gammaglobulina. (c) Nada. (d) Solo vacuna. (e) Solo vacuna. La gammaglobulina antitetánica se indica en un único caso: esquema desconocido o incompleto con herida posiblemente tetanígena.',
    pi='Primero clasificá la herida; después fijate si el esquema está completo y cuántos años pasaron desde la última dosis.',
    d=['Herida posiblemente tetanígena: contaminada con tierra, heces o saliva, con tejido desvitalizado o necrótico, o por punción, aplastamiento, avulsión, quemadura o congelamiento', 'Herida menor y limpia: cualquier otra',
       'Esquema adulto: tres dosis (0, 1 mes y 6 a 12 meses) y refuerzo cada 10 años'],
    s=[{'t': 'Esquema desconocido o incompleto', 'e': 'Lo único que cuenta es la vacunación documentada: el médico no puede guiarse por lo que recuerda el paciente.', 'r': 'Herida limpia: solo vacuna. Herida tetanígena: vacuna y gammaglobulina'},
       {'t': 'Completo, menos de 5 años', 'e': 'El título de anticuerpos es protector.', 'r': 'Nada, en cualquier herida'},
       {'t': 'Completo, 6 a 10 años', 'e': 'La memoria responde rápido a un refuerzo.', 'r': 'Herida limpia: nada. Herida tetanígena: solo vacuna'},
       {'t': 'Completo, más de 10 años', 'e': 'Ya le correspondía el refuerzo.', 'r': 'Solo vacuna, en cualquier herida'}],
    x='La docente lo trae al final de la clase de inmunodeficiencias y remarca la importancia del carnet de vacunación: la decisión depende de que la historia esté documentada.')

# ---------- Hipersensibilidad (2026) ----------
add('open', HS, 'Explicá la hipersensibilidad de tipo I a partir de lo visto en inmunología básica.',
    'Es una respuesta humoral T dependiente con cambio de isotipo a IgE. '
    'En la primera exposición, o sensibilización, el linfocito B reconoce el alérgeno con su BCR, lo procesa y lo presenta a un linfocito Th2, que lo activa con citoquinas; el B prolifera, se diferencia en plasmocitos y, como el antígeno es un alérgeno, cambia de isotipo a IgE. La IgE se ancla a los receptores de los mastocitos, que quedan sensibilizados. En esta primera vez no hay síntomas. '
    'En la segunda exposición, el alérgeno se une a dos IgE vecinas sobre el mastocito, que se activa y libera sus mediadores: aminas vasoactivas como la histamina, que dan la reacción inmediata en minutos (vasodilatación, congestión, edema), y citoquinas, que dan una reacción tardía a las 2 a 4 horas, con infiltrado de eosinófilos, neutrófilos y linfocitos T.')
vf(HS, 'Como ya se aplicó una vez el inyectable sin reacción, no hay riesgo de alergia en las siguientes aplicaciones.', False,
   'La docente lo advierte para los gabinetes de inyectables: la primera exposición no da síntomas porque solo sensibiliza al mastocito. La reacción alérgica aparece justamente en las exposiciones siguientes.', src=SR21)
add('open', HS, '¿Por qué casi todos los alérgenos son proteínas? ¿Qué ocurre si una persona no predispuesta se expone a ese mismo alérgeno?',
    'Porque la alergia necesita una respuesta T dependiente, ya que el cambio de isotipo a IgE solo ocurre con ayuda de los linfocitos T, y para eso el antígeno tiene que poder procesarse y presentarse en el MHC II: tiene que ser proteico. Uno es alérgico a la proteína de los ácaros o de la caspa del perro, no al ácaro en sí. '
    'En una persona sin predisposición genética, ese alérgeno es un antígeno más: el cambio de isotipo es a IgG, los mastocitos no se sensibilizan y nunca hay reacción alérgica. La reactividad cruzada se explica porque dos proteínas con estructura y plegamiento similares pueden ser reconocidas por la misma IgE.')
add('open', HS, '¿Qué es una reacción pseudoalérgica o anafilactoide y por qué es difícil diferenciarla de una alergia?',
    'Es la activación directa de mastocitos o basófilos por una sustancia, sin IgE previa ni sensibilización: no es una respuesta inmune. Como el mastocito degranula igual, la clínica es idéntica a la de una alergia. '
    'El test de degranulación de basófilos in vitro no sirve para distinguirlas, porque los basófilos degranulan en los dos casos. Además tiene muchos falsos negativos, por ejemplo cuando la persona reacciona a un metabolito y no al fármaco en sí. La IgE total tampoco sirve, porque puede dar baja en alguien muy alérgico a algo puntual: hay que medir la IgE específica. El gold standard es el prick test cutáneo, comparando cada extracto contra un control positivo de histamina y uno negativo.')
add('open', HS, '¿Cuáles son las estrategias terapéuticas en la hipersensibilidad de tipo I y qué alcance tiene cada una?',
    'Evitar el alérgeno: es lo ideal, pero no siempre se puede. En los alimentos es posible, leyendo bien los rótulos; los ambientales, como los ácaros, solo se pueden disminuir; el veneno de insectos es casi imposible de evitar. '
    'Antihistamínicos anti-H1: bloquean el efecto de la histamina en ese momento pero no impiden que se siga liberando. Son la solución del momento, no un tratamiento de la alergia. '
    'Inmunoterapia específica (vacunas antialérgicas): es la única vacuna que se llama terapéutica, porque busca cambiar el curso de la enfermedad, desensibilizando de a poco y desviando el cambio de isotipo hacia IgG. Dura de 3 a 5 años, con dosis crecientes; la subcutánea es más eficaz y la sublingual tiene mejor adherencia. Tiene que provenir de un laboratorio con extractos alergénicos aprobados por ANMAT, porque circulan vacunas de procedencia dudosa.')
vf(HS, 'La inmunoterapia específica es una buena opción para las alergias alimentarias.', False,
   'Es el único caso en que no sirve: aun las dosis mínimas del alérgeno alimentario desencadenan la reacción. Funciona muy bien para veneno de insectos y alérgenos ambientales; en las alimentarias hay que evitar el alimento.')
add('open', HS, '¿En qué se diferencian las hipersensibilidades de tipo II, III y IV?',
    'Las de tipo I, II y III dependen de anticuerpos; la IV es celular o retardada. '
    'En la II y la III se forman complejos inmunes en exceso, que no llegan a eliminarse y se depositan, causando la lesión. En la de tipo II se depositan en un tejido o tipo celular, así que la lesión es focalizada, como una plaquetopenia por un fármaco. En la de tipo III se depositan en la pared de los vasos y dan una vasculitis generalizada, como pasaba con los primeros anticuerpos monoclonales murinos, que eran proteínas heterólogas inyectadas. '
    'En la de tipo IV no hay anticuerpos: son los linfocitos T los que lesionan el tejido. La docente pide no llamar «citotóxica» a la de tipo II, aunque algunos libros lo hagan, para no confundirla con la inmunidad celular: «citotóxica» queda para la IV.')
vf(HS, 'La penicilina, actuando como hapteno, puede producir los cuatro tipos de reacciones de hipersensibilidad.', True,
   'El fármaco libre es el que tiene acción farmacológica, pero unido a una proteína transportadora se vuelve inmunogénico y puede desencadenar cualquiera de los cuatro tipos.')
add('open', HS, '¿Todo efecto indeseado de un medicamento es una alergia? ¿Por qué importa la diferencia?',
    'No. Las reacciones adversas a medicamentos (RAM) se dividen en predecibles, que son la gran mayoría y están descritas en el prospecto (efectos secundarios, interacciones, cuestiones de absorción, distribución, metabolismo y eliminación), e impredecibles, alrededor del 15 %, que incluyen la idiosincrasia, la intolerancia, las pseudoalérgicas y, en una fracción todavía menor, las alérgicas. '
    'Importa porque mucha gente se declara alérgica por una RAM predecible: por ejemplo, alguien con un cuadro gastrointestinal fuerte por amoxicilina-clavulánico que después dice ser «alérgico a la penicilina». Eso deja afuera un grupo de antibióticos de primera elección y contribuye a la resistencia. Una alergia hay que estudiarla para afirmarla.')
mc(HS, 'Al administrar una droga nueva por primera vez a un grupo de pacientes, todos presentan una reacción inmediata con hipotensión. ¿Qué mecanismo de hipersensibilidad es el responsable?', ['Tipo I', 'Tipo II', 'Tipo III',
    'Ninguno: es una reacción adversa predecible'], 3,
    'La hipotensión tienta a pensar en histamina y tipo I, pero hay dos pistas en contra. Es la primera administración, y sin sensibilización previa no puede haber alergia. Y les pasa a todos los pacientes: es un efecto propio del fármaco, como la tos del enalapril.', ojo=OJQ)
mc(HS, 'Una persona que come mariscos desde hace años, tras una cazuela presenta dolor abdominal y diarrea. ¿Cuál es el diagnóstico más probable?', ['Alergia a los mariscos', 'Intolerancia al gluten',
    'Toxicidad alimentaria por mariscos en mal estado', 'Reacción pseudoalérgica'], 2,
    'Los años sin síntomas y una clínica que no es la de la histamina descartan la alergia, y los mariscos no tienen gluten.', ojo=OJQ)
mc(HS, 'Un paciente presenta plaquetopenia causada por un medicamento. ¿Qué tipo de hipersensibilidad es?', ['Tipo I', 'Tipo II', 'Tipo III', 'Tipo IV'], 1,
   'El daño se limita a un tipo celular, las plaquetas. Si fuera una reacción sistémica con vasculitis, sería de tipo III.', ojo=OJQ)
# ---------- Antitumoral (2026) y clases 6-8 (2021) ----------
vf(TU, 'Los macrófagos siempre combaten a los tumores.', False,
   'La docente los llama «un arma de doble filo»: según su estado de activación pueden matar células tumorales o favorecer el crecimiento tumoral, por ejemplo secretando TNF y otros factores.', src=SR21)
add('open', TU, '¿Por qué la respuesta inmune muchas veces no logra impedir el crecimiento de un tumor?',
    'Por tres motivos: la célula tumoral se parece mucho a la normal, así que es poco inmunógena; la velocidad de crecimiento y diseminación del tumor supera la capacidad del sistema inmune; y los tumores desarrollan mecanismos de evasión, como dejar de expresar el MHC I o el antígeno tumoral. '
    'El principal efector antitumoral es el linfocito T citotóxico CD8. Las NK matan sobre todo a las células que redujeron su MHC I.')
vf(TR, 'Hoy la principal causa de pérdida de los órganos trasplantados es el rechazo crónico.', True,
   'El agudo se controla bien con la inmunosupresión; el crónico no tiene cómo evitarse, y por eso pasó a ser la principal causa de fracaso. Por la misma razón los trasplantados toman inmunosupresores de por vida, salvo en el trasplante de médula ósea.', src=SR21)
vf(IZ, 'Cuando un esquema de vacunación se interrumpe, se reinicia desde la primera dosis.', False,
   'La docente lo repite: siempre, siempre se completa. Solo se reinicia, o se revacuna, en casos puntuales.', src=SR21)
vf(IZ, 'El polisacárido de una vacuna conjugada se une a una proteína para volverlo inmunogénico.', False,
   'La docente lo marca como trampa: el polisacárido ya es inmunogénico por sí solo. Se conjuga para que la respuesta sea T dependiente y genere memoria, porque «sin memoria no hay vacuna».', src=SR21)

n = len(items) - n0
json.dump(d, open(f'site/data/{K}.json', 'w'), ensure_ascii=False)
b = json.load(open('site/bank.json'))
for m in b['materias']:
    if m['key'] == K: m['n'] = len(items)
json.dump(b, open('site/bank.json', 'w'), ensure_ascii=False)
tt = [t['t'] for t in d['teoria']]; assert all(i['t'] in tt for i in items), [i['t'] for i in items if i['t'] not in tt]
for i in items:
    if i['k'] == 'mc': assert 0 <= i['c'] < len(i['o'])
print(f'+{n} → {len(items)}')
