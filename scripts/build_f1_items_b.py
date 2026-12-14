# Farmacología I, parte B: SNA, colinérgicos, adrenérgicos.
import json
K = 'farmaco1'
t = json.load(open('f1_teo.json')); T = t['T']
SR = {
 'choi': 'Parciales de Farmacología I de la cátedra Choi, con respuestas («Parciales Choi Con RTA.docx» del Drive)',
 'kfp': 'Banco de preguntas resueltas «CHOI KUNFUPANDA RESPUESTAS.docx» (carpeta 27.Farmacologia I del Drive)',
 'cho': 'Choice por temas de Farmacología I («Farmaco choice por temas sin resolver.pdf», resuelto)',
 'fin': 'Examen final de Farmacología I, cátedra Choi, temas 1 y 2 («fin1.docx» y «fin1 (2).docx»)',
}
OJ_R = 'El enunciado salió del choice de la cátedra, que circula sin respuestas marcadas: la resolución es nuestra.'
items = json.load(open('f1_items_a.json'))['items']
def it(k, tk, src, q, **kw):
    x = {'id': f'f1-{len(items)+1:03d}', 'm': K, 'k': k, 't': T[tk], 'q': q, 'src': src}
    x.update(kw); x['t0'] = x['t']; items.append(x)

# ---------------- SNA generalidades ----------------
it('mc', 'sna', SR['choi'], 'El neurotransmisor de todas las fibras preganglionares autonómicas, de todas las parasimpáticas posganglionares y de algunas simpáticas posganglionares es:',
   o=['Adrenalina', 'Dopamina', 'Acetilcolina', 'Noradrenalina', 'Efedrina'], c=2, a='Acetilcolina',
   w='Las simpáticas posganglionares colinérgicas son las de las glándulas sudoríparas. La médula suprarrenal es un ganglio modificado: la inerva una fibra colinérgica preganglionar y libera adrenalina a la sangre.')
it('mc', 'sna', SR['choi'], '¿Cuál es el paso limitante de la síntesis de acetilcolina?',
   o=['No hay paso limitante', 'La recaptación de colina por la terminal presináptica',
      'La acumulación en las vesículas', 'La cantidad de acetato disponible', 'La actividad de la acetilcolinesterasa'],
   c=1, a='La recaptación de colina por el transportador de alta afinidad',
   w='La colina se recupera de la hendidura después de que la acetilcolinesterasa hidroliza la acetilcolina, y se vuelve a usar. La enzima que sintetiza es la colina-acetiltransferasa (CAT), no la acetilcolinesterasa.')
it('mc', 'sna', SR['choi'], 'Con respecto a la neurotransmisión colinérgica, señale la respuesta correcta:',
   o=['En la síntesis de acetilcolina intervienen acetil-CoA, colina y acetilcolinesterasa',
      'La toxina botulínica inhibe la liberación de catecolaminas',
      'La acetilcolina se hidroliza por la acetilcolinesterasa y da acetato y colina',
      'La colina no se recicla tras su recaptación', 'La disponibilidad de colina no limita la velocidad de síntesis'],
   c=2, a='La hidroliza la acetilcolinesterasa y da acetato y colina',
   w='La enzima de síntesis es la colina-acetiltransferasa; la toxina botulínica impide la exocitosis de acetilcolina, no de catecolaminas.')
it('mc', 'sna', SR['choi'], 'Señale el mecanismo de acción del vesamicol:',
   o=['Impide la liberación de las vesículas de acetilcolina', 'Inhibe la acumulación de acetilcolina en la vesícula',
      'Inhibe el transportador de protones', 'Inhibe la recaptación de colina', 'Es un agonista colinérgico'],
   c=1, a='Inhibe el transportador vesicular: la acetilcolina no se carga en la vesícula',
   w='El que impide la liberación de las vesículas ya cargadas es la toxina botulínica, y el que bloquea la recaptación de colina es el hemicolinio.')
it('mc', 'sna', SR['choi'], 'Si se quiere suprimir la neurotransmisión mediada por acetilcolina, ¿cuál de estos mecanismos NO sirve?',
   o=['Inhibir la captación de colina', 'Inhibir la colina-acetiltransferasa',
      'Estimular la liberación de acetilcolina', 'Antagonizar los receptores muscarínicos'],
   c=2, a='Estimular la liberación de acetilcolina',
   w='Eso aumenta la neurotransmisión colinérgica, no la suprime.')
