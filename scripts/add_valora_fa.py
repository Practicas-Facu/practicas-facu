# -*- coding: utf-8 -*-
# Amplía Valoración con los capítulos escaneados de Farmacopea Argentina de la carpeta «Valoracion»
# (ENSAYO DE ESTERILIDAD cap. 370, ENSAYO DE PIRETOGENOS cap. 340, ENSAYO DE TOXICIDAD ANORMAL cap. 360),
# leídos con OCR. El archivo «CLASE 1 Y 2.pdf» son apuntes manuscritos: el OCR no los recupera y se descarta.
import json
K = 'valora'
d = json.load(open(f'site/data/{K}.json'))
T = {t: t for t in {i['t'] for i in d['items']}}
TEST = 'Ensayo de esterilidad (FA cap. 370)'
TPIR = 'Ensayo de pirógenos en conejos (FA cap. 340)'
TTOX = 'Toxicidad anormal y estudios de toxicidad (FA cap. 360)'
SR = 'Capítulos escaneados de Farmacopea Argentina de la carpeta «Valoracion» del Drive (esterilidad 370, pirógenos 340 y toxicidad anormal 360), leídos con OCR'
OJ = 'No salió de un examen: es una pregunta de práctica que armó Claude con el texto de la Farmacopea que está en la carpeta.'

d['teoria'].append({'t': TEST, 'tit': 'Medios de cultivo y validación del ensayo de esterilidad', 'tb': [], 'p': [
 'El ensayo se realiza en un área de al menos igual clase que la empleada para el llenado aséptico del producto, y hay que tener presentes las limitaciones inherentes a la estadística del muestreo: se ensaya una fracción del lote.',
 'Los medios son tres. El Medio Tioglicolato, para incubación en condiciones aeróbicas, lleva agar con menos de 15 % de humedad 0,75 g, extracto de levadura soluble en agua 5,00 g, digerido pancreático de caseína 15,0 g, tioglicolato de sodio 0,50 g y solución de resazurina sódica al 0,1 % recién preparada, en agua purificada c.s.p. 1.000 mL, con pH después de la esterilización de 7,1 ± 0,2.',
 'La resazurina es el indicador de oxígeno de ese medio, y de ahí vienen sus reglas de uso. Se envasa en recipientes cuya relación entre superficie expuesta y profundidad haga que no más de la mitad superior cambie de color al final de la incubación. Si después de esterilizar y enfriar a 25 °C más del tercio superior tomó color rosado, el medio puede regenerarse una sola vez calentando hasta que desaparezca el color. Y cuando está listo para usar, no más del décimo superior debe estar coloreado.',
 'El Medio Tioglicolato alternativo se usa para incubación en condiciones anaeróbicas, con cloruro de sodio 2,50 g, extracto de levadura 5,00 g y digerido pancreático de caseína 15,0 g, también a pH 7,1 ± 0,2; debe prepararse recientemente, o calentarse en baño de vapor y enfriarse rápido antes de usar. El Caldo Digerido de Caseína-Soja, para condiciones aeróbicas, lleva digerido pancreático de caseína 17,0 g, digerido papaínico de harina de soja 3,00 g y fosfato dibásico de potasio 2,50 g, con pH 7,3 ± 0,2.',
 'Para penicilinas y cefalosporinas los medios se suplementan agregando asépticamente una beta-lactamasa apropiada, en cantidad suficiente para inactivar todo el antibiótico presente; en el método por filtración puede hacer falta agregarla también a las soluciones de enjuague. La cantidad y el tiempo de contacto se establecen por validación.',
 'Cada lote de medio pasa dos controles. Esterilidad del medio: se incuba una muestra a la temperatura correspondiente durante 14 días, o se lleva un recipiente sin inocular como control negativo en paralelo al ensayo. Promoción del crecimiento: se inoculan envases separados con no más de 100 microorganismos viables de cada cepa de la Tabla 1, y el medio es aceptable si hay crecimiento en todos los envases dentro de los 3 días para bacterias y 5 días para hongos y levaduras. Si el medio responde mal al crecimiento microbiano, el ensayo de esterilidad no es válido.',
 'Conservación de los medios: en envases sellados, hasta 1 año, repitiendo la promoción del crecimiento cada 3 meses y confirmando el color del indicador; en recipientes no sellados, hasta 1 mes, salvo que se haya validado un período mayor.',
 'Las soluciones de lavado: la Solución A es peptona de carne 1 g por litro de agua purificada, filtrada o centrifugada hasta transparencia, a pH 7,1 ± 0,2; si la muestra es una penicilina, cefalosporina, cefamicina o monobactámico se le agrega asépticamente beta-lactamasa estéril, suficiente para inactivar el antibiótico residual que queda en la membrana después de filtrar. La Solución D es la A con 1 mL de polisorbato 80 por litro, y se usa cuando la muestra contiene lecitina o aceite, o para ensayar las partes internas de dispositivos estériles por filtración.',
 'La validación por filtración por membrana: se filtra la cantidad de muestra de las Tablas 2, 3 y 4, se lava con hasta tres porciones de 100 mL de solución de lavado y se inocula el lavado final con no más de 100 UFC de los microorganismos de prueba; en paralelo se repite el lavado en otro filtro por el que no pasó muestra, que es el control positivo. Si el crecimiento es visualmente comparable al del control positivo, el ensayo de esterilidad se hace en esas mismas condiciones. Si no lo es, el producto tiene propiedades bacteriostáticas o fungistáticas, y hay que repetir aumentando el número y el volumen de lavados hasta un máximo de 5 de 500 mL cada uno, cambiando el tipo de membrana o usando un agente neutralizante.',
 'La validación por transferencia directa: se inoculan dos recipientes de cada medio con no menos de 100 UFC de los microorganismos de la Tabla 1, el volumen de producto no debe superar el 10 % del volumen de medio y uno de los recipientes queda como control positivo. Si el crecimiento no es comparable, se repite con neutralizantes estériles como polisorbato 80, lecitina o penicilinasa, o se incrementa el volumen de medio, usando el menor volumen en el que el crecimiento no se vea afectado; si se llegó a 2 litros y todavía hay actividad antimicrobiana, se procede con el ensayo usando ese volumen.']})

