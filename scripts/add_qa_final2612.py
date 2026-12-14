# Final de Química Analítica II del 09/12/2026 (fotos IMG-20261209-WA0062/0063 en la carpeta Finales).
# Resuelto de cero. Donde la hoja del alumno difiere, lo aclaro en "ojo" (esa hoja está calificada 4).
import json
K = 'analitica2'
SRC = 'Final de Química Analítica II del 09/12/2026 (fotos del examen, carpeta «Finales» del Drive)'
OJO_H = 'La hoja escaneada es la de un alumno y está calificada 4, así que las marcas a mano no sirven como clave: esta resolución la rehíce de cero.'
d = json.load(open(f'site/data/{K}.json'))
items = d['items']
n0 = len(items)
new = []
def it(k, t, q, **kw):
    x = {'id': f'QA-D{len(new)+1:03d}', 'm': K, 'k': k, 't': t, 'ex': ['F'], 'src': SRC, 'q': q}
    x.update(kw); x['t0'] = x['t']; new.append(x)

TAB = 'Volumetría ácido-base'
TED = 'Volumetría complejométrica (EDTA)'
TRX = 'Volumetría redox'
TES = 'Espectrofotometría de absorción molecular'
TCN = 'Conductimetría'
TCU = 'Culombimetría y electrólisis'
TPO = 'Potenciometría'
TCR = 'Cromatografía (HPLC y gases): retención, platos, resolución, cuantificación'
TGR = 'Precipitación y gravimetría'