it('mc', 'sna', SR['kfp'], '¿Qué catión es esencial para la liberación de catecolaminas desde las fibras adrenérgicas?',
   o=['Sodio', 'Potasio', 'Magnesio', 'Calcio'], c=3, a='Calcio',
   w='La despolarización abre canales de calcio voltaje-dependientes y la entrada de calcio dispara la exocitosis de las vesículas.')
it('mc', 'sna', SR['kfp'], '¿Qué receptor produce inhibición de la liberación de noradrenalina?',
   o=['Alfa 1', 'Alfa 2', 'Beta 1', 'Beta 2'], c=1, a='Alfa 2',
   w='Es un autorreceptor presináptico acoplado a Gi; por eso los agonistas α2 centrales como la clonidina bajan la presión arterial.')
it('mc', 'sna', SR['kfp'], 'Un paciente tratado con IMAO hace una crisis hipertensiva después de comer quesos o pescados fermentados. ¿Qué está en juego?',
   o=['Tiramina', 'Histamina', 'Serotonina', 'Dopamina'], c=0, a='Tiramina',
   w='La tiramina de los alimentos fermentados desplaza noradrenalina de la terminal; normalmente la MAO intestinal y hepática la degradan, pero con un IMAO llega intacta a la circulación.')

# ---------------- Colinérgicos ----------------
it('vf', 'col', SR['choi'], 'Los inhibidores de la acetilcolinesterasa producen midriasis y aumento de la presión intraocular, por lo que están contraindicados en el glaucoma.',
   c=False, a='Falso',
   w='Es al revés: aumentan la acetilcolina, producen miosis y contracción del músculo ciliar, lo que facilita el drenaje del humor acuoso y baja la presión intraocular. Por eso se usan en el glaucoma.')
it('vf', 'col', SR['choi'], 'La administración intravenosa de acetilcolina produce vasodilatación arterial.',
   c=True, a='Verdadero',
   w='Aunque los vasos no tengan inervación parasimpática, el endotelio tiene receptores M3: al estimularlos libera óxido nítrico y el músculo liso se relaja.')
it('vf', 'col', SR['choi'], 'La administración intravenosa de neostigmina produce una intensa vasodilatación arterial.',
   c=False, a='Falso',
   w='La neostigmina es un agonista indirecto: solo aumenta la acetilcolina endógena en la hendidura. Como los vasos no tienen inervación colinérgica, casi no hay acetilcolina ahí para potenciar y la vasodilatación no es intensa.')
it('mc', 'col', SR['choi'], '¿Cuál de los siguientes agonistas colinérgicos de acción indirecta posee un amonio terciario en su molécula?',
   o=['Piridostigmina', 'Neostigmina', 'Rivastigmina', 'Edrofonio'], c=2, a='Rivastigmina',
   w='Por ser amina terciaria atraviesa la barrera hematoencefálica, y de ahí su uso en la enfermedad de Alzheimer. Las demás son amonios cuaternarios y se quedan en la periferia.')
it('mc', 'col', SR['choi'], '¿Cuál de los siguientes agonistas colinérgicos de acción directa es un derivado del éster de colina?',
   o=['Xanomelina', 'Oxotremorina', 'Pilocarpina', 'Metacolina', 'Muscarina'], c=3, a='Metacolina',
   w='Los ésteres de la colina son acetilcolina, metacolina, carbacol y betanecol. Pilocarpina y muscarina son alcaloides naturales y la oxotremorina es de síntesis.')
it('mc', 'col', SR['choi'], '¿Cuál de las siguientes opciones NO corresponde a una acción farmacológica de los agonistas colinérgicos?',
   o=['Miosis', 'Bradicardia', 'Vasodilatación', 'Broncoconstricción', 'Disminución del peristaltismo'],
   c=4, a='Disminución del peristaltismo',
   w='Los colinérgicos aumentan la motilidad intestinal: por eso se usan en el íleo paralítico y por eso dan diarrea y cólicos como efecto adverso.')
it('mc', 'col', SR['choi'], '¿Cuál de las siguientes NO es una aplicación clínica de los agonistas colinérgicos?',
   o=['Miastenia gravis', 'Íleo paralítico', 'Atonía vesical y retención urinaria', 'Glaucoma', 'Cólicos intestinales'],
   c=4, a='Cólicos intestinales',
   w='En los cólicos se usan antiespasmódicos antimuscarínicos, que son justamente lo contrario.')
