# Farmacología I, parte C: adrenérgicos, AINEs, histamina/serotonina/migraña, respiratorio,
# digestivo, cardiovascular, hemostasia e hipolipemiantes, diabetes. Cierra la materia.
import json
K = 'farmaco1'
t = json.load(open('f1_teo.json')); T, teoria = t['T'], t['teoria']
SR = {
 'choi': 'Parciales de Farmacología I de la cátedra Choi, con respuestas («Parciales Choi Con RTA.docx» del Drive)',
 'kfp': 'Banco de preguntas resueltas «CHOI KUNFUPANDA RESPUESTAS.docx» (carpeta 27.Farmacologia I del Drive)',
 'cho': 'Choice por temas de Farmacología I («Farmaco choice por temas sin resolver.pdf», resuelto)',
 'fin': 'Examen final de Farmacología I, cátedra Choi, temas 1 y 2 («fin1.docx» y «fin1 (2).docx»)',
}
OJ_R = 'El enunciado salió del choice de la cátedra, que circula sin respuestas marcadas: la resolución es nuestra.'
OJ_F = 'El final circula sin las respuestas marcadas: la resolución es nuestra.'
items = json.load(open('f1_items_b.json'))['items']
def it(k, tk, src, q, **kw):
    x = {'id': f'f1-{len(items)+1:03d}', 'm': K, 'k': k, 't': T[tk], 'q': q, 'src': src}
    x.update(kw); x['t0'] = x['t']; items.append(x)

# ---------------- Adrenérgicos ----------------
it('mc', 'adr', SR['kfp'], 'El receptor alfa 1 es:',
   o=['Un receptor Gq', 'Un receptor Gi', 'Un canal iónico', 'Un receptor intracelular'], c=0, a='Gq',
   w='Activa fosfolipasa C, genera IP₃ y DAG y libera calcio: de ahí la vasoconstricción. El α2 es Gi y los β son Gs.')
it('vf', 'adr', SR['kfp'], 'La adrenalina inyectable aumenta la presión sistólica y disminuye la diastólica.',
   c=True, a='Verdadero',
   w='Sube la sistólica por el inotropismo β1 y baja la diastólica por la vasodilatación β2 en el músculo esquelético. La noradrenalina, que casi no toca β2, sube las dos.')
it('mc', 'adr', SR['kfp'], 'El shock anafiláctico se trata rápidamente con:',
   o=['Difenhidramina', 'Hidrocortisona', 'Adrenalina', 'Salbutamol'], c=2, a='Adrenalina',
   w='Es el antagonista fisiológico de la histamina: vasoconstricción α1, inotropismo β1 y broncodilatación β2 a la vez. Antihistamínicos y corticoides son coadyuvantes, nunca el primer paso.')
it('mc', 'adr', SR['kfp'], 'Fármaco inyectable que estimula beta 1 y dilata arteriolas renales, útil en el shock circulatorio:',
   o=['Adrenalina', 'Noradrenalina', 'Dopamina', 'Isoproterenol'], c=2, a='Dopamina',
   w='A dosis bajas predomina el efecto dopaminérgico renal y esplácnico; al subir la dosis aparecen el β1 y finalmente el α1.')
it('mc', 'adr', SR['kfp'], '¿Cuál de los siguientes NO es una catecolamina?',
   o=['Adrenalina', 'Noradrenalina', 'Efedrina', 'Dopamina'], c=2, a='Efedrina',
   w='No tiene el núcleo catecol. Además actúa de forma mixta: directa sobre el receptor e indirecta liberando noradrenalina. Por eso es activa por vía oral y la adrenalina no.')
it('mc', 'adr', SR['kfp'], '¿Cuál de los siguientes efectos NO es causado por el isoproterenol?',
   o=['Taquicardia', 'Aumento de la liberación de renina', 'Vasoconstricción', 'Broncodilatación'],
   c=2, a='Vasoconstricción',
   w='El isoproterenol es agonista β no selectivo puro: no toca receptores α, así que vasodilata (β2) en vez de vasoconstreñir.')
it('mc', 'adr', SR['kfp'], 'Señale el mecanismo de acción de la fenilefrina y de la nafazolina:',
   o=['Agonistas alfa 1', 'Antagonistas alfa 1', 'Agonistas beta 2', 'Antagonistas beta no selectivos'],
   c=0, a='Agonistas alfa 1',
   w='Por eso se usan como descongestivos nasales y midriáticos. El uso prolongado da congestión de rebote (rinitis medicamentosa).')
it('mc', 'adr', SR['kfp'], 'Señale el mecanismo de acción de la fentolamina y su uso terapéutico:',
   o=['Antagonista alfa no selectivo, usada en la crisis hipertensiva del feocromocitoma',
      'Agonista alfa 2 central, usada en la hipertensión', 'Antagonista beta 1 selectivo, usado en la angina',
      'Agonista beta 2, usado en el asma'], c=0, a='Antagonista α no selectivo; feocromocitoma',
   w='Es una imidazolina de bloqueo reversible. La fenoxibenzamina hace lo mismo pero de forma irreversible.')
it('mc', 'adr', SR['kfp'], 'La tamsulosina es:',
   o=['Agonista alfa 1', 'Antagonista alfa 1 con selectividad prostática', 'Antagonista beta 1', 'Agonista alfa 2'],
   c=1, a='Antagonista α1',
   w='Relaja el músculo liso prostático y del cuello vesical, por eso se usa en la hipertrofia benigna de próstata. Igual que doxazosina, terazosina y alfuzosina, su efecto adverso típico es la hipotensión ortostática de primera dosis.')
it('ms', 'adr', SR['kfp'], '¿Cuáles de estas opciones corresponden a los bloqueantes alfa 1 selectivos?',
   o=['Generan poca taquicardia refleja', 'Pueden producir hipotensión ortostática',
      'Se usan en la hipertrofia benigna de próstata', 'Un ejemplo es la doxazosina', 'Empeoran el perfil lipídico'],
   c=[0, 1, 2, 3], a='Todas menos la del perfil lipídico',
   w='Los α1 selectivos más bien mejoran el perfil lipídico; los que lo empeoran son los betabloqueantes no selectivos y las tiazidas.')
