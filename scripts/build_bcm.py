import json, sys, re
sys.path.insert(0,'/home/claude/build'); import colorqa
colorqa.iscol=lambda c: bool(c) and c!='000000'
items=[]
def add(it):
    it['id']='bcm-%03d'%(len(items)+1); it['m']='bcm'; items.append(it)
S7='Guía de Seminario 7 (Transcripción) resuelta por alumnos'
OJO={2:'Corrección: el codón está en el ARNm; el anticodón es el triplete complementario en el ARNt.',
     8:'Corrección: la transcripción NO termina en un codón STOP (eso es la traducción). En eucariotas la ARN pol II termina después de la señal de poliadenilación (AAUAAA): se corta el transcripto y se agrega la cola poli-A. En procariotas: terminación intrínseca (horquilla rica en GC + poli-U) o dependiente de Rho.'}
for i,x in enumerate(colorqa.parse('/home/claude/bcm/sem7.docx')):
    q=x['q'].replace('Transcripción (Síntesis de ARN) ','')
    it={'k':'open','t':'Transcripción','src':S7,'q':q,'a':'\n'.join(x['a'])}
    if i in OJO: it['ojo']=OJO[i]
    add(it)
F='Preguntas de finales de Biología Molecular (respuestas redactadas por Claude)'
H=[
('Expresión génica','Del ARNm 5´ GCUAGAUGCCCUUUGCGCAGGCUGACUU 3´ indique cuántos aminoácidos tendrá el péptido resultante y explique.',
 'Se busca el primer AUG (posición 6-8) y se lee de a tripletes: AUG CCC UUU GCG CAG GCU GAC UU → Met-Pro-Phe-Ala-Gln-Ala-Asp = 7 aa. No aparece codón STOP (UAA, UAG, UGA) dentro de la secuencia dada, y los 2 nucleótidos finales no completan un codón.'),
('Expresión génica','Escriba la doble cadena de ADN de la que se transcribió el ARNm 5´ GCUAGAUGCCCUUUGCGCAGGCUGACUU 3´ (sin intrones). Indique cuál es la codificante y cuál la molde.',
 'Codificante (sentido, igual al ARNm con T en lugar de U): 5´ GCTAGATGCCCTTTGCGCAGGCTGACTT 3´\nMolde (no codificante, antisentido, complementaria y antiparalela): 3´ CGATCTACGGGAAACGCGTCCGACTGAA 5´\nLa ARN polimerasa lee la molde en sentido 3´→5´ y sintetiza el ARN 5´→3´.'),
('Tráfico de proteínas','¿Cuáles son los destinos de una proteína con y sin péptido señal?',
 'Con péptido señal (secuencia hidrofóbica N-terminal reconocida por la PRS/SRP): la traducción sigue en el RER y la proteína entra a la vía secretora → queda en el RER (si tiene KDEL), va al Golgi, lisosomas (manosa-6-fosfato), membrana plasmática o se secreta (exocitosis).\nSin péptido señal: se termina de sintetizar en ribosomas libres del citosol y queda en el citosol, o va post-traduccionalmente a núcleo (NLS), mitocondria (presecuencia anfipática N-terminal) o peroxisoma (PTS, SKL).'),
('Tráfico de proteínas','¿Dónde se sintetiza una proteína glicosilada con puentes disulfuro? Describa todo el camino.',
 'Empieza en un ribosoma libre; al emerger el péptido señal, la PRS frena la traducción y lleva el complejo al receptor de PRS en el RER. El péptido pasa por el translocón al lumen, la peptidasa señal corta la señal y sigue la traducción.\nEn el lumen del RER: N-glicosilación (oligosacárido unido a Asn por la oligosacariltransferasa), formación de puentes S–S por la proteína disulfuro isomerasa y plegamiento con chaperonas (BiP, calnexina/calreticulina).\nVesículas COPII → Golgi (cis→trans): se modifican los glúcidos y hay O-glicosilación. Desde el trans-Golgi se clasifica hacia lisosoma, membrana o secreción.'),
('Tráfico de proteínas','¿Cuál sería el destino de una proteína que iba a la mitocondria pero tiene mal la secuencia señal?',
 'Sin una presecuencia mitocondrial funcional no la reconocen los receptores TOM: la proteína queda en el citosol (destino por defecto) y suele degradarse en el proteasoma si no puede plegarse bien.'),
('Tráfico de proteínas','¿Qué pasa si una proteína lisosomal no tiene su señal (manosa-6-fosfato)?',
 'No la reconoce el receptor de manosa-6-fosfato en el trans-Golgi, así que sigue la vía por defecto: se secreta al exterior (es lo que pasa en la enfermedad de células I).'),
('Tráfico de proteínas','Sorting: esquematice los tipos de direccionamiento y explique los tipos de señales.',
 'Tres tipos de transporte: 1) por poros (citosol↔núcleo, proteína plegada, señal NLS/NES); 2) transmembrana por translocadores (citosol→RER, mitocondria, peroxisoma; proteína desplegada; péptido señal, presecuencia, PTS); 3) vesicular (RER→Golgi→lisosoma/membrana/exterior; señales: KDEL para retención en RER, manosa-6-fosfato para lisosomas).\nSeñales: secuencias de aminoácidos (péptido señal, NLS) o parches de señal formados al plegarse la proteína, o marcas glucídicas (M6P).'),
('Organelas','¿Qué ocurre si penetra al lisosoma una droga como la cloroquina, que capta ávidamente los H+? ¿Qué proceso se bloquea?',
 'Sube el pH del lisosoma (deja de ser ácido, ~5). Las hidrolasas ácidas pierden actividad, así que se bloquea la digestión intracelular (de lo endocitado, fagocitado y de la autofagia). También se altera la liberación de ligandos de sus receptores en endosomas.'),
('Membrana','¿Qué efecto tiene una mayor concentración de colesterol sobre la fluidez de la membrana?',
 'A temperatura fisiológica la disminuye: el anillo rígido del colesterol se intercala entre los fosfolípidos y restringe el movimiento de las colas. A bajas temperaturas evita que la membrana se congele (amortiguador de la fluidez).'),
('Proteínas','Si a una proteína formada por 4 subunidades se le aplica SDS, ¿cuál es el resultado?',
 'El SDS (detergente aniónico) desnaturaliza la proteína y rompe las interacciones no covalentes: se separan las 4 subunidades (se pierde la estructura cuaternaria, terciaria y secundaria) y quedan cadenas cargadas negativamente. Los puentes disulfuro NO se rompen con SDS solo (hace falta un reductor como el 2-mercaptoetanol).'),
('Proteínas','¿Qué sustancia destruye los puentes disulfuro?',
 'Agentes reductores: 2-mercaptoetanol (β-mercaptoetanol) o ditiotreitol (DTT). Reducen el enlace S–S a dos grupos –SH.'),
('Proteínas','Defina aminoácido: estructura química, clasificación y tipo de uniones.',
 'Molécula con un carbono α unido a un grupo amino, un carboxilo, un H y una cadena lateral R (que define al aa). Son 20 proteicos; L-aminoácidos.\nClasificación según R: apolares (Gly, Ala, Val, Leu, Ile, Met, Pro, Phe, Trp), polares sin carga (Ser, Thr, Cys, Asn, Gln, Tyr), ácidos (Asp, Glu) y básicos (Lys, Arg, His).\nSe unen por enlace peptídico (amida entre el carboxilo de uno y el amino del siguiente, con pérdida de agua). Además, en la proteína hay puentes de hidrógeno, iónicos, hidrofóbicos y disulfuro (entre Cys).'),
('Proteínas','¿Cómo es la secuencia de una proteína hidrofóbica (o de un dominio transmembrana)?',
 'Rica en aminoácidos apolares: Leu, Ile, Val, Ala, Phe, Met, Trp. Un dominio transmembrana típico tiene ~20 aa hidrofóbicos seguidos formando una hélice α.'),
('Proteínas','¿Cuáles son las modificaciones postraduccionales?',
 'Corte de la secuencia señal y proteólisis (zimógenos, proinsulina), glicosilación (N en el RER, O en el Golgi), formación de puentes disulfuro, fosforilación, acetilación, metilación, hidroxilación (colágeno), unión de lípidos (prenilación, palmitoilación, anclaje GPI) y ubiquitinación (marca para el proteasoma).'),
('Replicación','¿Por qué la ADN polimerasa necesita cebadores?',
 'Porque solo puede agregar nucleótidos a un extremo 3´-OH libre ya existente; no puede empezar una cadena de cero. La primasa sintetiza un cebador corto de ARN que le aporta ese 3´-OH.'),
('Replicación','¿Cuáles son los sustratos de la ADN polimerasa?',
 'Los 4 desoxirribonucleótidos trifosfato (dATP, dGTP, dCTP, dTTP), la cadena molde y un cebador con 3´-OH libre. La energía sale de la hidrólisis del pirofosfato.'),
('Replicación','Esquematice una horquilla de replicación: hebras, sentidos, cebadores y fragmentos de Okazaki. Explique por qué es bidireccional, semidiscontinua y semiconservativa.',
 'Esquema: dos hebras molde antiparalelas que se abren por la helicasa; la topoisomerasa alivia la tensión por delante y las SSB estabilizan la cadena simple.\nHebra adelantada (continua): se sintetiza 5´→3´ hacia la horquilla con un solo cebador.\nHebra rezagada (discontinua): se sintetiza 5´→3´ alejándose de la horquilla, en fragmentos de Okazaki, cada uno con su cebador; luego se reemplazan los cebadores por ADN y la ligasa los une.\nBidireccional: desde cada origen salen dos horquillas en sentidos opuestos.\nSemidiscontinua: una hebra continua y otra discontinua.\nSemiconservativa: cada ADN hijo tiene una hebra vieja y una nueva.'),
('Transcripción','¿Cuáles son los sustratos de la ARN polimerasa?',
 'Los 4 ribonucleótidos trifosfato: ATP, GTP, CTP y UTP (más la cadena molde de ADN; no necesita cebador).'),
('Transcripción','Dibuje un ARN transcripto primario con todos sus elementos y describa las modificaciones postranscripcionales.',
 'Esquema 5´→3´: UTR 5´ – exón 1 (con el AUG) – intrón – exón 2 – intrón – … – último exón (con el codón STOP) – UTR 3´ (con la señal AAUAAA).\nModificaciones (ARN maduro): 1) capping: 7-metilguanosina en 5´ (unión 5´-5´), protege y permite iniciar la traducción; 2) poliadenilación: corte después de AAUAAA y cola poli-A en 3´, da estabilidad y ayuda a exportar; 3) splicing: el espliceosoma quita los intrones y une los exones (puede ser alternativo). Luego sale al citoplasma por los poros.'),
('Transcripción','Gen eucariota con 4 exones de 300 nucleótidos, 3 intrones y UTR 5´ y 3´ de 100 bases cada una: ¿cómo es el ARN maduro y cuántos aminoácidos tiene la proteína?',
 'ARN maduro = UTR 5´ + 4 exones + UTR 3´ = 100 + 1200 + 100 = 1400 nt (más cap y cola poli-A); los intrones se eliminan.\nRegión codificante = 1200 nt = 400 codones. Si incluye el AUG y el codón STOP, la proteína tiene 399 aa (el STOP no codifica aminoácido).'),
('Transcripción','¿Qué es un ARN policistrónico?',
 'Un ARNm que tiene la información de varias proteínas (varios marcos de lectura, cada uno con su inicio y su STOP). Es típico de procariotas (operones). El ARNm eucariota es monocistrónico.'),
('Núcleo y cromatina','Defina la cromatina no activa (heterocromatina).',
 'Es la cromatina muy condensada que no se transcribe. Constitutiva: siempre condensada (centrómeros, telómeros). Facultativa: se condensa según el tipo celular (por ejemplo, el cromosoma X inactivo o cuerpo de Barr). Se asocia a ADN metilado e histonas desacetiladas.'),
('Núcleo y cromatina','Describa el núcleo. ¿Qué es el nucléolo?',
 'Núcleo: organela delimitada por la envoltura nuclear (doble membrana continua con el RER) con poros nucleares que regulan el intercambio con el citosol; por dentro la lámina nuclear (laminas) la sostiene. Contiene la cromatina (eucromatina activa y heterocromatina) y el nucleoplasma. Allí se replica el ADN y se transcribe y procesa el ARN.\nNucléolo: región sin membrana donde están los genes de ARNr (organizadores nucleolares). Se transcribe el ARNr 45S (ARN pol I), se procesa y se ensamblan las subunidades ribosomales con proteínas que vienen del citoplasma.'),
('Ciclo celular','¿Qué es el cariotipo, en qué fase se arma y cómo ayuda a determinar patologías?',
 'Es el ordenamiento de los cromosomas de una célula por tamaño, posición del centrómero y patrón de bandas. Se arma con cromosomas en metafase (se detiene la mitosis con colchicina), porque es cuando están más condensados y visibles.\nPermite ver alteraciones numéricas (trisomía 21, 18, 13; Turner 45,X; Klinefelter 47,XXY) y estructurales (deleciones, translocaciones como el cromosoma Filadelfia).'),
('Señalización','¿Qué es el AMPc, dónde se sintetiza y qué hace? Ordene la secuencia de la vía de la proteína G.',
 'AMPc: segundo mensajero que se forma desde ATP por la adenilato ciclasa (enzima de la membrana plasmática, cara interna).\nSecuencia: 1) el ligando se une al receptor acoplado a proteína G (7 pasos transmembrana); 2) el receptor activa la proteína Gs: la subunidad α cambia GDP por GTP y se separa de βγ; 3) Gαs-GTP activa la adenilato ciclasa; 4) sube el AMPc; 5) el AMPc activa la PKA (se liberan sus subunidades catalíticas); 6) la PKA fosforila proteínas blanco (y en el núcleo a CREB, que activa genes); 7) se apaga: Gα hidroliza el GTP y la fosfodiesterasa degrada el AMPc.'),
('Ciclo celular y cáncer','¿Qué regula la proteína p53, para qué sirve y qué pasa si está mutada o disminuida?',
 'p53 es un factor de transcripción supresor de tumores ("guardián del genoma"). Ante daño en el ADN se estabiliza y activa p21, que inhibe a los complejos ciclina-CDK y frena el ciclo en G1 para reparar. Si el daño no se puede reparar, induce apoptosis (activa Bax y otros genes proapoptóticos).\nSi está mutada o disminuida, la célula con ADN dañado no se detiene ni entra en apoptosis: prolifera y acumula mutaciones, lo que favorece el cáncer.'),
('Ciclo celular y cáncer','¿Qué pasa con la apoptosis si se produce daño en el ADN?',
 'Se activa p53, que primero detiene el ciclo para reparar; si el daño es irreparable induce apoptosis por la vía intrínseca (mitocondrial): Bax/Bak liberan citocromo c, se forma el apoptosoma y se activan las caspasas 9 y luego 3.'),
('Mutaciones y epigenética','¿Qué es una mutación y qué es una mutación (modificación) epigenética? ¿Qué consecuencias tiene cada una?',
 'Mutación: cambio permanente en la secuencia de bases del ADN (puntual, inserción, deleción, cromosómica). Si ocurre en células germinales se hereda. Puede ser silenciosa, cambiar un aminoácido (de sentido erróneo), generar un STOP (sin sentido) o correr el marco de lectura.\nModificación epigenética: cambio heredable en la expresión de los genes SIN cambiar la secuencia: metilación del ADN en islas CpG, modificación de histonas (acetilación, metilación) y ARN no codificantes. Consecuencia: genes que se apagan o se encienden (por ejemplo, silenciamiento de un supresor de tumores, impronta genómica). Son reversibles y dependen del ambiente.'),
('Mutaciones y epigenética','¿A qué hace referencia la plasticidad del epigenoma?',
 'A que las marcas epigenéticas (metilación del ADN, modificaciones de histonas) pueden cambiar según el ambiente, la dieta, el estrés o el desarrollo, y también revertirse: el mismo genoma da distintos patrones de expresión y fenotipos.'),
('Mutaciones y epigenética','Una mutación que cambia una base pero no el aminoácido codificado, ¿cómo se llama y por qué ocurre?',
 'Mutación silenciosa (sinónima). Ocurre porque el código genético es degenerado: varios codones codifican el mismo aminoácido, sobre todo cambiando la tercera base.'),
('Inmunología molecular','¿Cuáles son los dominios de un anticuerpo?',
 'Cada anticuerpo (IgG) tiene 2 cadenas pesadas y 2 livianas unidas por puentes disulfuro. Dominios: en la cadena liviana VL y CL; en la pesada VH y CH1, CH2, CH3. Los dominios variables (VH+VL) forman el sitio de unión al antígeno (fragmento Fab); los constantes CH2-CH3 forman el Fc, que se une a receptores Fc y al complemento.'),
]
for t,q,a in H: add({'k':'open','t':t,'src':F,'q':q,'a':a})
MC=[
('Replicación','El cariotipo se construye con cromosomas en:',['Interfase (G1)','Fase S','Metafase','Telofase'],2,'En metafase los cromosomas están más condensados y visibles; se bloquea la mitosis con colchicina.'),
('Proteínas','¿Qué reactivo rompe los puentes disulfuro?',['SDS','Urea','2-mercaptoetanol','Ácido clorhídrico diluido'],2,'Es un agente reductor; el SDS y la urea desnaturalizan pero no rompen S–S.'),
('Ciclo celular y cáncer','Si una mutación hace que se exprese mucho menos p53, la célula con ADN dañado:',['Entra en apoptosis','Sigue proliferando y acumula mutaciones','Se detiene en G1 indefinidamente','Repara el daño más rápido'],1,'Sin p53 no hay freno en G1 (vía p21) ni inducción de apoptosis.'),
('Transcripción','La ARN polimerasa usa como sustrato:',['dNTP','NTP (ATP, GTP, CTP, UTP)','Aminoacil-ARNt','NMP'],1,'Las polimerasas de ARN unen ribonucleótidos trifosfato; no necesitan cebador.'),
('Tráfico de proteínas','Una proteína sin ninguna secuencia señal queda en:',['El RER','El citosol','El lisosoma','La membrana plasmática'],1,'El citosol es el destino por defecto.'),
]
for t,q,o,c,w in MC: add({'k':'mc','t':t,'src':F,'q':q,'o':o,'c':c,'a':o[c],'w':w})
json.dump({'key':'bcm','items':items,'teoria':[],'exams':[],'lessons':[]},open('site/data/bcm.json','w'),ensure_ascii=False)
B=json.load(open('site/bank.json'))
B['materias']=[m for m in B['materias'] if m['key']!='bcm']+[{'key':'bcm','nombre':'Biología Molecular','corto':'Bio. Molecular','color':'#00897b','n':len(items),'anio':2,'nplan':16,'nt':0}]
for p in B['plan']:
    if p['n']==16: p['key']='bcm'
json.dump(B,open('site/bank.json','w'),ensure_ascii=False)
print(len(items))