# ---------------- Problema 1 ----------------
it('prob', TAB,
   'Se titulan 30,00 mL de una solución 0,0500 M en H₃AsO₄ y 0,0400 M en NaH₂AsO₄ con Ba(OH)₂ 0,1000 M. '
   'Datos: pKa₁ = 2,2; pKa₂ = 7,0; pKa₃ = 11,5.\n'
   'a) Esquematizar la curva de titulación indicando el pH inicial, el pH en los puntos de equivalencia y los volúmenes respectivos.',
   pi='Es una mezcla de un ácido poliprótico con su primera sal: ya arranca como buffer. Ojo con el Ba(OH)₂, que aporta 2 OH⁻ por mol.',
   d=['V = 30,00 mL; C(H₃AsO₄) = 0,0500 M; C(NaH₂AsO₄) = 0,0400 M',
      'Titulante: Ba(OH)₂ 0,1000 M → 0,2000 N en OH⁻',
      'pKa₁ = 2,2 · pKa₂ = 7,0 · pKa₃ = 11,5'],
   s=[{'t': 'Milimoles de partida',
       'e': 'El H₃AsO₄ aporta protones titulables y el NaH₂AsO₄ ya está en la primera forma desprotonada.',
       'f': 'n = C · V',
       'c': 'n(H₃AsO₄) = 30,00 × 0,0500 = 1,50 mmol · n(H₂AsO₄⁻) = 30,00 × 0,0400 = 1,20 mmol',
       'r': '1,50 mmol de H₃AsO₄ y 1,20 mmol de H₂AsO₄⁻'},
      {'t': 'pH inicial: es un buffer H₃AsO₄ / H₂AsO₄⁻',
       'e': 'Están presentes el par conjugado del primer equilibrio, así que no se calcula como ácido débil solo.',
       'f': 'pH = pKa₁ + log([H₂AsO₄⁻]/[H₃AsO₄])',
       'ds': 'Henderson-Hasselbalch sobre el primer equilibrio.',
       'c': 'pH = 2,2 + log(0,0400/0,0500) = 2,2 − 0,10',
       'r': 'pH inicial ≈ 2,1'},
      {'t': 'Primer punto de equivalencia (todo como H₂AsO₄⁻)',
       'e': 'Solo hay que neutralizar el primer protón del H₃AsO₄ (1,50 mmol de OH⁻). El titulante es 0,2000 N porque cada Ba(OH)₂ da 2 OH⁻.',
       'f': 'V = n(OH⁻) / N(OH⁻)',
       'c': 'V = 1,50 / 0,2000 = 7,50 mL',
       'r': 'V(peq1) = 7,50 mL'},
      {'t': 'pH en el primer punto de equivalencia',
       'e': 'La especie que queda es la anfolítica H₂AsO₄⁻.',
       'f': 'pH = (pKa₁ + pKa₂)/2',
       'ds': 'Aproximación del anfolito, válida porque la concentración no es muy baja.',
       'c': 'pH = (2,2 + 7,0)/2',
       'r': 'pH = 4,6'},
      {'t': 'Segundo punto de equivalencia (todo como HAsO₄²⁻)',
       'e': 'Hay que sacarle el segundo protón a todo el arseniato: al 1,50 mmol que venía de H₃AsO₄ y al 1,20 mmol de la sal.',
       'f': 'n(OH⁻) total = 1,50 + (1,50 + 1,20) = 4,20 mmol',
       'c': 'V = 4,20 / 0,2000 = 21,0 mL',
       'r': 'V(peq2) = 21,0 mL'},
      {'t': 'pH en el segundo punto de equivalencia',
       'e': 'Ahora la especie mayoritaria es el anfolito HAsO₄²⁻.',
       'f': 'pH = (pKa₂ + pKa₃)/2',
       'c': 'pH = (7,0 + 11,5)/2',
       'r': 'pH = 9,25'},
      {'t': 'Tercer salto',
       'e': 'El tercer protón tiene pKa₃ = 11,5: el salto se confunde con el del exceso de base y no es útil analíticamente.',
       'f': 'V(peq3) = (3·1,50 + 2·1,20)/0,2000 = 34,5 mL',
       'r': 'Existe a los 34,5 mL pero no se ve como salto neto'}],
   a='pH inicial ≈ 2,1 · 1.er punto de equivalencia: 7,50 mL y pH 4,6 · 2.º punto de equivalencia: 21,0 mL y pH 9,25. '
     'La curva arranca en 2,1, sube suave (buffer), da el primer salto chico en 7,50 mL, vuelve a amesetarse alrededor de pH 7 y da el segundo salto en 21,0 mL.',
   chk='Los tres pH coinciden con los que quedaron escritos en la hoja (2,1 · 4,6 · 9,25).',
   ojo=OJO_H + ' En la hoja los volúmenes figuran como 12 y 15 mL: eso no cierra. Con Ba(OH)₂ 0,1000 M la normalidad es 0,2000 N y los volúmenes dan 7,50 y 21,0 mL.',
   x='Dos trampas juntas: la sal que ya está en solución corre el pH inicial a un buffer, y el Ba(OH)₂ duplica la normalidad.')

it('ms', TAB,
   'Mismo final (titulación de H₃AsO₄ + NaH₂AsO₄ con Ba(OH)₂, peq a pH 4,6 y 9,25). ¿Cuál o cuáles de los siguientes indicadores usaría?',
   o=['2,5-dinitrofenol: 4,0 – 5,2', 'p-dimetilaminoazobenceno: 2,9 – 4,0', 'Azul de bromotimol: 6,0 – 7,6',
      'Azul de timol: 8,0 – 9,6', 'Azul Poirrier: 11,0 – 13,0', 'α-naftilamina: 7,0 – 9,0'],
   c=[0, 3],
   a='2,5-dinitrofenol para el primer punto de equivalencia (pH 4,6) y azul de timol para el segundo (pH 9,25)',
   w='El indicador se elige para que su zona de viraje contenga el pH del punto de equivalencia. pH 4,6 cae dentro de 4,0–5,2 y pH 9,25 dentro de 8,0–9,6. '
     'La α-naftilamina (7,0–9,0) se queda corta y el azul de bromotimol virar(ía) en pleno buffer, antes del salto.',
   ojo=OJO_H)

