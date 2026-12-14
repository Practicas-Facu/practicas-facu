# -*- coding: utf-8 -*-
# Anatomía: +items de la «Guía de TP Anatomía 2018» (Arganaras y Losavio), carpeta compartida «Anatomia».
# La guía viene completada a mano por un alumno; las respuestas se revisaron y se corrigieron donde hacía falta.
import json
K='anat'; d=json.load(open(f'site/data/{K}.json')); items=d['items']
n0=len(items)
SRC='Guía de Trabajos Prácticos de Anatomía 2018 (Arganaras y Losavio), carpeta compartida «Anatomia»'
OJE='Consigna de la guía de TP. La guía circula completada por un alumno; la respuesta fue revisada por nosotros.'
OJC='Consigna de la guía de TP. La respuesta que anotó el alumno era incorrecta o incompleta; acá va corregida.'
COR,VAS,RES,DIG,URI,GEN,SNC,MED,END=('Corazón','Grandes vasos y circulación','Aparato respiratorio y mediastino','Aparato digestivo y peritoneo','Aparato urinario','Aparatos genitales','Sistema nervioso central','Médula, vías y sistema nervioso autónomo','Sistema endocrino')
def add(k,t,q,a,ojo=OJE,**kw):
    o={'id':f'an-tp{len(items)-n0+1:02d}','m':K,'k':k,'t':t,'q':q,'a':a,'src':SRC,'ojo':ojo}; o.update(kw); o['t0']=t; items.append(o)
def mc(t,q,ops,c,x,**kw): add('mc',t,q,ops[c],o=ops,c=c,x=x,**kw)
def vf(t,q,c,x,**kw): add('vf',t,q,('Verdadero. ' if c else 'Falso. ')+x,c=c,**kw)

add('open',COR,'Nombrá las capas del corazón de adentro hacia afuera.','Endocardio, miocardio, pericardio seroso visceral (epicardio), cavidad pericárdica y pericardio seroso parietal; por fuera de este, el pericardio fibroso.')
add('open',COR,'Ordená los componentes del sistema cardionector (de conducción) siguiendo el recorrido del impulso.','Nodo sinusal o sinoauricular, tractos internodales, nodo aurículo-ventricular, haz de His, ramas derecha e izquierda del haz de His y red de Purkinje.')
mc(COR,'¿Qué válvula separa la aurícula izquierda del ventrículo izquierdo?',['Tricúspide','Mitral','Sigmoidea pulmonar','Sigmoidea aórtica'],1,'La mitral o bicúspide está entre las cavidades izquierdas; la tricúspide, entre las derechas. Las sigmoideas están a la salida de los ventrículos.')
add('open',VAS,'Describí el recorrido de la circulación menor (pulmonar) y de la mayor (sistémica).',
 'Menor: aurícula derecha, válvula tricúspide, ventrículo derecho, válvula sigmoidea pulmonar, arteria pulmonar, capilares pulmonares (hematosis), venas pulmonares y aurícula izquierda. '
 'Mayor: aurícula izquierda, válvula mitral, ventrículo izquierdo, válvula sigmoidea aórtica, aorta (las coronarias nacen en su base), capilares de todos los órganos, venas y venas cavas superior e inferior hasta la aurícula derecha. '
 'La menor oxigena la sangre; la mayor la distribuye a los tejidos y recoge el CO2.')
mc(VAS,'¿Cuáles son las ramas del cayado de la aorta, de derecha a izquierda?',['Carótida primitiva derecha, carótida primitiva izquierda y subclavia izquierda','Tronco braquiocefálico, carótida primitiva izquierda y subclavia izquierda','Tronco braquiocefálico, carótida primitiva derecha y subclavia derecha','Subclavia derecha, tronco braquiocefálico y carótida izquierda'],1,'El tronco braquiocefálico se divide después en subclavia derecha y carótida primitiva derecha. Del lado izquierdo, carótida y subclavia nacen directo del cayado.')
mc(VAS,'Las ramas viscerales impares de la aorta abdominal, de arriba hacia abajo, son:',['Mesentérica superior, tronco celíaco y mesentérica inferior','Tronco celíaco, mesentérica superior y mesentérica inferior','Tronco celíaco, renales y mesentérica superior','Mesentérica inferior, mesentérica superior y tronco celíaco'],1,'Las renales son ramas pares, a la altura de L1-L2, entre la mesentérica superior y la inferior.')
add('open',VAS,'¿Cómo se forma la vena porta y por qué es importante el sistema porta?',
 'Se forma por detrás del cuello del páncreas por la unión de la vena mesentérica superior con la vena esplénica; la mesentérica inferior habitualmente desemboca en la esplénica. '
 'Su importancia es que lleva al hígado la sangre venosa del tubo digestivo, el bazo y el páncreas, cargada de los nutrientes absorbidos, antes de que llegue a la circulación general: el hígado los procesa y detoxifica. Es también la base del efecto de primer paso de los fármacos orales.',
 ojo=OJC)
