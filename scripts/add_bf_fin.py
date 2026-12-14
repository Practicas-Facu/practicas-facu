# Biofarmacia: variantes de los finales 28/07 y 30/07 («FINAL BIOFARMACIA respuestas.docx») que faltaban
import json
P='site/data/biofarmacia.json'; d=json.load(open(P))
S28='Final 28/07 (año no indicado) · «FINAL BIOFARMACIA respuestas.docx»'; S30='Final 30/07 (año no indicado) · «FINAL BIOFARMACIA respuestas.docx»'
OJ='El archivo no marca la respuesta; la resolvió Claude.'
N=[
 dict(id='BF-F01',k='ms',t='Absorción y vías',src=S30,q='En la vía de administración IM (señalá todas las correctas):',
  o=['Puede existir pérdida de fármaco presistémica','Ninguna es correcta','Se alcanza la misma Cmáx que por vía IV','Se pueden utilizar drogas vasoconstrictoras para disminuir la velocidad de absorción'],c=[0,3],
  a='Pérdidas presistémicas posibles y uso de vasoconstrictores',w='La IM es extravascular: hay una fase de absorción desde el depósito muscular, así que la Cmáx es menor y más tardía que en un bolo IV. Puede haber pérdidas en el sitio de inyección (F < 1), y los vasoconstrictores enlentecen la absorción al reducir el flujo local.'),
 dict(id='BF-F02',k='ms',t='Distribución',src=S30,q='En la distribución de fármacos (señalá todas las correctas):',
  o=['El grado de perfusión del tejido influye en la velocidad de distribución, pero no en la magnitud de fármaco que se distribuye','En la obesidad, los fármacos con afinidad por el tejido adiposo se acumulan en la grasa y disminuye su volumen de distribución','El volumen de distribución es el volumen teórico que se requiere para contener todo el fármaco del cuerpo a la misma concentración en que se encuentra en sangre','Ninguna es correcta'],c=[0,2],
  a='La perfusión afecta la velocidad y no la magnitud; definición de Vd',w='Los fármacos lipofílicos que se acumulan en la grasa AUMENTAN su Vd en el obeso, porque se van del plasma al tejido.'),
 dict(id='BF-F03',k='mc',t='Metabolismo',src=S30,q='En el metabolismo de fármacos:',
  o=['Hay fármacos que solo presentan reacciones de fase II, sin conversión de grupos funcionales (fase I)','Se denomina metabolismo presistémico a la pérdida de fármaco antes de su acceso a la circulación sistémica debida a su primera exposición al sistema que lo biotransforma','En neonatos, la capacidad de metabolización de las enzimas se encuentra disminuida','Todas son correctas'],c=3,
  a='Todas son correctas',w='Fármacos que ya tienen un grupo para conjugar (OH, COOH, NH₂) pueden ir directo a fase II (por ejemplo, morfina a glucurónido). El efecto de primer paso es metabolismo presistémico (intestino e hígado). En el recién nacido la glucuronidación y varios CYP son inmaduros (síndrome gris por cloranfenicol).'),
 dict(id='BF-F04',k='ms',t='Eliminación',src=S30,q='En la excreción de fármacos (señalá todas las correctas):',
  o=['En personas obesas se encuentra disminuida la excreción renal debido a una disminución de la funcionalidad del riñón','La filtración glomerular está limitada por el grado de unión del fármaco a proteínas plasmáticas','Todas son correctas','Existen distintas vías de excreción, pero por la magnitud del fármaco excretado solo la excreción renal puede usarse para estimar parámetros farmacocinéticos'],c=[1,3],
  a='Filtración limitada por la unión a proteínas; solo la renal sirve para estimar parámetros',w='Solo se filtra la fracción libre. La orina es la única vía de excreción en la que se puede recoger y medir de forma práctica la cantidad excretada, por eso se usa para calcular ke y Cl renal. La obesidad no implica menor función renal.',ojo=OJ+' Lo de «solo la renal» depende del criterio de la cátedra.'),
 dict(id='BF-F05',k='ms',t='Eliminación',src=S28,q='En la excreción de fármacos (versión del 28/07; señalá todas las correctas):',
  o=['Ninguna es correcta','Todas son correctas','Existen distintas vías de excreción, pero por la magnitud del fármaco excretado solo la excreción renal puede usarse para estimar parámetros farmacocinéticos','La filtración glomerular está limitada por el grado de unión del fármaco a proteínas plasmáticas','En personas obesas se encuentra disminuida la excreción renal debido a una disminución de la funcionalidad del riñón'],c=[2,3],
  a='Solo la renal sirve para estimar parámetros; filtración limitada por la unión a proteínas',w='Igual que en la versión del 30/07: lo de la obesidad es falso.',ojo=OJ+' Lo de «solo la renal» depende del criterio de la cátedra.'),
 dict(id='BF-F06',k='mc',t='Dosis múltiples y pautas',src=S30,q='Cinética de dosis múltiples:',
  o=['Todas son correctas','Una dosis de carga permite una mayor acumulación del fármaco en el estado estacionario','Una disminución del aclaramiento renal produce un descenso de las concentraciones plasmáticas en el estado estacionario','Ninguna es correcta','El estado estacionario se alcanza cuando la velocidad media de desaparición del fármaco iguala a la velocidad media de incorporación'],c=4,
  a='El estado estacionario se alcanza cuando la velocidad media de salida iguala a la de entrada',w='La dosis de carga solo hace que se llegue antes al estado estacionario; la Css depende de la dosis de mantenimiento, τ y Cl. Si baja el Cl, la Css SUBE.'),
]
ids={x['id'] for x in d['items']}
for x in N:
    x['m']='biofarmacia'; x.setdefault('ojo',OJ); x['t0']=x['t']
    if x['id'] not in ids: d['items'].append(x)
json.dump(d,open(P,'w'),ensure_ascii=False)
b=json.load(open('site/bank.json'))
for m in b['materias']:
  if m['key']=='biofarmacia': m['n']=len(d['items'])
json.dump(b,open('site/bank.json','w'),ensure_ascii=False)
p=json.load(open('site/pref.json')); print('pref BF', p.get('BF'))
print(len(d['items']))
