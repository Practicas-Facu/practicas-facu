# -*- coding: utf-8 -*-
# Inmunología: lo que la docente remarca en las clases grabadas (verano 2021 y clase de autoinmunidad 2026),
# transcritas con faster-whisper en la PC de Matías. Preguntas armadas por Claude a partir de esos énfasis.
import json, sys
K = 'inmuno'
d = json.load(open(f'site/data/{K}.json')); items = d['items']; n0 = len(items)
GEN, INN, IG, LT, HS, VAC, CO, ID, TR = ('Inmunología general', 'Inmunidad innata e inflamación', 'Inmunoglobulinas y linfocitos B',
    'Linfocitos T y presentación antigénica', 'Hipersensibilidad y autoinmunidad', 'Vacunas, trasplante e inmunodiagnóstico',
    'Sistema del complemento', 'Inmunodeficiencias', 'Inmunología de trasplantes')
SR = 'Clases grabadas de Inmunología (curso de verano 2021 y clase de autoinmunidad 2026), transcritas'
OJ = 'La idea sale de lo que la docente remarca en la clase grabada; el enunciado de la pregunta lo armamos nosotros.'
existing = {i['q'] for i in items}
def add(k, t, q, a, **kw):
    if q in existing: return
    o = {'id': f'inm-{len(items)+1:03d}', 'm': K, 'k': k, 't': t, 'q': q, 'a': a, 'src': SR, 'ojo': OJ}
    o.update(kw); o['t0'] = t; items.append(o)
def vf(t, q, c, x): add('vf', t, q, ('Verdadero. ' if c else 'Falso. ') + x, c=c)

vf(GEN, 'Si la inmunidad innata logra eliminar al antígeno, la respuesta adaptativa no llega a desencadenarse.', False,
   'Es de lo que más remarca la docente («pónganle un asterisco»): la adaptativa se desencadena siempre, aunque la innata haya resuelto la infección. Se necesita igual porque es la que deja anticuerpos y, sobre todo, células de memoria para un próximo ingreso del mismo antígeno.')
vf(GEN, 'El reconocimiento del antígeno por un linfocito alcanza por sí solo para desencadenar una respuesta inmune.', False,
   'Hace falta algo más que el reconocimiento: es la diferencia entre antigenicidad e inmunogenicidad. Para un linfocito T, además del antígeno presentado en el MHC (señal 1), se necesita la coestimulación (señal 2, B7–CD28). La docente aclara que no hace falta saberse las siglas de las moléculas, pero sí reconocer qué es una segunda señal.')
add('open', GEN, 'Tanto la inmunidad innata como la adaptativa carecen de reactividad frente a lo propio. ¿Es por el mismo motivo?',
    'No, y la docente insiste en que es importante entender la diferencia. '
    'En la innata, los receptores reconocen PAMP: estructuras que son propias de los microorganismos y que las células del huésped no tienen, de modo que no hay nada propio que reconocer; además, las células propias tienen moléculas reguladoras, como las del complemento. '
    'En la adaptativa, los receptores se generan al azar y sí pueden reconocer lo propio: la falta de reactividad se logra activamente, por autotolerancia, eliminando, inactivando o suprimiendo los clones autorreactivos.')
add('open', HS, '¿Por qué se habla de «autotolerancia» y no simplemente de «tolerancia»?',
    'Para no confundirlo con el concepto farmacológico de tolerancia, que es la pérdida de respuesta de un receptor. En inmunología, autotolerancia es el mecanismo activo por el cual el organismo evita responder contra sí mismo. '
    'La docente distingue además tres términos: autoinmunidad, que es la presencia de linfocitos o receptores reactivos contra lo propio; autotolerancia, el mecanismo que la frena; y enfermedad autoinmunitaria, la secuela patológica cuando la autotolerancia falla y aparece el daño tisular.')
add('ms', HS, 'Mecanismos de autotolerancia (marcá todos los que existen):', 'Los cuatro: deleción clonal, anergia, edición del receptor y supresión por T reguladores.',
    o=['Deleción clonal (apoptosis del clon autorreactivo)', 'Anergia (inactivación funcional)', 'Edición del receptor', 'Supresión por linfocitos T reguladores', 'Hipermutación somática'],
    c=[0, 1, 2, 3], x='La hipermutación somática no es un mecanismo de tolerancia: es la que produce la maduración de la afinidad en los centros germinales. La docente aclara que no hace falta saber qué mecanismo corresponde a B o a T, ni si es central o periférico, sino cuáles existen.')
vf(HS, 'Durante la maduración en los órganos centrales, la selección positiva deja pasar a la periferia a los linfocitos con receptores de baja afinidad por lo propio, y la negativa elimina por apoptosis a los de alta afinidad.', True,
   'Así está planteado en la clase. Algunos clones de baja afinidad siguen siendo potencialmente autorreactivos, y por eso existe también la tolerancia periférica.')
add('mc', HS, 'Durante la maduración en los órganos linfáticos centrales, ¿por qué se generan clones autorreactivos?', 'Porque la recombinación somática es un proceso al azar.',
    o=['Por una falla de la autotolerancia', 'Porque la recombinación somática es un proceso al azar', 'Por una infección previa', 'Por mutaciones del MHC'], c=1,
    x='Es una trampa que la docente marca en clase: la pregunta habla de lo que pasa durante la maduración, antes de que actúe la tolerancia. La causa es el azar de la recombinación; la falla de la autotolerancia es lo que explica que esos clones lleguen a producir enfermedad.')