it('open', TAB,
   'Mismo final: esquematizar la curva de la primera derivada (ΔpH/ΔV) de esa titulación.',
   a='Dos picos (máximos), uno en 7,50 mL y otro en 21,0 mL, que son los dos puntos de equivalencia. Entre los picos y a los costados la derivada es chica, porque el pH cambia poco (zonas buffer). '
     'El pico del segundo punto de equivalencia es más alto, porque el salto de pH es más neto que el primero (pKa₂ − pKa₁ = 4,8 unidades y pKa₃ − pKa₂ = 4,5, pero el primer salto arranca desde un ácido relativamente fuerte y queda más amortiguado).',
   ojo=OJO_H)

# ---------------- Problema 2 ----------------
it('prob', TED,
   'Se titula una solución de Ca²⁺ 0,0100 M con EDTA 0,0100 M a pH = 10, pH al que la constante condicional de formación del complejo Ca-EDTA vale K\'= 10¹⁰. '
   'En el punto de equivalencia, pCa = −log[Ca²⁺] vale: i) 5,0 · ii) 4,55 · iii) 5,65 · iv) 5,25 · v) 6,65 · vi) ninguna es correcta',
   pi='En el punto de equivalencia la única fuente de Ca²⁺ libre es la disociación del propio complejo, y hay que acordarse de la dilución al doble.',
   d=['C(Ca²⁺) = C(EDTA) = 0,0100 M', 'K\'(CaY²⁻) = 10¹⁰ a pH 10'],
   s=[{'t': 'Concentración del complejo en el punto de equivalencia',
       'e': 'Como las dos soluciones son equimolares, en el punto de equivalencia el volumen se duplicó: todo el calcio está como CaY²⁻, diluido a la mitad.',
       'f': 'C(CaY²⁻) = C₀ · V₀/(V₀+V₀) = C₀/2',
       'c': 'C(CaY²⁻) = 0,0100/2 = 0,00500 M',
       'r': '5,00 × 10⁻³ M'},
      {'t': 'Disociación del complejo',
       'e': 'El complejo se disocia dando cantidades iguales de Ca²⁺ y de Y⁴⁻ libres.',
       'f': 'K\' = [CaY²⁻]/([Ca²⁺][Y⁴⁻]) con [Ca²⁺] = [Y⁴⁻] = x',
       'ds': 'x² = C(CaY²⁻)/K\' (se desprecia x frente a C).',
       'c': 'x = √(5,00 × 10⁻³ / 10¹⁰) = √(5,0 × 10⁻¹³) = 7,07 × 10⁻⁷ M',
       'r': '[Ca²⁺] = 7,07 × 10⁻⁷ M'},
      {'t': 'pCa',
       'f': 'pCa = −log[Ca²⁺]',
       'c': 'pCa = −log(7,07 × 10⁻⁷)',
       'r': 'pCa = 6,15'}],
   a='vi) Ninguna es correcta: pCa = 6,15',
   chk='Coincide con el valor que quedó escrito en la hoja al lado de la opción vi (6,15).',
   x='El error clásico es olvidarse de dividir por 2 por la dilución: sin eso da pCa = 6,0.')