d['teoria'].append({'t': TPIR, 'tit': 'El procedimiento del capítulo 340, paso por paso', 'tb': [], 'p': [
 'Materiales y diluyentes estériles y libres de piretógenos. El capítulo sugiere, para despirogenar jeringas de vidrio, agujas y material de vidrio, calentar a 250 °C durante 30 minutos o a 180 °C durante 3 horas. Periódicamente hay que verificar la ausencia de piretógenos en porciones representativas de los diluyentes y soluciones de lavado.',
 'Registro de la temperatura: termómetro de mercurio o dispositivo eléctrico capaz de medir con exactitud de ± 0,1 °C y que alcance la lectura máxima en menos de 5 minutos. El sensor se introduce en el recto del conejo a una profundidad no menor de 7,5 cm y permanece allí durante todo el período de registro, con el animal inmovilizado en un cepo holgado que le permita una postura natural.',
 'Animales: conejos blancos adultos sanos, machos o hembras, de no menos de 1,5 kg, alimentados con una dieta exenta de antibióticos y que no hayan perdido peso en la semana previa.',
 'Los animales nuevos pasan por un período de acostumbramiento y control: se los coloca en el cepo 2 horas diarias durante 2 semanas, y en la segunda semana se registra su temperatura a los 60 y 120 minutos de colocados. Finalmente se hace un ensayo con solución fisiológica libre de piretógenos, en el que no debe observarse aumento de temperatura.',
 'Reutilización de conejos: se pueden volver a emplear si pasaron más de 3 días desde el ensayo anterior, o al menos 14 días si el animal presentó un aumento de temperatura de 0,6 °C o más, o si recibió un producto declarado piretogénico.',
 'Procedimiento: grupo de tres conejos del mismo sexo, en un área con condiciones ambientales similares a las del alojamiento habitual y sin variaciones de temperatura mayores a ± 2 °C; privados de alimento y agua desde la noche anterior hasta el final del ensayo. La muestra se disuelve o diluye en solución fisiológica estéril o en el líquido que indique la monografía, se calienta a 37 ± 2 °C y se inyecta lentamente en la vena marginal de la oreja en no más de 10 minutos, sin pasar de 10 mL por kg.',
 'Temperaturas: la inicial de cada conejo es la media de dos valores medidos con un intervalo de 30 a 60 minutos previos a la inyección; la máxima es la más alta registrada en las 3 horas siguientes, y la respuesta del animal es la diferencia entre ambas, tomada como cero si da negativa. Se mide la temperatura a intervalos regulares de 30 minutos como máximo, empezando al menos 90 minutos antes de la inyección.',
 'Tres causas para no usar un conejo: que presente una variación mayor a 0,2 °C entre dos lecturas sucesivas de las que se usan para determinar la temperatura inicial; que su temperatura inicial se desvíe más de 1 °C respecto de los demás animales; o que su temperatura inicial supere los 39,8 °C.']})