vf(HS, 'Las enfermedades autoinmunitarias suelen ser crónicas y progresivas, y el síntoma común a la mayoría es la inflamación crónica; por eso muchos tratamientos incluyen corticoides.', True,
   'Hay más de ochenta enfermedades autoinmunes. Se clasifican de varias formas: por órgano o sistema (reumatológicas, tiroideas, neurológicas), o en órgano-específicas, como la tiroiditis de Hashimoto, y sistémicas, como el lupus.')
vf(INN, 'Para desencadenar la respuesta adaptativa es necesaria una inflamación aguda: un proceso que empieza y termina.', True,
   'La docente recalca la palabra «aguda». La inflamación aguda es fisiológica y necesaria para activar la adaptativa. La crónica, en cambio, es la que se ve en las enfermedades autoinmunitarias.')
vf(IG, 'La gran mayoría de las respuestas humorales son T dependientes.', True,
   'La docente lo exagera a propósito («el 99 %») para fijar la idea: casi todos los antígenos que importan son proteicos y necesitan la colaboración del linfocito T helper. Por eso el recuento de CD4 es tan importante en la infección por VIH: sin helpers, los B no pueden desarrollar buenos anticuerpos.')
add('ms', IG, '¿Qué características tiene la respuesta T dependiente que no aparecen en la T independiente?', 'Cambio de isotipo, maduración de la afinidad y memoria inmunológica.',
    o=['Cambio de isotipo', 'Maduración de la afinidad', 'Memoria inmunológica', 'Producción de IgM'], c=[0, 1, 2],
    x='La IgM se produce en ambas. La T independiente, la de los polisacáridos y lípidos, queda casi solo en IgM y sin memoria duradera.')
add('open', IG, 'Una pregunta de parcial muestra el esquema de una inmunoglobulina y pregunta qué es el Fab. ¿Qué hay que responder?',
    'La docente advierte que no alcanza con la sigla: hay que decir qué es. El Fab (fragmento de unión al antígeno) está formado por la cadena liviana entera (un dominio variable y uno constante) y la primera mitad de la cadena pesada (VH y CH1). Es la parte que contiene el sitio de unión al antígeno. '
    'El Fc es el resto de las dos cadenas pesadas, el extremo carboxilo terminal, y media las funciones efectoras. Lo mismo vale para cualquier sigla: PAMP, CPA, MHC, TCR. Saber qué significan es parte de la respuesta.')
vf(IG, 'Un anticuerpo no puede hacer nada frente a un virus, porque es un microorganismo intracelular.', False,
   'La docente lo remarca expresamente: el anticuerpo puede neutralizar o bloquear al virus mientras está afuera de la célula, antes de que ingrese. Lo que no puede es alcanzarlo una vez adentro; eso le toca al linfocito T citotóxico.')
vf(LT, 'La función más importante del linfocito T helper es activar a los macrófagos.', False,
   'Es una de sus funciones, pero la docente aclara que no es la más importante. Su papel central es colaborar con los linfocitos B en la respuesta humoral T dependiente, además de activar macrófagos, ayudar a los citotóxicos y orientar la respuesta con citoquinas.')
vf(LT, 'Los linfocitos T reguladores son necesarios para que el sistema inmune vuelva a su estado basal al terminar una respuesta.', True,
   'La docente lo dice así: «mágicamente el sistema no vuelve a la homeostasis». Los T reguladores frenan la respuesta. Al final quedan solo las células de memoria; si no se vuelve al estado basal, aparecen las reacciones no deseadas, como la hipersensibilidad.')
vf(TR, 'El trasplante de médula ósea es el único en el que la inmunosupresión se puede retirar con el tiempo.', True,
   'En los trasplantes de órganos sólidos la inmunosupresión es de por vida. Por eso la docente remarca la importancia de explicarle al paciente que los inmunosupresores son los fármacos más importantes de todos los que toma.')
vf(TR, 'En los pacientes trasplantados de órganos sólidos está aceptada la profilaxis antibiótica, típicamente con trimetoprima-sulfametoxazol.', True,
   'Es uno de los pocos casos en que la profilaxis antibiótica es habitual, justamente por la inmunosupresión crónica.')
vf(VAC, 'En una vacuna conjugada, la única finalidad de unir el polisacárido a una proteína es que lo que se aplica tenga naturaleza proteica.', True,
   'Así lo resume la docente: se conjuga, por ejemplo con toxoide diftérico, para que el antígeno pase a ser T dependiente, con cambio de isotipo, memoria y respuesta también en lactantes.')

n = len(items) - n0
json.dump(d, open(f'site/data/{K}.json', 'w'), ensure_ascii=False)
b = json.load(open('site/bank.json'))
for m in b['materias']:
    if m['key'] == K: m['n'] = len(items)
json.dump(b, open('site/bank.json', 'w'), ensure_ascii=False)
tt = [t['t'] for t in d['teoria']]; assert all(i['t'] in tt for i in items), [i['t'] for i in items if i['t'] not in tt]
print(f'+{n} → {len(items)}')
