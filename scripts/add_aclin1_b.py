# Ampliación de Análisis Clínicos I: líquidos de punción (clases 1 y 2 de Bq. Blotta),
# proteinograma y oligoclonalidad (clase 4 2024) e hipoglucemias.
import json
K = 'aclin1'
d = json.load(open(f'site/data/{K}.json'))
items = d['items']; teoria = d['teoria']
n0 = len(items)
TL = 'Líquidos de punción: LCR, sinovial y diálisis peritoneal'
TP = 'Proteinograma, oligoclonalidad y gammapatías'
SRL = 'Pregunta de práctica armada con las clases «Líquidos de punción» 1 y 2 (carpeta AC1 del Drive)'
SRP = 'Pregunta de práctica armada con la clase 4 2024 (proteinograma y oligoclonalidad) de la carpeta AC1'
SRH = 'Pregunta de práctica armada con «14.-Hipoglicemias» de la carpeta AC1'
OJ = 'No salió de un examen: es una pregunta de práctica que armó Claude con el material de la cátedra.'

teoria.append({'t': TL, 'tit': 'Tres líquidos que llegan al laboratorio por punción', 'tb': [], 'p': [
 'Líquido cefalorraquídeo. Se produce en los plexos coroideos de los ventrículos, circula por el espacio subaracnoideo y se reabsorbe en los senos venosos de la duramadre. El volumen del adulto es de 125 a 200 mL (40 a 100 mL en niños y 40 a 60 mL en lactantes). Funciones: protección mecánica (amortigua), regulación de la ventilación a través del pH y transporte de desechos como el lactato.',
 'Obtención: punción lumbar percutánea entre L3-L4 o L4-L5, con técnica estéril, recogiendo en tres tubos estériles sin anticoagulante. El primero va a bioquímica (es el que puede traer contaminación con sangre de la punción), el segundo a microbiología y el tercero a virología. Si la punción fue traumática, el primer tubo viene más sanguinolento y los siguientes se van aclarando; en una hemorragia subaracnoidea real los tres tubos vienen igual de sanguinolentos. La muestra se procesa de urgencia y no se refrigera, porque el LCR es hipertónico y las células se destruyen.',
 'Valores normales del LCR: aspecto límpido e incoloro («cristal de roca»); proteínas 14 a 40 mg/dL (predomina albúmina, cerca del 80 %); glucosa 50 a 80 mg/dL, alrededor del 60 % de la glucemia, por lo que siempre hay que pedir una glucemia simultánea; de 0 a 5 leucocitos por µL, linfocitos y monocitos, sin eritrocitos; cloruro 120 a 130 mEq/L; pH cercano a 7,3, algo menor que el del plasma; ácido láctico 10 a 20 mg/dL.',
 'Interpretación. Turbidez: leucocitos, proteínas o microorganismos. Xantocromía (sobrenadante amarillo o anaranjado): aparece entre 2 y 4 horas después de una hemorragia subaracnoidea y también en ictericia o hiperproteinorraquia; sirve para distinguir hemorragia real de punción traumática. Meningitis bacteriana: LCR turbio, miles de leucocitos con predominio de neutrófilos, proteínas muy altas y glucosa baja (la consumen bacterias y leucocitos). Meningitis viral: LCR claro, cientos de células con predominio de linfocitos, proteínas poco elevadas y glucosa normal. Coloraciones: May-Grünwald Giemsa para la fórmula celular, Gram para bacterias y hongos, tinta china para Cryptococcus y Ziehl-Neelsen para bacilos ácido-alcohol resistentes.',
 'Recuento celular en cámara de Neubauer: se cuentan los nueve cuadrantes grandes, cada uno de 0,1 µL, o sea 0,9 µL en total; el resultado en células por µL es el total contado dividido 0,9 (si se diluyó, se multiplica por la dilución).',
 'Líquido sinovial. Es un trasudado del plasma filtrado por la membrana sinovial al que se le agrega ácido hialurónico, que le da la viscosidad; lubrica y nutre el cartílago articular. Se obtiene por artrocentesis en dos tubos, uno con heparina. Normal: 10 a 200 células/µL, casi todas mononucleares (alrededor de 70 %, con 25 % de linfocitos y 48 % de monocitos) y hasta 7 % de polimorfonucleares, sin eosinófilos, basófilos ni hematíes; proteínas bajas, cercanas a 1,8 g/dL. En el líquido inflamatorio las proteínas superan 2,5 g/dL y en el séptico 3 g/dL, con glucosa baja y lactato muy alto. El estudio con luz polarizada busca cristales: urato monosódico en la gota y pirofosfato de calcio en la condrocalcinosis.',
 'Líquido de diálisis peritoneal. En la diálisis peritoneal el peritoneo funciona como membrana filtrante: se instila la solución, se deja un tiempo y se drena. En el laboratorio se mide urea, creatinina, glucosa y proteínas, y sobre todo se vigila la complicación más frecuente y grave, que es la peritonitis: líquido turbio con aumento de leucocitos y predominio de neutrófilos, más cultivo.']})