SP = next(iter([]), None)
items = d['items']
def it(k, t, q, **kw):
    x = {'id': f'vl-{len(items)+1:03d}', 'm': K, 'k': k, 't': t, 'q': q, 'src': SR, 'ojo': OJ}
    x.update(kw); x['t0'] = x['t']; items.append(x)

it('mc', TEST, 'En el Medio Tioglicolato, ¿para qué está la resazurina sódica?',
   o=['Es el indicador de oxígeno: el color rosado señala hasta dónde entró el aire en el medio',
      'Es la fuente de nitrógeno del medio', 'Ajusta el pH', 'Inactiva los antibióticos presentes'],
   c=0, a='Indicador de oxígeno',
   w='De ahí salen las tres reglas del medio: no más de la mitad superior debe virar al final de la incubación, si después de esterilizar viró más del tercio superior puede regenerarse una sola vez calentando, y cuando está listo para usar no más del décimo superior debe estar coloreado.')
it('mc', TEST, 'El pH después de la esterilización del Medio Tioglicolato y del Caldo Digerido de Caseína-Soja es, respectivamente:',
   o=['7,1 ± 0,2 y 7,3 ± 0,2', '7,3 ± 0,2 y 7,1 ± 0,2', '6,9 ± 0,2 en los dos', '7,0 exacto en los dos'],
   c=0, a='7,1 ± 0,2 y 7,3 ± 0,2')
it('mc', TEST, 'Un medio regenerado por calentamiento porque viró de color puede regenerarse:',
   o=['Una sola vez', 'Hasta tres veces', 'Todas las veces que haga falta', 'Nunca: se descarta'],
   c=0, a='Una sola vez')
it('prob', TEST, 'Hay que ensayar la esterilidad de una cefalosporina inyectable. ¿Qué previsión especial exige el capítulo y dónde se aplica?',
   pi='El problema es que el antibiótico residual puede inhibir el crecimiento y dar un falso negativo.',
   d=['Producto: cefalosporina inyectable', 'Método: filtración por membrana'],
   s=[{'t': 'El riesgo', 'e': 'El antibiótico que queda retenido en la membrana sigue siendo activo e inhibe el desarrollo de los microorganismos que hubiera.',
       'r': 'Falso negativo: el ensayo daría conforme aunque el producto estuviera contaminado'},
      {'t': 'La medida', 'e': 'Se agrega asépticamente una beta-lactamasa apropiada, en cantidad suficiente para inactivar totalmente el antibiótico presente.',
       'r': 'Beta-lactamasa en los medios de cultivo'},
      {'t': 'Dónde más', 'e': 'En el método por filtración puede ser necesario agregarla también a las soluciones de enjuague, y la Solución A lleva beta-lactamasa estéril para inactivar el residual que queda en la membrana.',
       'r': 'También en las soluciones de lavado'},
      {'t': 'Cuánta y cuánto tiempo', 'e': 'No es un dato de tabla.', 'r': 'Se establece mediante la validación del método'}],
   a='Se agrega asépticamente una beta-lactamasa apropiada a los medios de cultivo, y en el método por filtración también a las soluciones de enjuague, en cantidad suficiente para inactivar totalmente el antibiótico presente. '
     'La cantidad y el tiempo de contacto se fijan por validación. Lo mismo vale para penicilinas, cefamicinas y monobactámicos.')
it('mc', TEST, 'En el ensayo de promoción del crecimiento, el medio es aceptable si hay desarrollo dentro de:',
   o=['3 días para bacterias y 5 días para hongos y levaduras', '14 días para todos',
      '24 horas para todos', '5 días para bacterias y 3 para hongos'], c=0, a='3 días bacterias, 5 hongos y levaduras',
   w='Se inoculan envases separados con no más de 100 microorganismos viables de cada cepa de la Tabla 1. Si el medio responde mal, el ensayo de esterilidad no es válido.')
it('ms', TEST, 'Sobre la conservación de los medios de cultivo, señalá lo correcto:',
   o=['En envases sellados, hasta 1 año', 'Con promoción del crecimiento cada 3 meses y confirmación del color del indicador',
      'En recipientes no sellados, hasta 1 mes salvo validación de un período mayor',
      'En envases sellados, indefinidamente'], c=[0, 1, 2], a='Las tres primeras')