it('mc', 'adr', SR['kfp'], '¿Cuál de los siguientes betabloqueantes es beta 1 selectivo?',
   o=['Timolol', 'Propranolol', 'Carvedilol', 'Labetalol', 'Bisoprolol'], c=4, a='Bisoprolol',
   w='Atenolol, metoprolol, bisoprolol y nebivolol son cardioselectivos. Timolol y propranolol son no selectivos, y carvedilol y labetalol son duales (β más α1).')
it('mc', 'adr', SR['kfp'], 'Se conoce un betabloqueante muy selectivo que además activa la producción de óxido nítrico. ¿Cuál es?',
   o=['Nebivolol', 'Labetalol', 'Bisoprolol', 'Propranolol', 'Carvedilol'], c=0, a='Nebivolol')
it('vf', 'adr', SR['kfp'], 'El timolol es un betabloqueante no selectivo que se utiliza en la insuficiencia cardíaca.',
   c=False, a='Falso',
   w='Es no selectivo, pero su uso es tópico oftálmico en el glaucoma: baja la producción de humor acuoso. Los betabloqueantes con indicación en insuficiencia cardíaca son carvedilol, bisoprolol, metoprolol y nebivolol.')
it('mc', 'adr', SR['kfp'], 'Este fármaco producirá taquicardia si se interrumpe bruscamente su administración:',
   o=['Atenolol', 'Salbutamol', 'Nafazolina', 'Pilocarpina'], c=0, a='Atenolol',
   w='Es el efecto rebote por up-regulation de receptores β durante el bloqueo crónico. Por eso el tratamiento se suspende bajando la dosis en forma escalonada.')
it('vf', 'adr', SR['kfp'], 'El carvedilol 6,25 mg es el mejor betabloqueante para usar en embarazadas.',
   c=False, a='Falso',
   w='El de elección en el embarazo es el labetalol. Para la hipertensión del embarazo también se usan α-metildopa, hidralazina y antagonistas cálcicos.')
it('ms', 'adr', SR['kfp'], 'Sobre salbutamol y salmeterol, señalá lo correcto:',
   o=['Actúan sobre el receptor β2 del músculo liso bronquial', 'El receptor β2 es Gs y estimula la adenilato ciclasa',
      'El salbutamol es de inicio rápido y acción corta', 'El salmeterol es de acción prolongada',
      'El salmeterol sirve como rescate en la crisis asmática'], c=[0, 1, 2, 3], a='Todas menos la del rescate',
   w='El salmeterol tiene inicio lento y es agonista parcial: no sirve de rescate. Para la crisis va salbutamol; el formoterol, aunque es de acción prolongada, sí tiene inicio rápido.')
it('mc', 'adr', SR['kfp'], '¿Cuál de estos fármacos NO debe administrarse a un asmático porque empeora el cuadro?',
   o=['Salmeterol', 'Formoterol', 'Salbutamol', 'Propranolol'], c=3, a='Propranolol',
   w='Al bloquear los β2 bronquiales produce broncoconstricción. En un asmático, si hace falta un betabloqueante, se elige uno cardioselectivo y con cautela.')
it('mc', 'adr', SR['kfp'], 'Señale la opción correcta para la efedrina:',
   o=['Es un agonista exclusivamente directo', 'Es un agonista directo e indirecto, porque además libera noradrenalina',
      'Es un antagonista α1', 'Es un inhibidor de la MAO'], c=1, a='Agonista mixto, directo e indirecto')
it('ms', 'adr', SR['kfp'], 'Efectos adversos asociados al uso de agonistas β2 en el asma:',
   o=['Temblor', 'Taquicardia y arritmias', 'Hipopotasemia', 'Hiperglucemia', 'Glaucoma y cataratas'],
   c=[0, 1, 2, 3], a='Todas menos glaucoma y cataratas',
   w='Glaucoma y cataratas son efectos adversos de los corticoides, no de los β2. La hipopotasemia se produce porque el β2 mete potasio a la célula.')

# ---------------- AINEs ----------------
it('mc', 'aine', SR['kfp'], '¿A qué se debe el efecto preventivo de la aspirina sobre la trombosis vascular?',
   o=['A la falta de unión a proteínas', 'A la inhibición irreversible de ambas isoformas de la COX por acetilación',
      'A la inhibición irreversible por metilación', 'A que inhibe la tromboxano sintetasa plaquetaria más que la prostaciclina sintetasa endotelial'],
   c=1, a='Inhibición irreversible de la COX por acetilación',
   w='La clave de por qué funciona a dosis bajas es que la plaqueta no tiene núcleo: no puede volver a sintetizar COX, así que queda inhibida toda su vida (7 a 10 días), mientras que el endotelio sí repone la enzima.')
it('mc', 'aine', SR['kfp'], 'Los efectos adversos gástricos de los AINEs se deben principalmente a:',
   o=['Inhibición de la COX-1', 'Inhibición de la COX-2', 'Inhibición de la lipooxigenasa', 'Bloqueo de receptores H2'],
   c=0, a='Inhibición de la COX-1',
   w='La COX-1 produce las prostaglandinas que mantienen el moco, el bicarbonato y el flujo de la mucosa. A eso se suma el atrapamiento ácido: el AINE, que es un ácido débil, se neutraliza en el estómago, atraviesa la membrana y queda atrapado dentro de la célula de la mucosa.')
it('mc', 'aine', SR['kfp'], '¿Qué nombre recibe el efecto adverso grave y raro que aparece en niños y desaconseja usar aspirina como antifebril?',
   o=['Síndrome de Reye', 'Síndrome de Stevens-Johnson', 'Síndrome serotoninérgico', 'Síndrome de Lyell'],
   c=0, a='Síndrome de Reye',
   w='Encefalopatía con degeneración grasa del hígado, asociada al uso de aspirina durante infecciones virales en la infancia.')