# ---------------- Problema 3 ----------------
it('prob', TRX,
   'Se titulan 20,00 mL de KBrO₃ 0,10 M con FeSO₄ 0,25 M en HClO₄ 1 M (suponer [H⁺] = 1 M constante). '
   'Datos: E°(BrO₃⁻/Br⁻) = 1,44 V; E°(Fe³⁺/Fe²⁺) = 0,771 V.\n'
   'a) Esquematizar la curva de titulación indicando el potencial al 50 % de la titulación, en el punto de equivalencia y al 200 %. Indicar también los volúmenes respectivos.',
   pi='Acá el analito es el oxidante y el titulante el reductor, así que la curva BAJA. Y la semirreacción del bromato mueve 6 electrones: eso cambia el volumen y el potencial del punto de equivalencia.',
   d=['20,00 mL de KBrO₃ 0,10 M → 2,0 mmol de BrO₃⁻',
      'Titulante: FeSO₄ 0,25 M', 'BrO₃⁻ + 6 H⁺ + 6 e⁻ → Br⁻ + 3 H₂O (n = 6)', 'Fe²⁺ → Fe³⁺ + 1 e⁻ (n = 1)'],
   s=[{'t': 'Volumen de equivalencia',
       'e': 'Cada bromato consume 6 electrones y cada Fe²⁺ entrega 1.',
       'f': 'n(Fe²⁺) = 6 · n(BrO₃⁻)',
       'c': 'n(BrO₃⁻) = 20,00 × 0,10 = 2,0 mmol → n(Fe²⁺) = 12,0 mmol → V = 12,0/0,25 = 48,0 mL',
       'r': 'V(peq) = 48,0 mL · 50 % = 24,0 mL · 200 % = 96,0 mL'},
      {'t': 'Potencial al 50 %',
       'e': 'Antes del punto de equivalencia manda la cupla del analito (BrO₃⁻/Br⁻). Al 50 % quedan iguales cantidades de bromato y bromuro, y como [H⁺] = 1 M el término de los protones no aporta.',
       'f': 'E = E°(BrO₃⁻/Br⁻) − (0,0592/6)·log([Br⁻]/([BrO₃⁻][H⁺]⁶))',
       'c': 'log(1) = 0',
       'r': 'E(50 %) = 1,44 V'},
      {'t': 'Potencial en el punto de equivalencia',
       'e': 'Se combinan las dos ecuaciones de Nernst, pesando cada potencial estándar por su número de electrones.',
       'f': 'E(eq) = (n₁·E°₁ + n₂·E°₂)/(n₁ + n₂)',
       'ds': 'Vale así porque [H⁺] = 1 M; si no, hay que agregar el término de protones.',
       'c': 'E = (6 × 1,44 + 1 × 0,771)/7 = 9,411/7',
       'r': 'E(eq) = 1,344 V'},
      {'t': 'Potencial al 200 %',
       'e': 'Pasado el punto de equivalencia manda la cupla del titulante. Al 200 % se agregaron 24,0 mmol de Fe²⁺: 12,0 se oxidaron a Fe³⁺ y 12,0 quedaron en exceso.',
       'f': 'E = E°(Fe³⁺/Fe²⁺) + 0,0592·log([Fe³⁺]/[Fe²⁺])',
       'c': '[Fe³⁺]/[Fe²⁺] = 12,0/12,0 = 1 → log = 0',
       'r': 'E(200 %) = 0,771 V'}],
   a='V(peq) = 48,0 mL. E(50 %) = 1,44 V · E(peq) = 1,344 V · E(200 %) = 0,771 V (a los 96,0 mL). La curva arranca alta, baja suave hasta 1,44 V a los 24,0 mL, cae de golpe en 48,0 mL y se amesetea en 0,771 V.',
   chk='Los tres potenciales coinciden con los que quedaron escritos en la hoja (1,44 · 1,34 · 0,771).',
   ojo=OJO_H + ' En la hoja los volúmenes figuran como 8 y 16 mL: eso sale de olvidarse de los 6 electrones del bromato. Con n = 6 el punto de equivalencia es 48,0 mL.',
   x='Si el titulante es el reductor la curva baja; el potencial del punto de equivalencia se corre hacia el E° de la cupla con más electrones (1,344 V, muy cerca de 1,44).')

it('mc', TRX,
   'Mismo final (BrO₃⁻ titulado con Fe²⁺ en HClO₄ 1 M). ¿Qué especies se encontrarán en mayor proporción cuando el potencial de la cupla Fe³⁺/Fe²⁺ sea 1,00 V?',
   o=['Fe³⁺ / BrO₃⁻', 'Fe²⁺ / BrO₃⁻', 'Fe³⁺ / Br⁻', 'Fe²⁺ / Br⁻', 'Ninguna es correcta'],
   c=2, a='Fe³⁺ / Br⁻',
   w='En el equilibrio las dos cuplas tienen el mismo potencial. Para el hierro: log([Fe³⁺]/[Fe²⁺]) = (1,00 − 0,771)/0,0592 = 3,87, '
     'o sea Fe³⁺ unas 7000 veces por encima del Fe²⁺. Para el bromo: log([Br⁻]/[BrO₃⁻]) = 6·(1,44 − 1,00)/0,0592 = 44,6, '
     'así que prácticamente todo el bromato ya pasó a bromuro. Quedan Fe³⁺ y Br⁻.',
   ojo=OJO_H + ' En la hoja está marcada la opción Fe²⁺/Br⁻; por Nernst, a 1,00 V el hierro está mayoritariamente como Fe³⁺.')