teoria.append({'t': TP, 'tit': 'Electroforesis de proteínas: patrones policlonal, oligoclonal y monoclonal', 'tb': [], 'p': [
 'El proteinograma electroforético separa las proteínas séricas en albúmina y fracciones alfa-1, alfa-2, beta y gamma. Las inmunoglobulinas migran sobre todo en la zona gamma.',
 'Patrón policlonal: aumento difuso y ancho de la gamma, producido por muchos clones de células B; es lo que se ve en infecciones crónicas, hepatopatías y enfermedades autoinmunes. Patrón monoclonal: una banda angosta y homogénea (componente M) producida por un único clon; obliga a descartar mieloma múltiple, macroglobulinemia o gammapatía monoclonal de significado incierto, y se confirma y tipifica por inmunofijación en suero y orina.',
 'Oligoclonalidad: patrón de varias bandas angostas producidas por unos pocos clones de células B. Refleja una restricción en la heterogeneidad de las inmunoglobulinas por desregulación de la respuesta B, en general frente a un estímulo antigénico sostenido o por formación de inmunocomplejos. Puede involucrar IgG, IgM e IgA (en ese orden de frecuencia) y las dos cadenas livianas kappa y lambda, lo que la distingue de la banda monoclonal, que tiene una sola.',
 'Se asocia a infecciones agudas o crónicas recurrentes (entre ellas la hepatitis C, sobre todo con crioglobulinas positivas), enfermedades por depósito de inmunocomplejos, enfermedades autoinmunes, síndrome de Guillain-Barré, neuropatía periférica y postrasplante de médula ósea. El método de elección para estudiarla es la inmunofijación, porque tiene más sensibilidad que el proteinograma común y la electroforesis de alta resolución y permite ver si están las dos cadenas livianas, que es justamente lo que evita confundirla con un componente monoclonal.',
 'En el estudio de las gammapatías, además del proteinograma se piden citomorfología del aspirado de médula ósea, hemograma, función renal, calcio, beta-2 microglobulina, albúmina y LDH, inmunoelectroforesis o inmunofijación en suero y orina, estudios radiológicos y citometría de flujo de las células plasmáticas.']})

def it(k, t, src, q, **kw):
    x = {'id': f'ac1-{len(items)+1:03d}', 'm': K, 'k': k, 't': t, 'q': q, 'src': src, 'ojo': OJ}
    x.update(kw); x['t0'] = x['t']; items.append(x)

it('mc', TL, SRL, 'El LCR se recoge en tres tubos. ¿A qué se destina cada uno?',
   o=['1.º bioquímica, 2.º microbiología, 3.º virología', '1.º microbiología, 2.º bioquímica, 3.º citología',
      '1.º citología, 2.º bioquímica, 3.º microbiología', 'Los tres se usan indistintamente'],
   c=0, a='Bioquímica, microbiología y virología',
   w='El primero es el que puede venir contaminado con sangre de la propia punción, así que no conviene mandarlo a microbiología ni usarlo para el recuento celular.')