it('mc', 'aine', SR['kfp'], '¿Cuál de estos AINEs es un inhibidor altamente selectivo de la COX-2?',
   o=['Indometacina', 'Celecoxib', 'Naproxeno', 'Piroxicam'], c=1, a='Celecoxib',
   w='Todos los que terminan en «-coxib». El meloxicam es preferencial por COX-2, pero no altamente selectivo.')
it('ms', 'aine', SR['kfp'], 'Sobre los inhibidores selectivos de la COX-2 frente al resto de los AINEs, señalá lo correcto:',
   o=['Tienen menor riesgo de lesión de la mucosa gastrointestinal', 'No tienen efecto antiagregante plaquetario',
      'Su eficacia analgésica y antiinflamatoria es similar', 'Sirven para la profilaxis antitrombótica en pacientes que no toleran la aspirina',
      'No afectan la función renal'], c=[0, 1, 2], a='Las tres primeras',
   w='Justamente por no ser antiagregantes no reemplazan a la aspirina en la prevención cardiovascular, y además la COX-2 es constitutiva en el riñón, así que el daño renal se mantiene.')
it('mc', 'aine', SR['kfp'], '¿Cuál es el único AINE que prácticamente no tiene acción antiinflamatoria?',
   o=['Paracetamol', 'Ibuprofeno', 'Diclofenac', 'Naproxeno'], c=0, a='Paracetamol',
   w='Es buen analgésico y antipirético, pero en el foco inflamatorio periférico, con peróxidos altos, casi no inhibe la COX. Tampoco es antiagregante, y por eso es el único que se puede asociar a otro AINE. Su intoxicación se trata con N-acetilcisteína.')
it('mc', 'aine', SR['kfp'], 'A nivel uterino, los AINEs provocan:',
   o=['Aumento de la motilidad uterina', 'Disminución de la motilidad uterina, con retraso del trabajo de parto',
      'Disminución del riesgo de sangrado uterino durante el parto', 'No tienen efecto sobre el útero grávido'],
   c=1, a='Disminuyen la motilidad y retrasan el trabajo de parto',
   w='Al bloquear las prostaglandinas uterinas. En el tercer trimestre además hay riesgo de cierre precoz del ductus arterioso del feto.')
it('mc', 'aine', SR['kfp'], '¿Cuál de las siguientes opciones NO es un factor de riesgo de complicación gastrointestinal severa por AINEs?',
   o=['Uso de glucocorticoides', 'Edad avanzada', 'Dosis administrada', 'Sexo', 'Antecedente de úlcera'],
   c=3, a='El sexo',
   w='Tampoco cambia el riesgo la vía de administración: el daño es sistémico, por inhibición de prostaglandinas, así que un AINE inyectable también ulcera.')
it('mc', 'aine', SR['kfp'], 'Uno de los AINEs, el más analgésico del grupo, no debe administrarse por más de 5 días por riesgo de ulceración y sangrado. ¿Cuál es?',
   o=['Ketorolac', 'Ibuprofeno', 'Paracetamol', 'Meloxicam'], c=0, a='Ketorolac')
it('mc', 'aine', SR['kfp'], '¿Qué productos se logra inhibir al bloquear la ciclooxigenasa?',
   o=['Leucotrienos', 'Prostanoides (prostaglandinas, prostaciclina y tromboxanos)', 'Ácido araquidónico', 'Histamina'],
   c=1, a='Los prostanoides',
   w='Los leucotrienos vienen de la vía de la lipooxigenasa y no se tocan con un AINE: por eso en algunos asmáticos la inhibición de la COX desvía el araquidónico hacia leucotrienos y desencadena broncoespasmo.')
it('mc', 'aine', SR['kfp'], 'El misoprostol protege de los efectos gástricos de los AINEs porque:',
   o=['Es un análogo de PGE1 que aumenta moco y bicarbonato, mejora el flujo mucoso y reduce la secreción ácida',
      'Bloquea el receptor H2', 'Inhibe irreversiblemente la bomba de protones', 'Forma una barrera física sobre la úlcera'],
   c=0, a='Análogo de PGE1: repone lo que el AINE suprimió',
   w='Está contraindicado en el embarazo porque estimula contracciones uterinas, y su efecto adverso más frecuente es la diarrea.')
it('mc', 'aine', SR['kfp'], 'Elegí la opción correcta sobre el mecanismo de acción de los glucocorticoides:',
   o=['Actúan sobre receptores de membrana plasmática', 'Estimulan directamente enzimas citoplasmáticas',
      'Estimulan o inhiben la transcripción y la traducción de genes', 'Inhiben la síntesis de prostaglandinas a nivel de la COX'],
   c=2, a='Modifican la transcripción génica',
   w='Se unen a un receptor intracelular y el complejo entra al núcleo. Inducen anexina-1, que inhibe la fosfolipasa A2, así que frenan las dos vías del araquidónico, no solo la de la COX.')
it('mc', 'aine', SR['fin'], '¿Cuál de las siguientes opciones NO corresponde a un efecto adverso del uso de corticoides?', ojo=OJ_F,
   o=['Osteoporosis', 'Inmunosupresión', 'Glaucoma y cataratas', 'Hiperglucemia', 'Hiperpotasemia'],
   c=4, a='Hiperpotasemia',
   w='Por su efecto mineralocorticoide retienen sodio y agua y eliminan potasio: dan hipopotasemia, no lo contrario.')

# ---------------- Histamina, serotonina y migraña ----------------
it('mc', 'his', SR['choi'], 'Señale la opción correcta respecto a la histamina:',
   o=['La estimulación H2 provoca insomnio', 'La clorfeniramina es un antihistamínico H1 de segunda generación',
      'La estimulación H1 se asocia a alerta y sensación de saciedad', 'La ranitidina es un bloqueante H1 selectivo'],
   c=2, a='La estimulación H1 da alerta, menos apetito y saciedad',
   w='El insomnio es efecto H1, no H2; la clorfeniramina es de primera generación (sedante); y la ranitidina bloquea H2.')