add('open',VAS,'Nombrá las arterias que forman el polígono de Willis.','Por delante, las carótidas internas con las cerebrales anteriores unidas por la comunicante anterior; por detrás, las vertebrales que forman la basilar, de la que salen las cerebrales posteriores, unidas a las carótidas internas por las comunicantes posteriores. La cerebral media es la rama terminal de la carótida interna.')
add('open',RES,'¿Qué es la carina o quilla traqueal?','El espolón cartilaginoso en la bifurcación de la tráquea, donde se separan los bronquios principales derecho e izquierdo, a la altura de T4-T5.')
vf(RES,'El pulmón derecho tiene dos cisuras y tres lóbulos, y el izquierdo una cisura y dos lóbulos.',True,'El derecho tiene cisura oblicua y horizontal (lóbulos superior, medio e inferior); el izquierdo solo oblicua.')
add('open',RES,'Explicá el concepto de hematosis y nombrá las capas de la membrana respiratoria.','Hematosis es el intercambio gaseoso entre el aire alveolar y la sangre capilar: entra O2 y sale CO2. La membrana respiratoria está formada por el epitelio alveolar, su membrana basal, el intersticio, la membrana basal del capilar y el endotelio capilar.')
add('open',RES,'Ordená la vía aérea desde el lobulillo: ¿qué estructuras siguen al bronquiolo terminal?','Bronquiolo respiratorio, conducto alveolar, saco alveolar y alvéolos. Los cartílagos desaparecen a nivel de los bronquiolos.')
add('open',DIG,'¿Qué líneas se usan para dividir el abdomen en nueve regiones y cuáles son esas regiones?',
 'Dos líneas verticales, las medioclaviculares, y dos horizontales, la subcostal y la intertubercular o biilíaca. Regiones: hipocondrio derecho, epigastrio e hipocondrio izquierdo; flanco derecho, mesogastrio o umbilical y flanco izquierdo; fosa ilíaca derecha, hipogastrio y fosa ilíaca izquierda.')
mc(DIG,'¿Qué órgano se ubica principalmente en el hipocondrio derecho?',['Bazo','Hígado (lóbulo derecho) y vesícula biliar','Colon sigmoides','Ciego y apéndice'],1,'El bazo va en el hipocondrio izquierdo, el sigmoides en la fosa ilíaca izquierda, y ciego y apéndice en la fosa ilíaca derecha.')
add('open',DIG,'Nombrá las porciones del estómago.','Cardias, fondo, cuerpo, antro y píloro, con el esfínter pilórico que lo comunica con el duodeno.')
add('open',DIG,'¿De dónde nace el tronco celíaco y cuáles son sus ramas?','Nace de la cara anterior de la aorta abdominal, a la altura de T12. Sus ramas son la arteria coronaria estomáquica (gástrica izquierda), la hepática común y la esplénica, que irrigan estómago, hígado, vías biliares, duodeno, páncreas y bazo.')
mc(DIG,'¿En qué porción del duodeno desembocan el colédoco y el conducto de Wirsung, en la ampolla de Vater?',['Primera','Segunda','Tercera','Cuarta'],1,'En la segunda porción o descendente, a través de la papila mayor, regulada por el esfínter de Oddi. El conducto de Santorini desemboca en la papila menor.')
add('open',DIG,'¿Cómo se forma el colédoco?','Por la unión del conducto hepático común con el conducto cístico de la vesícula biliar.')
add('open',URI,'Describí la ubicación de los riñones y qué es la celda renal.',
 'Son retroperitoneales, en la región lumbar a los lados de la columna, entre T12 y L3, con el derecho algo más bajo por el hígado. Hacia adelante se proyectan en los flancos. '
 'La celda renal es el compartimento formado por la fascia renal, de Gerota, que envuelve al riñón y a la grasa perirrenal junto con la glándula suprarrenal.',ojo=OJC)