it('mc', 'col', SR['choi'], 'Fármaco usado en el glaucoma de ángulo estrecho por contracción del músculo iridoconstrictor:',
   o=['Eucatropina', 'Pilocarpina', 'Fenilefrina', 'Tropicamida', 'Clonidina'], c=1, a='Pilocarpina',
   w='Eucatropina y tropicamida son antimuscarínicos (midriáticos) y la fenilefrina es agonista α1: los tres dilatan la pupila y pueden desencadenar una crisis de glaucoma agudo.')
it('mc', 'col', SR['choi'], '¿Cuál de los siguientes agonistas colinérgicos atraviesa fácilmente la barrera hematoencefálica?',
   o=['Betanecol', 'Neostigmina', 'Pilocarpina', 'Edrofonio', 'Muscarina'], c=2, a='Pilocarpina',
   w='Es una amina terciaria liposoluble. Los demás son amonios cuaternarios, cargados, que no pasan.')
it('mc', 'col', SR['choi'], '¿Cuál es la utilidad de la pralidoxima?',
   o=['En la intoxicación por atropina', 'En la intoxicación por organofosforados',
      'En la intoxicación por agonistas colinérgicos directos', 'En la intoxicación por activadores de colinesterasa'],
   c=1, a='En la intoxicación por organofosforados',
   w='Reactiva la acetilcolinesterasa fosforilada, pero solo si se da temprano, antes de que el enlace envejezca. No atraviesa la barrera hematoencefálica, así que no revierte los síntomas centrales, y se usa junto con atropina, que es la que bloquea los efectos muscarínicos.')
it('ms', 'col', SR['choi'], '¿Cuáles de estas manifestaciones corresponden a una crisis colinérgica?',
   o=['Miosis', 'Sialorrea', 'Bradicardia', 'Hipotensión', 'Midriasis', 'Xerostomía'],
   c=[0, 1, 2, 3], a='Miosis, sialorrea, bradicardia e hipotensión',
   w='Midriasis y boca seca son el cuadro antimuscarínico, exactamente lo opuesto. La crisis colinérgica es un exceso de estimulación parasimpática.')
it('vf', 'col', SR['choi'], 'Los antagonistas muscarínicos relajan el esfínter vesical y el músculo liso prostático, por lo que están contraindicados en la hipertrofia benigna de próstata.',
   c=False, a='Falso',
   w='El razonamiento está invertido: los antimuscarínicos contraen el esfínter y favorecen la retención urinaria, y por eso están contraindicados en la hipertrofia de próstata. '
     'Los que relajan el músculo liso prostático son los antagonistas α1, como la tamsulosina.')
it('mc', 'col', SR['choi'], 'Señale la opción correcta respecto a los efectos de la aplicación ocular de ciclopentolato:',
   o=['Midriasis y cicloplejía', 'Miosis y cicloplejía', 'Midriasis y disminución de la presión intraocular', 'Miosis y aumento de la presión intraocular'],
   c=0, a='Midriasis y cicloplejía',
   w='Es un antimuscarínico de uso oftálmico: dilata la pupila y paraliza la acomodación. Al cerrar el ángulo puede aumentar la presión intraocular, nunca bajarla.')
it('mc', 'col', SR['choi'], '¿Cuál de los siguientes fármacos es un antagonista muscarínico?',
   o=['Bromuro de metil-homatropina', 'Edrofonio', 'Ecotiopato', 'Pilocarpina', 'Carbacol'],
   c=0, a='Bromuro de metil-homatropina',
   w='Edrofonio y ecotiopato son agonistas indirectos (anticolinesterásicos) y pilocarpina y carbacol, agonistas directos.')
it('mc', 'col', SR['choi'], '¿Cuál de los siguientes es un antagonista colinérgico que NO atraviesa la barrera hematoencefálica?',
   o=['Pilocarpina', 'Escopolamina', 'Oxibutinina', 'Atropina'], c=2, a='Oxibutinina',
   w='Escopolamina y atropina son aminas terciarias y sí pasan (la escopolamina es la que más, por eso se usa en el mareo por movimiento). La pilocarpina ni siquiera es antagonista: es agonista directo.')