it('mc', 'his', SR['kfp'], 'Marque la opción INCORRECTA respecto a los antagonistas H1 de última generación:',
   o=['No atraviesan la barrera hematoencefálica, por lo que no dan sueño', 'La desloratadina deriva de la loratadina',
      'La levocetirizina es la forma levógira de la cetirizina', 'La hidroxicina es un ejemplo de este grupo'],
   c=3, a='La hidroxicina es de este grupo (es incorrecto)',
   w='La hidroxicina es de primera generación: sedante y con efectos anticolinérgicos. De hecho se usa justamente por su efecto sedante y antipruriginoso.')
it('mc', 'his', SR['kfp'], '¿Qué fármaco impide la degranulación de los mastocitos y con eso la liberación de histamina?',
   o=['Cromoglicato de sodio', 'Loratadina', 'Ranitidina', 'Montelukast'], c=0, a='Cromoglicato de sodio',
   w='Es profiláctico: no sirve una vez desencadenada la crisis.')
it('mc', 'his', SR['choi'], 'Con respecto a la histamina, señale la respuesta correcta:',
   o=['Es un autacoide y puede actuar como neurotransmisor', 'Disminuye las secreciones gástricas',
      'Provoca broncodilatación', 'Disminuye la permeabilidad vascular'], c=0, a='Es un autacoide y también neurotransmisor',
   w='Aumenta la secreción gástrica (H2), produce broncoconstricción y aumenta la permeabilidad vascular (H1), que es lo que genera el habón y el edema.')
it('mc', 'his', SR['kfp'], '¿Sobre qué receptor actúa el LSD para provocar alucinaciones?',
   o=['5-HT1A', '5-HT2A', '5-HT3', '5-HT4'], c=1, a='5-HT2A')
it('mc', 'his', SR['fin'], 'En relación al uso de triptanos en la migraña, señale la opción verdadera:', ojo=OJ_F,
   o=['El antecedente coronario no contraindica su uso', 'Son efectivos para el tratamiento de la migraña crónica',
      'No generan ninguna alteración de la presión arterial',
      'El síndrome serotoninérgico puede observarse con el uso concomitante de antidepresivos',
      'Pueden usarse en el embarazo porque no afectan al feto'],
   c=3, a='Sí: con antidepresivos serotoninérgicos puede aparecer síndrome serotoninérgico',
   w='Son agonistas 5-HT1B/1D y vasoconstrictores: están contraindicados en enfermedad coronaria y cerebrovascular, pueden subir la presión y no se usan en el embarazo. '
     'Sirven para el ataque agudo, no para prevenir la migraña crónica.')
it('mc', 'his', SR['fin'], '¿Cuál de las siguientes afirmaciones es correcta en relación a los derivados ergóticos?', ojo=OJ_F,
   o=['La ergonovina es un ejemplo con aplicación clínica en la migraña',
      'La fibrosis inflamatoria solo se observa con uso prolongado',
      'Su mecanismo de acción es la vasoconstricción por estimulación alfa',
      'Se recomiendan en las migrañas con aura'],
   c=2, a='Vasoconstricción por estimulación alfa',
   w='La ergonovina es uterotónica, no antimigrañosa; el uso se limita a la migraña moderada a severa que no responde a otros fármacos, y no se recomiendan en la migraña con aura por el riesgo isquémico.')
it('mc', 'his', SR['kfp'], 'Señale la opción INCORRECTA respecto a la migraña:',
   o=['La dieta es un factor desencadenante', 'La migraña sin aura es la menos frecuente',
      'Los síntomas positivos del aura incluyen los visuales', 'Los agonistas serotoninérgicos son efectivos en el ataque agudo'],
   c=1, a='Que la migraña sin aura sea la menos frecuente (es incorrecto)',
   w='La migraña sin aura, o común, es la más frecuente.')

# ---------------- Respiratorio ----------------
it('mc', 'resp', SR['fin'], '¿Cuál de los siguientes fármacos usados en el asma NO produce broncodilatación?', ojo=OJ_F,
   o=['Agonistas β2', 'Teofilinas', 'Antimuscarínicos', 'Glucocorticoides'], c=3, a='Los glucocorticoides',
   w='Son el antiinflamatorio de base: bajan la inflamación y la hiperreactividad, pero no relajan el músculo liso.')
it('mc', 'resp', SR['fin'], 'Señale el mecanismo de acción de las metilxantinas (teofilina):', ojo=OJ_F,
   o=['Estimulan receptores β1', 'Bloquean receptores muscarínicos', 'Inhiben la fosfodiesterasa y antagonizan receptores de adenosina',
      'Inhiben la transcripción de genes'], c=2, a='Inhiben fosfodiesterasa y antagonizan la adenosina',
   w='Al inhibir la fosfodiesterasa sube el AMPc y el músculo liso se relaja. Tienen rango terapéutico estrecho: hay que vigilar arritmias y convulsiones.')
it('mc', 'resp', SR['fin'], '¿Cuál de estos glucocorticoides NO es de uso inhalatorio en el asma?', ojo=OJ_F,
   o=['Budesonide', 'Fluticasona', 'Hidrocortisona', 'Beclometasona', 'Mometasona'], c=2, a='Hidrocortisona')
it('mc', 'resp', SR['fin'], 'Marque la opción correcta en relación a la fluticasona:', ojo=OJ_F,
   o=['Se asocia a salbutamol en la crisis asmática', 'Es un corticoide de acción broncodilatadora',
      'Es un antileucotrieno', 'Se asocia a salmeterol en el tratamiento crónico del asma'],
   c=3, a='Se asocia a salmeterol en el tratamiento crónico',
   w='Es la combinación clásica de mantenimiento: corticoide inhalado más β2 de acción prolongada. El LABA nunca va solo.')