add('open',URI,'Nombrá las estructuras de la configuración interna del riñón.','Cápsula, corteza, médula con las pirámides de Malpighi, columnas de Bertini entre las pirámides, cálices menores y mayores, pelvis renal y uréter. Por el hilio entran la arteria y salen la vena renal y la pelvis.')
add('open',URI,'Nombrá las partes de la nefrona en el orden en que la recorre el filtrado.','Corpúsculo renal (capilares glomerulares y cápsula de Bowman), túbulo proximal, asa de Henle, túbulo distal y túbulo colector.')
add('open',URI,'¿De dónde vienen las arterias renales, a dónde van las venas renales y dónde desemboca el uréter?','Las arterias renales son ramas de la aorta abdominal; las venas renales desembocan en la vena cava inferior; los uréteres desembocan en la cara posteroinferior de la vejiga, en el trígono.')
add('open',GEN,'Ordená el recorrido de los espermatozoides desde el testículo hasta el exterior.','Túbulos seminíferos del testículo, epidídimo, conducto deferente, ampolla del deferente, conducto eyaculador (donde se une la vesícula seminal), que atraviesa la próstata, y uretra.')
mc(GEN,'¿Cómo se llama el fondo de saco peritoneal entre el útero y el recto?',['Fondo de saco vesicouterino','Fondo de saco de Douglas','Espacio de Retzius','Cavidad de Winslow'],1,'Es el punto más declive de la cavidad peritoneal en la mujer.')
add('open',SNC,'Nombrá las células de la neuroglía y su función.','Astrocitos (fibrosos y protoplasmáticos): sostén, barrera hematoencefálica, regulación del medio. Oligodendrocitos: mielina en el SNC. Microglía: defensa, fagocitosis. Ependimocitos: revisten ventrículos y conducto del epéndimo y participan en el LCR. En el periférico, las células de Schwann forman la mielina.')
add('open',SNC,'¿Dónde se forma el LCR, qué recorrido hace y dónde se reabsorbe?',
 'Se forma en los plexos coroideos de los ventrículos. Recorrido: ventrículos laterales, agujeros de Monro, tercer ventrículo, acueducto de Silvio, cuarto ventrículo y, por los agujeros de Luschka y Magendie, espacio subaracnoideo alrededor del encéfalo y la médula. Se reabsorbe a la sangre venosa por las granulaciones aracnoideas de Pacchioni, en los senos venosos.',ojo=OJC)
add('open',SNC,'¿Qué núcleos forman los ganglios de la base?','Núcleo caudado y núcleo lenticular, formado por putamen y globo pálido (caudado más putamen forman el cuerpo estriado). Funcionalmente se asocian el núcleo subtalámico de Luys y la sustancia negra.')
add('open',SNC,'Nombrá las cisuras y los lóbulos del cerebro.','Cisuras: de Rolando o central, de Silvio o lateral, parietooccipital, y la interhemisférica. Lóbulos: frontal, parietal, temporal, occipital y la ínsula, oculta en el fondo de la cisura de Silvio.')
mc(SNC,'El área motora primaria se ubica en:',['La circunvolución poscentral','La circunvolución precentral, por delante de la cisura de Rolando','El lóbulo occipital','El lóbulo temporal'],1,'La sensitiva primaria está en la poscentral, la visual en el occipital y la auditiva en el temporal.')
add('open',MED,'Describí un corte transversal de médula espinal.','Sustancia gris central en forma de H o mariposa, con el conducto del epéndimo en el centro; sustancia blanca por fuera. Surco medio dorsal y fisura media ventral. La raíz dorsal, sensitiva, tiene el ganglio espinal; la ventral es motora; ambas se unen en el nervio raquídeo.')
add('open',MED,'Nombrá los componentes del arco reflejo.','Receptor (en el reflejo miotático, el huso neuromuscular), vía aferente sensitiva, centro integrador en la médula con sinapsis directa o con interneuronas, vía eferente motora y efector, el músculo que se contrae. En paralelo, interneuronas inhibitorias relajan los antagonistas.')
add('open',END,'¿Qué hormonas secreta la neurohipófisis y cuáles la adenohipófisis?','Neurohipófisis: almacena y libera ADH o vasopresina y oxitocina, que se fabrican en el hipotálamo. Adenohipófisis: GH, TSH, ACTH, prolactina, FSH y LH.')
add('open',END,'¿Qué hormonas produce cada zona de la glándula suprarrenal?','Corteza: zona glomerular, mineralocorticoides (aldosterona); zona fascicular, glucocorticoides (cortisol); zona reticular, andrógenos (DHEA, androstenediona). Médula: adrenalina y noradrenalina.')
mc(END,'La tiroides tiene dos lóbulos unidos por:',['El hioides','El istmo','El cartílago tiroides','La tráquea'],1,'El istmo pasa por delante de los primeros anillos traqueales. Las paratiroides están en la cara posterior de los lóbulos.')
json.dump(d,open(f'site/data/{K}.json','w'),ensure_ascii=False)
b=json.load(open('site/bank.json'))
for m in b['materias']:
    if m['key']==K: m['n']=len(items)
json.dump(b,open('site/bank.json','w'),ensure_ascii=False)
ids=[i['id'] for i in items]; assert len(ids)==len(set(ids))
print(len(items)-n0,'nuevas ->',len(items))