it('mc', TRX,
   'Mismo final: ¿cuál indicador usaría en esa titulación de bromato con Fe²⁺?',
   o=['Azul de metileno, E° = 0,53 V', 'Difenilamina, E° = 0,76 V', 'Ácido difenilaminosulfónico, E° = 0,85 V',
      'Nitroferroína, E° = 1,25 V', 'Ninguna es correcta'],
   c=3, a='Nitroferroína (E° = 1,25 V)',
   w='El indicador redox tiene que virar lo más cerca posible del potencial del punto de equivalencia, que acá es 1,344 V. '
     'De la lista, el único con E° alto es la nitroferroína (1,25 V); los demás virarían mucho después del salto.')

# ---------------- Múltiple choice ----------------
it('ms', TES,
   'La figura muestra los espectros de absorción en el visible de las formas alcalina y ácida de un indicador ácido-base. '
   'Indicar cuál o cuáles de las siguientes afirmaciones es/son FALSAS:',
   o=['El color de la forma ácida es en la zona del rojo',
      'No hay ninguna λ a la cual la absorbancia sea constante al variar el pH',
      'Para determinar el pK se puede medir a λ₁ y λ₂',
      'Para determinar pH se puede medir a λ₂',
      'Como se superponen los espectros, no tiene un cambio definido de color',
      'Todas son correctas'],
   c=[0, 1, 4],
   a='Son falsas: i), ii) y v)',
   w='i) Es falsa porque el color que se ve es el complementario del que se absorbe: si la forma ácida absorbe en el rojo, se ve azul-verdosa. '
     'ii) Es falsa porque donde se cruzan los dos espectros está el punto isosbéstico, una λ a la cual la absorbancia no cambia con el pH (ahí ε de las dos formas es igual). '
     'v) Es falsa: justamente porque cada forma tiene su máximo en λ distinta, el viraje de color es definido; la superposición parcial no lo impide. '
     'En cambio iii) y iv) son correctas: midiendo en λ₁ y λ₂ (donde cada forma absorbe sola) se obtiene la relación [In⁻]/[HIn] y de ahí el pK, y con el pK conocido esa misma medida da el pH.',
   ojo=OJO_H + ' En la hoja están tachadas i), ii) y iv). La iv es discutible: si se conoce el pK y la concentración total del indicador, medir a λ₂ alcanza para calcular el pH. Conviene chequearlo con la cátedra.')

it('mc', TES,
   'A una solución del indicador anterior se le agrega un poco de H₂O₂ y se observa que la transmitancia aumenta. Esto es porque:',
   o=['Se forma un complejo que absorbe más que los reactivos', 'Se forma un complejo que absorbe menos que los reactivos',
      'Se produce la oxidación del indicador', 'La solución se diluye', 'La solución se enturbia', 'Ninguna es correcta'],
   c=2, a='Se produce la oxidación del indicador',
   w='Más transmitancia es menos absorbancia (A = −log T). El agua oxigenada oxida y decolora al indicador: destruye el sistema conjugado que absorbe en el visible. '
     'Una dilución con "un poco" de H₂O₂ no explica el cambio, y si la solución se enturbiara la transmitancia bajaría por dispersión.')