it('mc', 'resp', SR['fin'], 'Señale el mecanismo de acción del zafirlukast:', ojo=OJ_F,
   o=['Inhibe la 5-lipooxigenasa', 'Es antagonista de los receptores de leucotrienos (LTD4)',
      'Estabiliza la membrana del mastocito', 'Es agonista de receptores de leucotrienos'],
   c=1, a='Antagonista del receptor de LTD4',
   w='Igual que el montelukast. El que inhibe la 5-lipooxigenasa es el zileutón.')
it('mc', 'resp', SR['fin'], '¿Cuál de los siguientes agonistas β2 es de acción prolongada?', ojo=OJ_F,
   o=['Fenoterol', 'Salbutamol', 'Terbutalina', 'Formoterol', 'Ipratropio'], c=3, a='Formoterol',
   w='El ipratropio ni siquiera es β2: es un antimuscarínico inhalado.')
it('mc', 'resp', SR['fin'], 'Marque la opción correcta en relación al salbutamol:', ojo=OJ_F,
   o=['Agonista β2 de acción lenta', 'Se emplea en terapia crónica asociado a fluticasona',
      'Es el fármaco de primera elección en la crisis asmática', 'Es antagonista β2'],
   c=2, a='Es el de primera elección en la crisis asmática',
   w='Es agonista β2 de inicio rápido (menos de 5 minutos) y acción corta (3 a 6 horas). En la terapia crónica el que se asocia al corticoide es un β2 de acción prolongada, no el salbutamol.')

# ---------------- Digestivo ----------------
it('mc', 'dig', SR['choi'], 'Señale el mecanismo de acción de la mosaprida:',
   o=['Agonista 5-HT3', 'Antagonista D2', 'Antagonista D2 y agonista 5-HT4', 'Antagonista 5-HT3', 'Agonista 5-HT4'],
   c=4, a='Agonista 5-HT4',
   w='A diferencia de la metoclopramida, no bloquea D2, así que no da síndrome extrapiramidal ni hiperprolactinemia.')
it('mc', 'dig', SR['choi'], '¿Qué fármaco puede ocasionar hiperprolactinemia y síndrome extrapiramidal como efectos adversos?',
   o=['Tegaserod', 'Ondansetrón', 'Cisaprida', 'Mosaprida', 'Metoclopramida'], c=4, a='Metoclopramida',
   w='Por bloqueo de receptores D2 centrales. Es la misma razón por la que un paciente con gastroparesia diabética tratado un año puede consultar por ginecomastia.')
it('mc', 'dig', SR['choi'], 'Señale el mecanismo de acción del sucralfato:',
   o=['Inhibe irreversiblemente la bomba H+/K+ ATPasa', 'Es un protector de la mucosa gástrica',
      'Bloquea el receptor H2', 'Es un laxante osmótico', 'Es un antiácido'], c=1, a='Protector de la mucosa',
   w='En medio ácido se polimeriza y forma un gel adherente sobre el lecho de la úlcera. Como necesita acidez para activarse, darlo junto con un IBP o un antiácido le baja la eficacia.')
it('mc', 'dig', SR['choi'], 'Una paciente de 35 años con dolor epigástrico y pirosis tiene biopsia positiva para Helicobacter pylori. ¿Cuál es la mejor elección?',
   o=['Claritromicina + lansoprazol + amoxicilina', 'Metronidazol + esomeprazol + sucralfato',
      'Famotidina + claritromicina + lansoprazol', 'Amoxicilina + famotidina + pantoprazol'],
   c=0, a='Claritromicina + lansoprazol + amoxicilina',
   w='El esquema de erradicación es un inhibidor de la bomba más dos antibióticos. El IBP además sube el pH, lo que potencia la acción de los antibióticos.')
it('mc', 'dig', SR['choi'], 'Una mujer de 32 años con embarazo de 12 semanas consulta por pirosis. ¿Cuál de los siguientes está contraindicado?',
   o=['Omeprazol', 'Sucralfato', 'Metoclopramida', 'Ranitidina', 'Misoprostol'], c=4, a='Misoprostol',
   w='Es un análogo de prostaglandina: estimula contracciones uterinas y puede provocar un aborto.')
it('mc', 'dig', SR['choi'], 'Una paciente de 24 años con osteosarcoma cursa su primer ciclo de quimioterapia con metotrexato y tiene náuseas y vómitos. '
   '¿Cuál es el fármaco más indicado?',
   o=['Domperidona', 'Mosaprida', 'Ondansetrón', 'Metoclopramida', 'Clorfeniramina'], c=2, a='Ondansetrón',
   w='Es antagonista 5-HT3, el grupo de elección para el vómito inducido por quimioterapia, que se dispara justamente por liberación de serotonina desde las células enterocromafines.')
it('mc', 'dig', SR['choi'], '¿Cuál de los siguientes fármacos ejerce su efecto laxante estimulando la mucosa colónica?',
   o=['Vaselina líquida', 'Docusato sódico', 'Lactulosa', 'Sorbitol', 'Bisacodilo'], c=4, a='Bisacodilo',
   w='Lactulosa y sorbitol son osmóticos, la vaselina lubrica y el docusato es surfactante.')
it('mc', 'dig', SR['choi'], 'Los fármacos inhibidores de la bomba de protones administrados por vía oral:',
   o=['Neutralizan el ácido clorhídrico', 'Tiñen las heces de negro', 'Bloquean receptores histaminérgicos',
      'Requieren cubierta entérica'], c=3, a='Requieren cubierta entérica',
   w='Son prodrogas ácido-lábiles: si se degradaran en el estómago no llegarían a activarse en el canalículo de la célula parietal. Las heces negras las da el bismuto.')