it('mc', TEST, '¿Cuál es la diferencia entre la Solución A y la Solución D de lavado?',
   o=['La D es la A con 1 mL de polisorbato 80 por litro, para muestras con lecitina o aceite y para dispositivos',
      'La D no lleva peptona', 'La D es estéril y la A no', 'La D tiene otro pH'],
   c=0, a='La D lleva polisorbato 80')
it('prob', TEST, 'En la validación del método de filtración, el crecimiento no resulta comparable al del control positivo. ¿Qué significa y qué se hace?',
   pi='Pensá qué propiedad del producto puede estar impidiendo el desarrollo.',
   d=['Lavado con hasta tres porciones de 100 mL', 'Inóculo final: no más de 100 UFC'],
   s=[{'t': 'Interpretar', 'e': 'Si en el filtro por el que pasó la muestra crece menos que en el control positivo, algo del producto quedó reteniendo actividad.',
       'r': 'El producto posee propiedades bacteriostáticas y/o fungistáticas'},
      {'t': 'Primera corrección', 'e': 'Se intenta arrastrar el residuo aumentando el lavado.', 'r': 'Hasta 5 lavados de 500 mL cada uno'},
      {'t': 'Otras opciones', 'e': 'Si el lavado no alcanza, se cambia el soporte o se neutraliza.', 'r': 'Cambiar el tipo de membrana y/o usar un agente neutralizante'},
      {'t': 'Si aun así no crece', 'e': 'No se fuerza el método.', 'r': 'Se pasa al método de transferencia directa'}],
   a='Significa que el producto tiene propiedades bacteriostáticas o fungistáticas. Se repite aumentando el número y el volumen de lavados hasta un máximo de 5 de 500 mL cada uno, cambiando el tipo de membrana o empleando un agente neutralizante; '
     'si aun así no se logra el desarrollo de los microorganismos inoculados, se efectúa el ensayo de esterilidad por el método de transferencia directa.')
it('mc', TEST, 'En la validación por transferencia directa, el volumen de producto no debe superar:',
   o=['El 10 % del volumen de medio de cultivo', 'El 50 % del volumen de medio', 'Los 100 mL', 'Los 2 litros'],
   c=0, a='El 10 % del volumen de medio',
   w='Si el producto resulta bacteriostático o fungistático se repite con neutralizantes estériles —polisorbato 80, lecitina o penicilinasa— o aumentando el volumen de medio; si se llegó a 2 litros y todavía hay actividad antimicrobiana, se procede usando ese volumen.')
it('mc', TEST, '¿En qué área debe realizarse el ensayo de esterilidad?',
   o=['En un área de al menos igual clase que la empleada para el llenado aséptico del producto',
      'En cualquier laboratorio de microbiología', 'En un área clase D', 'Al aire libre, bajo mechero'],
   c=0, a='De al menos igual clase que la del llenado aséptico')
it('mc', TPIR, 'Según el capítulo 340, ¿cómo se despirogenan las jeringas, agujas y el material de vidrio?',
   o=['Calentando a 250 °C durante 30 minutos o a 180 °C durante 3 horas',
      'Autoclavando a 121 °C durante 15 minutos', 'Con alcohol al 70 %', 'Con óxido de etileno'],
   c=0, a='250 °C/30 min o 180 °C/3 h',
   w='Ojo con esto: el resumen de la cátedra da la serie 300 °C/30 min, 250 °C/1 h o 180 °C/3 h, mientras que el capítulo de Farmacopea que está en la misma carpeta dice 250 °C/30 min o 180 °C/3 h. Si lo preguntan, conviene citar la Farmacopea.')
it('mc', TPIR, 'El dispositivo de medición de temperatura debe tener una exactitud de:',
   o=['± 0,1 °C, y alcanzar la lectura máxima en menos de 5 minutos', '± 0,5 °C', '± 1 °C', '± 0,05 °C'],
   c=0, a='± 0,1 °C')
it('mc', TPIR, '¿A qué profundidad se introduce el sensor en el recto del conejo?',
   o=['No menor de 7,5 cm', 'No menor de 2 cm', 'Unos 15 cm', 'Lo que entre'], c=0, a='No menos de 7,5 cm',
   w='Y debe permanecer ahí durante todo el período de registro, con el animal en un cepo holgado que le permita adoptar una postura natural.')