it('mc', TES,
   'Un espectro de bandas, sin líneas, es emitido por:',
   o=['Lámparas de D₂', 'Moléculas gaseosas excitadas', 'Iones y átomos en fase gaseosa', 'Sólidos incandescentes', 'Ninguna es correcta'],
   c=1, a='Moléculas gaseosas excitadas',
   w='Cada tipo de emisor da su propio espectro: los átomos e iones en fase gaseosa dan espectros de líneas (transiciones electrónicas puras), '
     'las moléculas gaseosas dan bandas (cada transición electrónica se abre en muchos niveles vibracionales y rotacionales) y los sólidos incandescentes '
     'y la lámpara de deuterio dan un espectro continuo.',
   ojo=OJO_H + ' En la hoja está marcada la opción «sólidos incandescentes», que es la del espectro continuo.')

it('mc', TCN,
   'En una titulación conductimétrica de un ácido fuerte con una base fuerte, el punto de equivalencia corresponde a:',
   o=['Un punto de inflexión', 'Una disminución de la pendiente', 'Un aumento de la pendiente', 'Un mínimo de la curva', 'Ninguna es correcta'],
   c=3, a='Un mínimo de la curva',
   w='Antes del punto de equivalencia los H⁺ (de conductividad iónica muy alta) se reemplazan por el catión de la base, de conductividad mucho menor: la conductancia baja. '
     'Pasado el punto de equivalencia se acumulan OH⁻ libres (también de conductividad alta) y la conductancia vuelve a subir. '
     'La curva tiene forma de V y el vértice, el mínimo, es el punto de equivalencia.',
   ojo=OJO_H)

it('mc', TCU,
   'En una determinación culombimétrica a intensidad de corriente constante, se determina:',
   o=['La concentración del analito a través del tiempo de electrólisis', 'La concentración del analito a través del cambio de potencial',
      'La masa del analito a través del cambio de potencial', 'La masa del analito a través del tiempo de electrólisis', 'Ninguna es correcta'],
   c=3, a='La masa del analito a través del tiempo de electrólisis',
   w='A corriente constante la carga es Q = I·t, así que midiendo el tiempo hasta el punto final se conoce la carga, y por la ley de Faraday '
     '(m = Q·M/(n·F)) se obtiene la masa del analito. El potencial no se usa para cuantificar en esta modalidad.')

it('ms', TPO,
   'La potenciometría es un método útil para:',
   o=['Determinar concentraciones con electrodos selectivos', 'Realizar titulaciones sin necesidad de un indicador',
      'Determinar concentraciones con electrodos inertes', 'Es solo cualitativa', 'Hacer titulaciones con indicadores mezcla', 'Ninguna es correcta'],
   c=[0, 1, 2],
   a='i), ii) y iii)',
   w='Con electrodos selectivos (vidrio, membrana) se mide directamente la actividad de un ion, y con electrodos inertes (platino) se siguen cuplas redox. '
     'Además permite detectar el punto final por el salto de potencial, sin indicador visual. Es un método cuantitativo, y los indicadores mezcla son de la detección visual, no de la potenciometría.')

it('ms', TCN,
   'La conductimetría es un método útil para:',
   o=['Determinar concentraciones de iones en solución', 'Realizar titulaciones sin necesidad de un indicador',
      'Determinar la salinidad de una solución', 'Es solo cualitativa', 'Hacer titulaciones redox', 'Ninguna es correcta'],
   c=[0, 1, 2],
   a='i), ii) y iii)',
   w='La conductancia depende de la concentración y de la movilidad de todos los iones presentes, así que sirve para medir iones en solución, '
     'para seguir el punto final de una titulación sin indicador y para estimar la salinidad total (es la base de los conductímetros de agua). '
     'No es cualitativa (no distingue qué ion es) y no se usa en titulaciones redox, donde el número total de iones casi no cambia.')

it('mc', TCR,
   'En cromatografía gaseosa, la mejor manera de controlar la separación de los picos es:',
   o=['Aumentar la presión del carrier', 'Controlar el flujo de la fase móvil', 'Controlar la temperatura', 'Usar estándar interno', 'Ninguna es correcta'],
   c=2, a='Controlar la temperatura',
   w='En cromatografía gaseosa la fase móvil es un gas inerte que no interactúa con el analito: cambiar su flujo o su presión modifica la eficiencia y el tiempo de análisis, '
     'pero casi no cambia la selectividad. Lo que gobierna el reparto entre fase móvil y fase estacionaria es la temperatura de la columna, y por eso se programa. '
     'El estándar interno es una herramienta de cuantificación, no de separación.',
   ojo=OJO_H)