it('open', 'dig', SR['choi'], 'Explicá las diferencias en la acción antisecretoria de ranitidina y omeprazol.',
   a='La ranitidina es un antagonista competitivo y reversible del receptor H2 de la célula parietal: baja la secreción basal y nocturna y la inducida por histamina, alimentos y distensión gástrica, '
     'con una reducción del orden del 70 % y potencia menor que la de un IBP. El omeprazol es una prodroga que se activa en medio ácido dentro del canalículo, se convierte en sulfenamida reactiva y se une '
     'en forma covalente a la H+/K+-ATPasa: la inhibición es irreversible y dura hasta que la célula sintetiza bombas nuevas, mucho más que su vida media de media a tres horas. '
     'Por eso el omeprazol es más potente y más prolongado, y por eso el orden de eficacia antisecretoria es pirenzepina < ranitidina < omeprazol.')

# ---------------- Cardiovascular ----------------
it('mc', 'cv', SR['cho'], 'Las siguientes drogas pertenecen a grupos de primera línea en el tratamiento de la hipertensión arterial, excepto:', ojo=OJ_R,
   o=['Telmisartán', 'Hidroclorotiazida', 'Ramipril', 'Propranolol', 'Amlodipina'], c=3, a='Propranolol',
   w='Los cuatro grupos de primera línea son tiazidas, IECA, ARA II y antagonistas cálcicos. Los betabloqueantes quedaron para indicaciones concretas: cardiopatía isquémica, insuficiencia cardíaca y arritmias.')
it('mc', 'cv', SR['cho'], '¿Cuál de las siguientes afirmaciones es verdadera?', ojo=OJ_R,
   o=['Los bloqueantes alfa periféricos son de primera línea en la HTA', 'Los ARA II bloquean los receptores AT2',
      'La acetazolamida es de uso frecuente en la HTA', 'Los diuréticos de asa pueden producir hiperkalemia', 'Ninguna es correcta'],
   c=4, a='Ninguna es correcta',
   w='Los ARA II bloquean AT1, no AT2; los diuréticos de asa producen hipokalemia; la acetazolamida casi no se usa como antihipertensivo; y los α-bloqueantes no son de primera línea.')
it('mc', 'cv', SR['cho'], '¿Cuál de los siguientes antihipertensivos tiene contraindicación absoluta en el embarazo?', ojo=OJ_R,
   o=['Alfa-metildopa', 'Enalapril', 'Hidroclorotiazida', 'Labetalol', 'Amlodipina'], c=1, a='Enalapril',
   w='IECA y ARA II son teratogénicos: dan oligohidramnios, daño renal fetal e hipoplasia de cráneo. En el embarazo se usan α-metildopa, labetalol, hidralazina y antagonistas cálcicos.')
it('mc', 'cv', SR['cho'], '¿Cuál de los siguientes efectos adversos NO corresponde a los IECA?', ojo=OJ_R,
   o=['Hipotensión', 'Hiperkalemia', 'Tos', 'Hiperglucemia', 'Angioedema'], c=3, a='Hiperglucemia',
   w='La tos y el angioedema se explican por la acumulación de bradiquinina, que el IECA impide inactivar. Los IECA más bien mejoran la sensibilidad a la insulina.')
it('mc', 'cv', SR['cho'], 'Indique el mecanismo de acción de la clortalidona:', ojo=OJ_R,
   o=['Inhibición del canal ROMK', 'Inhibición del cotransportador Na+/Cl− del túbulo contorneado distal',
      'Inhibición del cotransportador Na+/K+/2Cl− del asa de Henle', 'Inhibición del receptor de mineralocorticoides'],
   c=1, a='Inhibe el cotransportador Na/Cl del túbulo contorneado distal',
   w='Es una tiazida, y la de acción más prolongada del grupo. La indapamida también es del grupo de las tiazidas.')
it('mc', 'cv', SR['cho'], '¿Cuál de las siguientes combinaciones NO está indicada en el tratamiento de la hipertensión arterial?', ojo=OJ_R,
   o=['ARA II + diurético tiazídico', 'Diurético tiazídico + IECA', 'Antagonista cálcico + diurético tiazídico',
      'Antagonista cálcico + IECA', 'IECA + ARA II'], c=4, a='IECA + ARA II',
   w='Doble bloqueo del eje renina-angiotensina: no agrega beneficio y aumenta hiperkalemia, hipotensión y deterioro renal.')
it('mc', 'cv', SR['cho'], '¿Cuál es el fármaco de elección en un paciente con hipertensión arterial resistente?', ojo=OJ_R,
   o=['Alfabloqueante', 'Betabloqueante', 'Hidralazina', 'Antagonista del receptor de mineralocorticoides', 'Clonidina'],
   c=3, a='Espironolactona (antagonista del receptor de mineralocorticoides)')
it('mc', 'cv', SR['cho'], 'En un paciente con diabetes e hipertensión, ¿cuál sería de elección para retrasar además la progresión de la nefropatía diabética?', ojo=OJ_R,
   o=['Diurético tiazídico', 'Betabloqueante', 'Inhibidor de la ECA', 'Antagonista cálcico', 'Alfabloqueante'],
   c=2, a='IECA',
   w='Dilata preferentemente la arteriola eferente, baja la presión intraglomerular y reduce la proteinuria.')
it('mc', 'cv', SR['cho'], '¿Cuál de estos antihipertensivos genera edemas maleolares como efecto adverso?', ojo=OJ_R,
   o=['Losartán', 'Hidroclorotiazida', 'Bisoprolol', 'Doxazosina', 'Amlodipina'], c=4, a='Amlodipina',
   w='Es un efecto de clase de las dihidropiridinas: vasodilatan la arteriola y aumentan la presión capilar.')
it('mc', 'cv', SR['cho'], '¿Cuál de estas drogas antihipertensivas es vasodilatador arterial y venoso?', ojo=OJ_R,
   o=['Doxazosina', 'Clonidina', 'Indapamida', 'Hidralazina', 'Nitroprusiato de sodio'],
   c=4, a='Nitroprusiato de sodio',
   w='La hidralazina es vasodilatador arterial puro. El nitroprusiato se usa por vía intravenosa en la emergencia hipertensiva.')