it('mc', TL, SRL, 'En una punción lumbar los tres tubos salen igual de sanguinolentos y el sobrenadante es amarillento. ¿Qué indica?',
   o=['Hemorragia subaracnoidea', 'Punción traumática', 'Meningitis bacteriana', 'Contaminación con líquido de contraste'],
   c=0, a='Hemorragia subaracnoidea',
   w='En la punción traumática el primer tubo es el más sanguinolento y los siguientes se van aclarando, y el sobrenadante es incoloro. La xantocromía aparece entre 2 y 4 horas después del sangrado, porque la hemoglobina ya se degradó: es sangre que estaba antes de la punción.')
it('ms', TL, SRL, 'Valores normales del LCR. Señalá los correctos:',
   o=['Proteínas 14 a 40 mg/dL', 'Glucosa 50 a 80 mg/dL, cerca del 60 % de la glucemia', '0 a 5 leucocitos/µL, mononucleares',
      'Hasta 100 eritrocitos/µL', 'pH alrededor de 7,3'], c=[0, 1, 2, 4], a='Todos menos los eritrocitos',
   w='El LCR normal no tiene eritrocitos: si aparecen, o hubo sangrado o la punción fue traumática.')
it('mc', TL, SRL, 'Llega un LCR turbio con 1500 leucocitos/µL a predominio de neutrófilos, proteínas 180 mg/dL y glucosa 25 mg/dL (glucemia 95 mg/dL). ¿Qué cuadro es?',
   o=['Meningitis bacteriana', 'Meningitis viral', 'Hemorragia subaracnoidea', 'LCR normal con punción traumática'],
   c=0, a='Meningitis bacteriana',
   w='El patrón es característico: muchas células con predominio de neutrófilos, proteínas muy altas y glucosa baja, porque la consumen las bacterias y los leucocitos. En la viral el LCR es claro, hay cientos de células a predominio linfocitario, las proteínas suben poco y la glucosa es normal.')
it('mc', TL, SRL, '¿Por qué siempre se pide una glucemia junto con el LCR?',
   o=['Porque la glucosa del LCR es alrededor del 60 % de la plasmática y solo se interpreta comparándola',
      'Porque el paciente debe estar en ayunas', 'Porque la glucosa del LCR no se puede medir directamente',
      'Porque la glucemia confirma el diagnóstico de meningitis'], c=0, a='Porque se interpreta como proporción de la glucemia',
   w='Una glucorraquia de 60 mg/dL es normal si la glucemia es 100, pero es baja si la glucemia es 200.')
it('prob', TL, SRL, 'Se cuenta un LCR sin diluir en cámara de Neubauer y se obtienen 27 leucocitos sumando los nueve cuadrantes grandes. '
   'Calculá el recuento en células/µL e interpretalo.',
   pi='Cada cuadrante grande de la Neubauer encierra 0,1 µL.',
   d=['9 cuadrantes grandes contados · 27 células en total', 'Muestra sin diluir', 'Normal: 0 a 5 leucocitos/µL'],
   s=[{'t': 'Volumen contado', 'f': 'V = 9 × 0,1 µL', 'c': 'V = 0,9 µL', 'r': '0,9 µL'},
      {'t': 'Recuento', 'f': 'células/µL = células contadas / volumen', 'c': '27 / 0,9', 'r': '30 células/µL'},
      {'t': 'Interpretación', 'e': 'El valor normal es de 0 a 5 por µL.', 'r': 'Hay pleocitosis'}],
   a='30 leucocitos/µL: pleocitosis. Corresponde hacer la fórmula en el extendido coloreado para ver si predominan mononucleares o polimorfonucleares, y mirarlo junto con glucosa y proteínas.')
it('ms', TL, SRL, 'Sobre el líquido sinovial, señalá lo correcto:',
   o=['Es un trasudado del plasma más ácido hialurónico, que le da viscosidad', 'Se obtiene por artrocentesis',
      'Normalmente tiene 10 a 200 células/µL a predominio mononuclear', 'Normalmente tiene abundantes eosinófilos',
      'En el líquido séptico las proteínas superan 3 g/dL y el lactato está muy alto'],
   c=[0, 1, 2, 4], a='Todas menos la de los eosinófilos',
   w='El líquido sinovial normal no tiene eosinófilos, basófilos ni hematíes. La presencia de eosinófilos orienta a parásitos, alergia, tumores, enfermedad de Lyme o artritis reumatoidea.')