it('ms', TPIR, '¿En qué casos NO debe emplearse un conejo en el ensayo?',
   o=['Si presenta una variación mayor a 0,2 °C entre dos lecturas sucesivas de la temperatura inicial',
      'Si su temperatura inicial se desvía más de 1 °C respecto de los demás animales',
      'Si su temperatura inicial supera los 39,8 °C',
      'Si pesa más de 3 kg'], c=[0, 1, 2], a='Las tres primeras')
it('prob', TPIR, 'Un conejo fue usado en un ensayo previo y presentó un aumento de temperatura de 0,7 °C. ¿Cuándo se lo puede volver a usar? ¿Y si hubiera subido 0,3 °C?',
   pi='El capítulo pone dos plazos según lo que pasó en el ensayo anterior.',
   d=['Caso A: aumento de 0,7 °C', 'Caso B: aumento de 0,3 °C'],
   s=[{'t': 'Caso A', 'e': 'El umbral del capítulo para el descanso largo es un aumento de 0,6 °C o más, o haber recibido un producto declarado piretogénico.',
       'r': 'Hay que esperar al menos 14 días'},
      {'t': 'Caso B', 'e': '0,3 °C está por debajo de ese umbral, así que corre el plazo general.', 'r': 'Basta con que hayan pasado más de 3 días'}],
   a='Con 0,7 °C hay que esperar al menos 14 días, porque superó los 0,6 °C; con 0,3 °C alcanza con que hayan transcurrido más de 3 días desde el ensayo anterior.',
   x='El mismo plazo de 14 días corre si el animal recibió un producto que resultó declarado piretogénico, aunque su propia respuesta haya sido baja.')
it('mc', TPIR, '¿Cómo se acostumbra a los conejos que nunca fueron usados en el ensayo?',
   o=['Se los coloca en el cepo 2 horas diarias durante 2 semanas, registrando temperatura en la segunda semana y cerrando con un ensayo con solución fisiológica libre de piretógenos',
      'Se los deja una noche en el cepo', 'No hace falta acostumbramiento',
      'Se los inyecta con una solución piretogénica de prueba'], c=0, a='Dos semanas de cepo, 2 h por día')
it('mc', TPIR, 'La solución a inyectar se lleva a:',
   o=['37 ± 2 °C', '25 °C', '40 °C', 'Temperatura ambiente'], c=0, a='37 ± 2 °C',
   w='Se inyecta lentamente en la vena marginal de la oreja, en no más de 10 minutos y sin pasar de 10 mL por kg.')
it('mc', TPIR, 'La temperatura inicial de cada conejo se define como:',
   o=['La media de dos valores medidos con un intervalo de 30 a 60 minutos previos a la inyección',
      'La última medición antes de inyectar', 'La más baja de las tres horas previas',
      'La media de todas las mediciones del día'], c=0, a='Media de dos valores tomados 30 a 60 min antes',
   w='La máxima es la más alta registrada en las 3 horas siguientes, y la respuesta es la diferencia entre ambas, tomada como cero si da negativa. Las mediciones se hacen cada 30 minutos como máximo, empezando al menos 90 minutos antes de la inyección.')
it('mc', TTOX, 'En el ensayo de toxicidad anormal, ¿durante cuánto tiempo se observan los animales?',
   o=['48 horas posteriores a la inyección, salvo que la monografía especifique un período más largo',
      '24 horas', '7 días', '14 días'], c=0, a='48 horas',
   w='Se usan cinco ratones sanos de 20 ± 3 g no empleados antes, con 0,5 mL por vía intravenosa. Si uno muere o si más de uno presenta signos de toxicidad anormal, se repite con al menos diez ratones de 20 ± 1 g.')
it('vf', TTOX, 'En la repetición del ensayo de toxicidad anormal los ratones deben pesar 20 ± 1 g, un rango más estrecho que en el ensayo original.',
   c=True, a='Verdadero',
   w='En el ensayo original el rango es 20 ± 3 g; en la repetición se ajusta a 20 ± 1 g, para reducir la variabilidad entre animales cuando el primer resultado fue dudoso.')

for m in [TEST, TPIR]:
    pass
json.dump(d, open(f'site/data/{K}.json', 'w'), ensure_ascii=False)
b = json.load(open('site/bank.json'))
for m in b['materias']:
    if m['key'] == K: m['n'] = len(items); m['nt'] = len(d['teoria'])
json.dump(b, open('site/bank.json', 'w'), ensure_ascii=False)
print(len(items), 'items ·', len(d['teoria']), 'temas de teoría')