it('mc', 'cv', SR['cho'], 'Entre los efectos adversos frecuentes de los diuréticos están los siguientes, excepto:', ojo=OJ_R,
   o=['Calambres musculares', 'Anemia hemolítica', 'Dislipemia', 'Hiperglucemia', 'Hiperuricemia'],
   c=1, a='Anemia hemolítica')
it('mc', 'cv', SR['cho'], 'Con respecto a la digoxina, señale la respuesta correcta:', ojo=OJ_R,
   o=['Es droga de primera línea en la insuficiencia cardíaca con fracción de eyección reducida',
      'Tiene rango terapéutico amplio y seguro', 'Es inotrópico positivo pero no cardiotónico',
      'Desplaza la curva presión-volumen hacia arriba y a la izquierda',
      'El potasio estimula su unión a la bomba Na/K y mejora su acción'],
   c=3, a='Desplaza la curva presión-volumen hacia arriba y a la izquierda',
   w='Tiene rango terapéutico estrecho y ya no es de primera línea. Y el potasio compite con la digoxina por la bomba: la hipopotasemia favorece la intoxicación, no al revés.')
it('mc', 'cv', SR['cho'], 'Señale el mecanismo de acción de la milrinona:', ojo=OJ_R,
   o=['Activa la fosfodiesterasa III', 'Sensibiliza la troponina C', 'Activa canales de potasio vasculares',
      'Inhibe la fosfodiesterasa III: inotrópico positivo y vasodilatador', 'Es vasodilatador directo arterial y venoso'],
   c=3, a='Inhibe la fosfodiesterasa III',
   w='Sube el AMPc en el miocardio y en el músculo liso vascular: inodilatador. El sensibilizador de la troponina C es el levosimendán.')

# ---------------- Hemostasia e hipolipemiantes ----------------
it('mc', 'hem', SR['cho'], '¿Cuál es el mecanismo de acción de las heparinas de bajo peso molecular?', ojo=OJ_R,
   o=['Inhibición directa del factor IIa', 'Inhibición indirecta de los factores IIa y Xa',
      'Inhibición de la síntesis de vitamina K', 'Inhibición directa del factor Xa', 'Inhibición indirecta del factor Xa'],
   c=4, a='Inhibición indirecta y preferente del factor Xa',
   w='Indirecta porque necesitan a la antitrombina III. La heparina no fraccionada, al ser más larga, inhibe además al IIa (trombina).')
it('mc', 'hem', SR['cho'], '¿Cuál de los siguientes factores de coagulación NO se ve afectado por la warfarina?', ojo=OJ_R,
   o=['II', 'IX', 'VII', 'V', 'X'], c=3, a='El factor V',
   w='Los dependientes de vitamina K son el II, VII, IX y X, más las proteínas C y S.')
it('ms', 'hem', SR['cho'], 'Sobre los anticoagulantes orales clásicos (warfarina, acenocumarol), señalá lo correcto:', ojo=OJ_R,
   o=['Inhiben la vitamina K epóxido reductasa', 'Se controlan con el RIN', 'Su antídoto es la vitamina K',
      'El efecto depende de la vida media de los factores y no de la dosis inicial',
      'Logran anticoagulación eficaz en 48 horas'], c=[0, 1, 2, 3], a='Todas menos las 48 horas',
   w='El efecto máximo aparece a las 48-72 horas y hace falta cerca de una semana para una anticoagulación eficaz, porque primero tienen que consumirse los factores ya circulantes.')
it('mc', 'hem', SR['cho'], '¿Cuál de los siguientes anticoagulantes inhibe DIRECTAMENTE la trombina?', ojo=OJ_R,
   o=['Fondaparinux', 'Acenocumarol', 'Rivaroxabán', 'Dabigatrán', 'Warfarina'], c=3, a='Dabigatrán',
   w='Rivaroxabán y apixabán inhiben directamente el factor Xa, y el fondaparinux lo hace en forma indirecta, vía antitrombina.')
it('mc', 'hem', SR['cho'], 'Señale la asociación INCORRECTA:', ojo=OJ_R,
   o=['Heparina no fraccionada — antídoto: sulfato de protamina', 'Warfarina — antídoto: vitamina K',
      'Heparina no fraccionada — control: tiempo de protrombina (Quick)', 'Warfarina — control: RIN',
      'Heparina de bajo peso molecular — control: actividad anti-factor Xa'],
   c=2, a='La heparina no fraccionada se controla con el KPTT, no con el Quick')
it('mc', 'hem', SR['cho'], '¿Cuál es el mecanismo de acción del tirofibán?', ojo=OJ_R,
   o=['Aumenta los niveles de AMPc', 'Bloquea el receptor P2Y12', 'Antagoniza el receptor GP IIb/IIIa',
      'Es agonista del receptor de tromboxano A2'], c=2, a='Antagonista del receptor GP IIb/IIIa',
   w='Bloquea la vía final común de la agregación, la que une plaquetas entre sí por fibrinógeno.')
it('mc', 'hem', SR['cho'], 'Señale la opción correcta en relación al clopidogrel:', ojo=OJ_R,
   o=['Es antagonista del receptor IIb/IIIa', 'Bloquea el receptor P2Y12 en forma irreversible',
      'Aumenta el AMPc plaquetario', 'No genera metabolitos con actividad farmacológica'],
   c=1, a='Bloqueo irreversible del receptor P2Y12 del ADP',
   w='Es una prodroga: necesita activarse por el citocromo P450, y por eso hay pacientes malos respondedores según su genotipo CYP2C19.')
it('mc', 'hem', SR['cho'], '¿Cuál de los siguientes sería el más indicado para tratar una hipertrigliceridemia?', ojo=OJ_R,
   o=['Rosuvastatina', 'Atorvastatina', 'Ezetimibe', 'Fenofibrato', 'Inhibidor de PCSK9'], c=3, a='Fenofibrato',
   w='Los fibratos son agonistas PPAR-α: estimulan la lipoproteinlipasa y bajan triglicéridos mucho más que una estatina.')