it('mc', TCR,
   'La mejor medida de la cantidad de analito en un cromatograma es:',
   o=['La altura del pico cromatográfico', 'El ancho de la base del pico', 'El área del pico', 'El tiempo de retención corregido', 'Ninguna es correcta'],
   c=2, a='El área del pico',
   w='El área es proporcional a la masa que pasa por el detector y es mucho menos sensible al ensanchamiento del pico que la altura. '
     'El tiempo de retención es información cualitativa (identifica, no cuantifica).')

it('ms', TCR,
   'La resolución en cromatografía depende de:',
   o=['La longitud de la columna', 'El tipo de detector empleado', 'El flujo de la fase móvil', 'Todos los anteriores', 'Ninguno de los anteriores'],
   c=[0, 2],
   a='i) y iii): la longitud de la columna y el flujo de la fase móvil',
   w='La resolución depende del número de platos teóricos (y N crece con la longitud de la columna), del factor de selectividad y del factor de retención; '
     'el flujo de la fase móvil entra por la ecuación de Van Deemter, que tiene un caudal óptimo. El detector no participa de la separación: '
     'mide lo que sale de la columna (sí puede empeorar el pico por volumen muerto, pero no es un factor de resolución cromatográfica).',
   ojo=OJO_H + ' En la hoja está marcada «todos los anteriores», que incluye al detector.')

it('ms', TGR,
   'Se desea determinar hierro en una aleación. Luego de disolverla en HNO₃, ¿cuál o cuáles de los siguientes métodos pueden usarse?',
   o=['Volumetría ácido-base', 'Reducción a Fe²⁺ y volumetría con MnO₄⁻', 'Volumetría con S₂O₃²⁻', 'Volumetría con EDTA',
      'Cromatografía iónica', 'Volumetría indirecta con I⁻/S₂O₃²⁻', 'Precipitación con NH₃ y gravimetría de Fe₂O₃', 'Ninguna es correcta'],
   c=[1, 3, 4, 5, 6],
   a='ii), iv), v), vi) y vii)',
   w='Al disolver en HNO₃ el hierro queda como Fe³⁺. Sirven: reducirlo a Fe²⁺ (con Zn, SnCl₂ o reductor de Jones) y titular con permanganato; '
     'la volumetría complejométrica con EDTA, que forma complejo 1:1 muy estable con Fe³⁺ en medio ácido; la cromatografía iónica, que separa y cuantifica el catión; '
     'la iodometría indirecta, donde el Fe³⁺ oxida al I⁻ y el I₂ liberado se titula con tiosulfato; y la gravimetría clásica, precipitando Fe(OH)₃ con amoníaco y calcinando a Fe₂O₃. '
     'No sirven la volumetría ácido-base (el Fe³⁺ solo hidroliza, no es una titulación limpia) ni titular directamente con tiosulfato, que es el titulante del I₂, no del Fe³⁺.',
   ojo=OJO_H + ' En el enunciado impreso la opción vii dice «gravimetría de FeO»: la forma de pesada real es Fe₂O₃.')

for x in new:
    items.append(x)
d['items'] = items
json.dump(d, open(f'site/data/{K}.json', 'w'), ensure_ascii=False)
b = json.load(open('site/bank.json'))
for m in b['materias']:
    if m['key'] == K: m['n'] = len(items)
json.dump(b, open('site/bank.json', 'w'), ensure_ascii=False)
p = json.load(open('site/pref.json')); p['QA-D'] = K; json.dump(p, open('site/pref.json', 'w'), ensure_ascii=False)
print('agregados', len(new), 'total', len(items), '(antes', n0, ')')