it('mc', 'col', SR['choi'], '¿Cuál sería la droga más adecuada para tratar la incontinencia urinaria de una mujer de 45 años?',
   o=['Pilocarpina', 'Oxibutinina', 'Betanecol', 'Escopolamina', 'Atropina'], c=1, a='Oxibutinina',
   w='Bloquea los receptores M3 del detrusor, reduce las contracciones involuntarias y baja la urgencia. Pilocarpina y betanecol harían lo contrario: contraen el detrusor.')
it('ms', 'col', SR['choi'], '¿Son usos de los antagonistas muscarínicos?',
   o=['Broncodilatación en el asma y la EPOC', 'Bloqueo de la hiperactividad parasimpática',
      'Antiespasmódico en hipermotilidad gastrointestinal', 'Incontinencia urinaria', 'Tratamiento de la miastenia gravis'],
   c=[0, 1, 2, 3], a='Todas menos la miastenia gravis',
   w='En la miastenia se usan anticolinesterásicos (piridostigmina, neostigmina), que son lo contrario. Ojo también con el asma: el ipratropio sirve, pero no es el fármaco de la crisis aguda, donde va un β2 de acción corta.')
it('mc', 'col', SR['cho'], 'Despolariza la placa terminal neuromuscular:', ojo=OJ_R,
   o=['Succinilcolina', 'Neostigmina', 'Fisostigmina', 'Carbacol', 'Atracurio'], c=0, a='Succinilcolina',
   w='Es el único bloqueante despolarizante de uso clínico; su complicación grave es la hipertermia maligna, que se trata con dantroleno. El atracurio es no despolarizante.')
it('mc', 'col', SR['cho'], 'Revierte los efectos de los bloqueantes no despolarizantes como la tubocurarina:', ojo=OJ_R,
   o=['Escopolamina', 'Carbacol', 'Neostigmina', 'Atracurio', 'Ipratropio'], c=2, a='Neostigmina',
   w='Al inhibir la acetilcolinesterasa aumenta la acetilcolina en la placa y desplaza al antagonista competitivo. Con la succinilcolina no funciona, porque el bloqueo es despolarizante.')
it('mc', 'col', SR['cho'], '¿Cuál de los siguientes fármacos NO ocasiona miosis?', ojo=OJ_R,
   o=['Carbacol', 'Fisostigmina', 'Pilocarpina', 'Atropina', 'Edrofonio'], c=3, a='Atropina',
   w='Es antimuscarínica: produce midriasis. Los otros cuatro son colinérgicos directos o indirectos.')
it('mc', 'col', SR['cho'], 'En una granja encuentran a un trabajador inconsciente, sudoroso, con relajación de esfínteres, 40 latidos por minuto y tensión 80/40. '
   'El diagnóstico es intoxicación por insecticidas organofosforados. ¿Cuál es el tratamiento inmediato?', ojo=OJ_R,
   o=['Fisostigmina', 'Noradrenalina', 'Trimetafán', 'Atropina', 'Edrofonio'], c=3, a='Atropina',
   w='Primero atropina, para bloquear los efectos muscarínicos que lo están matando (bradicardia, hipotensión, secreciones bronquiales), y después pralidoxima u obidoxima para reactivar la enzima. '
     'Fisostigmina y edrofonio son anticolinesterásicos: empeorarían el cuadro.')
it('mc', 'col', SR['cho'], 'Bloqueante de receptores muscarínicos periféricos y centrales, útil en la prevención y el tratamiento del mareo por movimiento:', ojo=OJ_R,
   o=['Atracurio', 'Metilbromuro de atropina', 'Homatropina', 'Escopolamina', 'Pirenzepina'], c=3, a='Escopolamina',
   w='Es la que mejor atraviesa la barrera hematoencefálica del grupo; se usa en parche transdérmico.')
it('mc', 'col', SR['cho'], 'Una mujer de 36 años consulta por fatiga, debilidad muscular y dificultad para respirar, y se diagnostica miastenia gravis. '
   '¿La inyección intravenosa de cuál de estos fármacos confirmaría el diagnóstico?', ojo=OJ_R,
   o=['Atropina', 'Acetilcolina', 'Edrofonio', 'Betanecol', 'Pilocarpina'], c=2, a='Edrofonio',
   w='Su acción es muy breve, así que sirve como prueba diagnóstica: la mejoría transitoria de la fuerza confirma la miastenia. Para el tratamiento crónico se usa piridostigmina o neostigmina.')

json.dump({'items': items}, open('f1_items_b.json', 'w'), ensure_ascii=False)
print(len(items), 'items acumulados')