it('mc', 'hem', SR['cho'], 'Marque la opción correcta respecto a las estatinas:', ojo=OJ_R,
   o=['Pueden aumentar la CPK', 'Pueden aumentar la fosfatasa alcalina', 'Pueden aumentar la amilasa', 'Ninguna es correcta'],
   c=0, a='Pueden aumentar la CPK',
   w='Por miopatía, que en el extremo llega a rabdomiólisis. También pueden elevar transaminasas. El riesgo sube al combinarlas con fibratos.')
it('mc', 'hem', SR['cho'], '¿Cuál es el mecanismo de acción del ezetimibe?', ojo=OJ_R,
   o=['Inhibe la absorción intestinal de colesterol', 'Inhibe la HMG-CoA reductasa', 'Activa PPAR-α', 'Inhibe PCSK9'],
   c=0, a='Inhibe la absorción intestinal de colesterol',
   w='Se usa combinado con estatinas cuando con la estatina sola no se llega al objetivo de LDL.')

# ---------------- Diabetes ----------------
it('mc', 'met', SR['cho'], 'Señale cuál corresponde al mecanismo de acción de la metformina:', ojo=OJ_R,
   o=['Disminuye la captación periférica de glucosa', 'Estimula la AMP-quinasa hepática y muscular',
      'Aumenta la expresión génica de enzimas lipogénicas', 'Estimula la gluconeogénesis'],
   c=1, a='Estimula la AMP-quinasa hepática y muscular',
   w='Baja la gluconeogénesis hepática y mejora la sensibilidad periférica a la insulina. Es la primera elección en la insulinorresistencia y su efecto adverso grave, raro, es la acidosis láctica.')
it('mc', 'met', SR['cho'], '¿Cuál de los siguientes antidiabéticos estimula la secreción de insulina de forma dependiente de la glucemia?', ojo=OJ_R,
   o=['Pioglitazona', 'Metformina', 'Vildagliptina', 'Repaglinida', 'Glimepirida'], c=2, a='Vildagliptina',
   w='Los inhibidores de DPP-4 y los agonistas GLP-1 actúan por la vía de las incretinas, que solo funciona con glucemia alta: por eso casi no dan hipoglucemia. '
     'Sulfonilureas y meglitinidas liberan insulina pase lo que pase con la glucemia, y ahí sí hay riesgo.')
it('mc', 'met', SR['cho'], 'Un hombre de 45 años con diabetes tipo 2 llega a urgencias con sudoración, mareo, palpitaciones y temblor. '
   'Si se relacionan con un medicamento, ¿cuál es el agente más probable?', ojo=OJ_R,
   o=['Pioglitazona', 'Metformina', 'Canagliflozina', 'Glibenclamida', 'Acarbosa'], c=3, a='Glibenclamida',
   w='Es una sulfonilurea: libera insulina independientemente de la glucemia y es la causa típica de hipoglucemia entre los antidiabéticos orales.')
it('mc', 'met', SR['cho'], '¿Cuál de los siguientes antidiabéticos es capaz de reducir la presión arterial?', ojo=OJ_R,
   o=['Acarbosa', 'Repaglinida', 'Glimepirida', 'Dapagliflozina', 'Insulina'], c=3, a='Dapagliflozina',
   w='Los inhibidores de SGLT2 aumentan la glucosuria y la natriuresis: bajan peso y presión arterial, y además tienen beneficio cardio y renoprotector.')
it('mc', 'met', SR['cho'], '¿Cuál de las siguientes NO corresponde a un efecto adverso de las tiazolidinedionas?', ojo=OJ_R,
   o=['Aumento de la hemoglobina', 'Retención de líquidos', 'Mayor riesgo de fracturas en mujeres',
      'Mayor riesgo de infarto con rosiglitazona'], c=0, a='El aumento de la hemoglobina',
   w='Al revés: por la retención de líquidos producen hemodilución y la hemoglobina baja.')
it('mc', 'met', SR['cho'], '¿Cuál de las siguientes combinaciones de insulinas es la indicada para la diabetes tipo 1?', ojo=OJ_R,
   o=['Degludec + aspártica', 'Glulisina + lispro', 'Detemir + glargina', 'Aspártica + glulisina'],
   c=0, a='Degludec + aspártica: una basal más una rápida',
   w='Combinar dos basales entre sí (detemir + glargina) o dos rápidas entre sí (lispro + glulisina) no tiene sentido: el esquema es basal-bolo.')
it('mc', 'met', SR['cho'], 'La insulina produce los siguientes efectos, excepto:', ojo=OJ_R,
   o=['Incrementa la síntesis de glucógeno en hígado y músculo', 'Disminuye la gluconeogénesis',
      'Incrementa la glucogenólisis', 'Incrementa la síntesis de triglicéridos en el adipocito'],
   c=2, a='Incrementar la glucogenólisis',
   w='La insulina es anabólica: inhibe la glucogenólisis. La que la estimula es el glucagón.')

data = {'key': K, 'items': items, 'teoria': teoria, 'exams': [], 'lessons': {}}
json.dump(data, open(f'site/data/{K}.json', 'w'), ensure_ascii=False)
b = json.load(open('site/bank.json'))
b['materias'] = [m for m in b['materias'] if m['key'] != K]
b['materias'].append({'key': K, 'nombre': 'Farmacología I', 'corto': 'Farmacología I', 'color': '#ef6c00',
                      'n': len(items), 'anio': 4, 'nplan': 27, 'nt': len(teoria)})
for x in b['plan']:
    if x['n'] == 27: x['key'] = K
json.dump(b, open('site/bank.json', 'w'), ensure_ascii=False)
p = json.load(open('site/pref.json')); p['f1-'] = K; json.dump(p, open('site/pref.json', 'w'), ensure_ascii=False)
print(len(items), 'items ·', len(teoria), 'temas')