it('mc', TL, SRL, '¿Cuál es la complicación más frecuente y grave que se vigila en el líquido de diálisis peritoneal?',
   o=['La peritonitis', 'La hipoglucemia', 'La hemorragia', 'La hipernatremia'], c=0, a='La peritonitis',
   w='Se sospecha con líquido turbio y aumento de leucocitos con predominio de neutrófilos, y se confirma con cultivo. En el laboratorio además se miden urea, creatinina, glucosa y proteínas.')
it('mc', TP, SRP, 'En un proteinograma aparece una banda angosta y homogénea en la zona gamma. ¿Qué significa?',
   o=['Componente monoclonal: hay que tipificarlo por inmunofijación y descartar gammapatía', 'Patrón policlonal, típico de infección crónica',
      'Patrón oligoclonal', 'Es un artefacto del método'], c=0, a='Componente monoclonal',
   w='La banda angosta la produce un único clon. El patrón policlonal, en cambio, es un aumento difuso y ancho de la gamma.')
it('mc', TP, SRP, '¿Qué distingue al patrón oligoclonal del monoclonal?',
   o=['El oligoclonal tiene varias bandas y puede mostrar las dos cadenas livianas, kappa y lambda',
      'El oligoclonal tiene una sola banda más intensa', 'El monoclonal solo aparece en LCR',
      'No se pueden distinguir'], c=0, a='Varias bandas y las dos cadenas livianas',
   w='El método de elección para estudiarlo es la inmunofijación, porque es más sensible que el proteinograma y que la electroforesis de alta resolución y permite ver si están kappa y lambda: justamente lo que evita confundir una oligoclonalidad con un componente monoclonal.')
it('ms', TP, SRP, '¿En qué situaciones se describe patente oligoclonal?',
   o=['Infecciones agudas o crónicas recurrentes', 'Enfermedades por depósito de inmunocomplejos', 'Enfermedades autoinmunes',
      'Síndrome de Guillain-Barré', 'Postrasplante de médula ósea', 'Personas sanas sin ningún estímulo antigénico'],
   c=[0, 1, 2, 3, 4], a='Todas menos la última',
   w='Refleja una restricción de la heterogeneidad de las inmunoglobulinas por un estímulo antigénico sostenido o por inmunocomplejos; en hepatitis C es frecuente, sobre todo con crioglobulinas positivas.')
it('ms', 'Monitoreo del paciente diabético y complicaciones agudas', SRH,
   'Frente a una hipoglucemia, ¿qué forma parte del estudio de laboratorio?',
   o=['Glucemia confirmada en el momento de los síntomas', 'Insulinemia y péptido C simultáneos',
      'Prueba de ayuno controlado cuando los episodios no se documentan', 'HbA1c como criterio diagnóstico de hipoglucemia'],
   c=[0, 1, 2], a='Glucemia sintomática, insulina y péptido C, y prueba de ayuno',
   w='La tríada de Whipple pide síntomas, glucemia baja documentada y alivio al corregirla. La insulina alta con péptido C alto orienta a insulinoma o a sulfonilureas, y la insulina alta con péptido C bajo delata insulina exógena. La HbA1c refleja el promedio de meses y no sirve para diagnosticar un episodio agudo.')

d['items'] = items; d['teoria'] = teoria
json.dump(d, open(f'site/data/{K}.json', 'w'), ensure_ascii=False)
b = json.load(open('site/bank.json'))
for m in b['materias']:
    if m['key'] == K: m['n'] = len(items); m['nt'] = len(teoria)
json.dump(b, open('site/bank.json', 'w'), ensure_ascii=False)
print('ahora', len(items), 'items (antes', n0, ') ·', len(teoria), 'temas')
