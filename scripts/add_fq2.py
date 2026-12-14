# Fisicoquímica: guía de problemas de la cátedra (Rev. 2015, con respuestas oficiales),
# ejercicios de preparación del 1.er parcial 2023 e integrador 2023 (resueltos con código).
import json
P = 'site/data/fq.json'
d = json.load(open(P))
TE = {x['t']: x for x in d['teoria']}
T1, FA, MZ, CI = 'Termodinámica: primera y segunda ley', 'Equilibrio de fases', 'Mezclas, soluciones ideales y propiedades coligativas', 'Cinética química'
EQ, RE, EL = 'Equilibrio químico', 'Soluciones reales: actividad', 'Soluciones de electrolitos'

NEW_T = [
 {'t': EQ, 'tit': 'Equilibrio químico en fase gaseosa', 'tb': [], 'p': [
  'En el equilibrio la suma de potenciales químicos de reactivos (por sus coeficientes) iguala a la de productos; por ejemplo, para 2 H₂ + O₂ ⇄ 2 H₂O: 2μ(H₂) + μ(O₂) = 2μ(H₂O). De ahí sale ΔG° = −RT ln K: si K > 1, ΔG° < 0.',
  'Kp se escribe con presiones parciales (pᵢ = yᵢ·P). Para resolver: tabla de moles inicial / cambio / equilibrio con el avance o el grado de disociación α, moles totales, fracciones molares y presiones parciales. Kp = Kc·(RT)^Δn.',
  'Le Chatelier: agregar reactivo desplaza hacia productos sin cambiar K. Aumentar la presión total (comprimir) desplaza hacia el lado con menos moles gaseosos; aumentar el volumen, hacia el lado con más. Un gas inerte a volumen constante no cambia nada; a presión constante diluye y actúa como un aumento de volumen. Solo la temperatura cambia K: en una reacción exotérmica, subir T baja K y desplaza hacia reactivos.',
  'Ecuación de van \'t Hoff: ln(K₂/K₁) = −ΔH°/R·(1/T₂ − 1/T₁), con ΔH° constante en el intervalo.']},
 {'t': RE, 'tit': 'Soluciones reales: desvíos de Raoult, ley de Henry y actividad', 'tb': [], 'p': [
  'En una solución real, el componente mayoritario (disolvente) se acerca a la ley de Raoult (pᵢ = xᵢ·pᵢ*) y el minoritario (soluto) a la ley de Henry (pᵢ = xᵢ·Kᴴ). La constante de Henry se obtiene de la pendiente inicial de pᵢ frente a xᵢ cuando xᵢ → 0. En el rango en que uno cumple Raoult, el otro cumple Henry (solución diluida ideal).',
  'Desvío positivo: las presiones parciales quedan por encima de la recta de Raoult porque las interacciones A–B son más débiles que A–A y B–B (por ejemplo éter–acetona); puede dar azeótropo de punto de ebullición mínimo. Desvío negativo: interacciones A–B más fuertes (acetona–cloroformo, por puente de hidrógeno), presiones por debajo de Raoult.',
  'Actividad: aᵢ = pᵢ/pᵢ* (referencia Raoult, para el disolvente) o aᵢ = pᵢ/Kᴴ (referencia Henry, para el soluto). Coeficiente de actividad γᵢ = aᵢ/xᵢ; vale 1 en el comportamiento ideal correspondiente. Con vapor ideal, pᵢ = yᵢ·P (ley de Dalton).']},
 {'t': EL, 'tit': 'Soluciones de electrolitos: conductividad y actividad iónica', 'tb': [], 'p': [
  'Conductividad específica κ (S/cm) = (1/R)·(l/A). Conductividad molar Λm = 1000·κ/c (c en mol/L) y equivalente Λeq = 1000·κ/N. Grado de disociación de Arrhenius: α ≈ Λ/Λ°, donde Λ° es la conductividad límite a dilución infinita, suma de las de los iones (ley de Kohlrausch).',
  'Propiedades coligativas de electrolitos: ΔT = i·K·m, con el factor de van \'t Hoff i = 1 + α(ν − 1), donde ν es el número de iones por fórmula. También permite calcular α a partir del descenso crioscópico. El coeficiente osmótico g = i/ν.',
  'Fuerza iónica: I = ½ Σ mᵢ·zᵢ². Ley límite de Debye-Hückel: log γ± = −A·|z₊·z₋|·√I, con A = 0,509 en agua a 25 °C. Vale para soluciones muy diluidas; los iones de carga alta tienen coeficientes de actividad más bajos.',
  'Ácidos débiles: con α de la conductividad, Kc = c·α²/(1 − α); la constante termodinámica Ka corrige con los coeficientes de actividad: Ka = Kc·γ±².']},
]
for t in NEW_T:
    if t['t'] not in TE:
        d['teoria'].append(t); TE[t['t']] = t

def addp(t, *ps):
    for p in ps:
        if p not in TE[t]['p']:
            TE[t]['p'].append(p)
addp(FA,
 'Regla de las fases de Gibbs: F = C − P + 2 (C componentes, P fases). Una solución acuosa de sacarosa tiene F = 3 (T, P y composición); si además hay vapor, F = 2; con dos líquidos inmiscibles y su vapor, F = 1.',
 'Regla de Trouton: para muchos líquidos no asociados ΔS de vaporización ≈ 85-88 J/mol·K, así que Teb ≈ ΔHvap/88. Falla para líquidos con puente de hidrógeno (agua, alcoholes), para sustancias que se asocian y para metales, porque su entropía de vaporización es distinta.',
 'Potencial químico entre fases: en el punto de transición los potenciales son iguales; por debajo de la temperatura de ebullición el líquido tiene menor μ (es la fase estable) y por encima el vapor. La materia pasa de la fase de mayor a la de menor potencial químico.')
addp(T1,
 'Ciclo de Carnot: dos isotermas y dos adiabáticas reversibles. Las adiabáticas tienen trabajos iguales y opuestos y VB/VA = VC/VD, por eso W total = −nR(T₁ − T₂)·ln(VB/VA). El rendimiento es η = 1 − T₂/T₁ y no depende de la sustancia.',
 'Calorimetría (TP 1): primero se determina la constante del calorímetro mezclando agua fría y caliente (0 = Kcal·ΔT + m₁·cp·ΔT₁ + m₂·cp·ΔT₂); luego, con la reacción AgNO₃ + NaI → AgI + NaNO₃, se obtiene ΔHr de 0 = Kcal·ΔT + m·cp·ΔT + n·ΔHr. La temperatura final se extrapola al tiempo de mezcla en el gráfico T vs t.')

SG = 'Guía de problemas de Fisicoquímica (Rev. 2015), serie {}'
OJG = 'Respuesta de la guía de la cátedra; el método lo resumió Claude.'
items = []
def it(t, q, a, w, src, k='prob', ojo=OJG, **kw):
    x = {'id': f'fqG-{len(items)+1:03d}', 'm': 'fq', 'k': k, 't': t, 'q': q, 'a': a, 'w': w, 'src': src, 'ojo': ojo}
    x.update(kw); items.append(x)

S1 = SG.format('I (primera ley)'); S2 = SG.format('II (segunda ley)'); S3 = SG.format('III (potencial químico, energía libre y equilibrio de fases)')
S4 = SG.format('IV (mezclas y soluciones ideales)'); S5 = SG.format('V (soluciones reales)'); S6 = SG.format('VI (equilibrio químico)')
S7 = SG.format('VII (electrolitos)'); S8 = SG.format('VIII (cinética)')

it(T1, '2 moles de gas ideal monoatómico a 2 atm y 300 K se expanden hasta 200 dm³ y la misma temperatura por tres caminos: a) isotérmico contra p_ext constante de 0,1 atm; b) isobárico hasta 200 dm³ y luego isocórico hasta el mismo estado final; c) isotérmico cuasiestático. Calcular el trabajo en cada caso.',
   'a) −1,78 kJ; b) −35,6 kJ; c) −10,45 kJ',
   'V₁ = nRT/p = 24,6 dm³. a) W = −p_ext·ΔV = −0,1 × (200 − 24,6) atm·L. b) La isobárica se hace a 2 atm: W = −2 × 175,4 atm·L; la isocórica no hace trabajo. c) W = −nRT ln(V₂/V₁). El trabajo depende del camino aunque el estado inicial y final sean los mismos.', S1)
it(T1, '10 moles de CH₄ (gas ideal) a 300 K se expanden isotérmicamente de 1 dm³ a 10 dm³: i) en forma cuasiestática; ii) contra una presión externa constante de 5 atm. Calcular el trabajo y discutir.',
   'i) −57,4 kJ; ii) −4,56 kJ',
   'i) W = −nRT ln(V₂/V₁) = −10 × 8,314 × 300 × ln 10. ii) W = −5 atm × 9 L × 101,3 J/(atm·L). El camino reversible (cuasiestático) da el trabajo máximo que puede hacer el gas.', S1)
it(T1, '3 moles de gas ideal se expanden isotérmicamente a 27 °C de 20 dm³ a 60 dm³: a) contra una presión externa constante de 1 atm; b) en forma cuasiestática. Calcular W, Q, ΔU y ΔH.',
   'a) W = −4,06 kJ; Q = 4,06 kJ; ΔU = ΔH = 0. b) W = −8,22 kJ; Q = 8,22 kJ; ΔU = ΔH = 0',
   'Isotérmico en gas ideal: ΔU = ΔH = 0 y Q = −W. a) W = −1 atm × 40 L. b) W = −nRT ln 3.', S1)
it(T1, 'Un mol de gas ideal monoatómico a 27 °C y 1 atm se comprime adiabáticamente: a) en una sola etapa contra p_ext constante de 10 atm; b) en forma cuasiestática hasta 10 atm. Calcular T final, W, Q, ΔU y ΔH.',
   'a) Tf = 1380 K; W = 13,45 kJ; Q = 0; ΔU = W; ΔH = 22,45 kJ. b) Tf = 753 K; W = 5,6 kJ; ΔH = 9,43 kJ',
   'a) Q = 0 → nCv(Tf − Ti) = −p_ext(Vf − Vi), con Vf = nRTf/p_ext; se despeja Tf. b) Adiabática reversible: Tf = Ti·(p₂/p₁)^((γ−1)/γ) con γ = 5/3. La compresión irreversible necesita más trabajo y calienta más el gas.', S1)
it(T1, 'Un mol de gas ideal monoatómico a 298 K y 5 atm se expande hasta 1 atm: a) isotérmica y reversiblemente; b) isotérmicamente contra 1 atm; c) adiabática y reversiblemente; d) adiabáticamente contra 1 atm. Calcular Tf, Q, W, ΔU y ΔH.',
   'a) Tf = 298 K; W = −3,98 kJ; Q = 3,98 kJ. b) Tf = 298 K; Q = −W = 1,98 kJ. c) Tf = 156 K; ΔU = W = −1,7 kJ; ΔH = −2,9 kJ. d) Tf = 202,6 K; ΔU = W = −1,19 kJ; ΔH = −1,98 kJ',
   'a) W = −RT ln(p₁/p₂). b) W = −p_ext(V₂ − V₁). c) Tf = Ti(p₂/p₁)^(2/5). d) Cv(Tf − Ti) = −p₂(RTf/p₂ − RTi/p₁). En las isotérmicas ΔU = ΔH = 0; en las adiabáticas Q = 0.', S1)
it(T1, 'Calcular el calor de transición de C(grafito) a C(diamante) si la combustión del diamante tiene ΔH°298 = −94,50 kJ/mol y la del grafito −94,05 kJ/mol.',
   '+0,45 kJ/mol', 'Ley de Hess: grafito → CO₂ (−94,05) y CO₂ → diamante (+94,50). ΔH = ΔHcomb(grafito) − ΔHcomb(diamante).', S1)
it(T1, 'Calcular el calor de formación del N₂O a 298 K con: C(s) + N₂O(g) → CO(g) + N₂(g), ΔH = −192,9 kJ/mol; C(s) + O₂ → CO₂, ΔH = −393,5 kJ/mol; 2 CO + O₂ → 2 CO₂, ΔH = −566,0 kJ/mol.',
   'ΔH°f(N₂O) = 82,4 kJ/mol',
   'Primero ΔH°f(CO) = −393,5 + 283,0 = −110,5 kJ/mol. Luego, de la primera reacción: −192,9 = ΔH°f(CO) − ΔH°f(N₂O).', S1)
it(T1, 'Calcular ΔH de C₂H₄ + H₂ → C₂H₆ con: 2 C₂H₆ + 7 O₂ → 4 CO₂ + 6 H₂O(l), ΔH = −3119,4 kJ; C₂H₄ + 3 O₂ → 2 CO₂ + 2 H₂O(l), ΔH = −1411,0 kJ; H₂ + ½ O₂ → H₂O(l), ΔH = −285,7 kJ.',
   '−137 kJ', 'ΔH = ΔHcomb(C₂H₄) + ΔHcomb(H₂) − ½·ΔH(2 C₂H₆) = −1411,0 − 285,7 + 1559,7.', S1)
it(T1, 'Gas ideal: a) signo de ΔS al aumentar T a V constante; b) signo de ΔS al aumentar V a T constante; c) ΔS de 2 moles de Ar de 300 K a 400 K a V constante; d) ΔS de 2 moles de 300 dm³ a 400 dm³ a T constante.',
   'a) > 0; b) > 0; c) 7,175 J/K; d) 4,782 J/K',
   'c) ΔS = nCv ln(T₂/T₁) con Cv = 3/2 R. d) ΔS = nR ln(V₂/V₁). Más temperatura o más volumen dan más estados accesibles y más entropía.', S2)
it(T1, 'Calcular ΔS para H₂O (hielo, −10 °C) → H₂O (líquido, 50 °C) a 1 atm. Cp hielo = 9 cal/mol·K, Cp agua = 18 cal/mol·K, ΔHfus = 1440 cal/mol.',
   '8,64 cal/K = 36,15 J/K (por mol)',
   'Tres etapas: calentar el hielo de 263 a 273 K (Cp ln T₂/T₁), fundir (ΔH/273) y calentar el agua de 273 a 323 K. Se suman.', S2)
it(T1, 'Calcular ΔS para llevar 3 moles de gas ideal monoatómico de 0 °C y 2 atm a −40 °C y 0,4 atm.',
   '7,233 cal/K = 30,26 J/K', 'ΔS = nCp ln(T₂/T₁) − nR ln(p₂/p₁), con Cp = 5/2 R. El término de presión (que baja 5 veces) supera al de temperatura.', S2)
it(T1, 'Calcular ΔS de H₂O (hielo, 0 °C) → H₂O (vapor, 100 °C) a 1 atm. ΔHfus = 1,44 kcal/mol; ΔHvap = 9,72 kcal/mol; Cp(l) = 18 cal/mol·K.',
   '36,95 cal/K = 154,6 J/K', 'Fusión (1440/273,15) + calentamiento del líquido (18 ln 373,15/273,15) + vaporización (9720/373,15).', S2)
it(T1, 'Se agregan 10 g de hielo a 0 °C a 50 g de agua a 40 °C: a) en un termostato a 40 °C; b) en un recipiente aislado. ¿Cuál es la temperatura final y el ΔS? ΔHf = 334 J/g; cp = 4,18 J/g·K.',
   'a) 1,93 J/K; b) 1,39 J/K (en b la temperatura final se obtiene del balance de calor, cerca de 20 °C)',
   'b) Calor que cede el agua = calor para fundir el hielo y calentar el agua fría hasta Tf. ΔS = fusión (334·10/273,15) + calentamiento del agua de fusión − enfriamiento del agua tibia. Es un proceso espontáneo en sistema aislado: ΔS > 0.', S2,
   ojo=OJG + ' La guía no da la temperatura final en el caso b.')
it(T1, 'Fe₂O₃(s) + 3 H₂(g) → 2 Fe(s) + 3 H₂O(l). Con S° (J/mol·K): Fe₂O₃ 87,40; H₂ 130,684; Fe 27,28; H₂O 69,91 y Cp (J/mol·K): 103,85; 28,824; 25,10; 75,291, calcular: a) ΔS°r a 298 K por mol de agua; b) ΔS°r a 350 K por mol de Fe₂O₃.',
   'a) −71,72 J/K por mol de agua; b) −201,4 J/K',
   'a) ΔS° = ΣS°prod − ΣS°react = −215,2 J/K para la reacción, dividido 3. b) ΔS(350) = ΔS(298) + ΔCp·ln(350/298).', S2)
it(FA, 'Indicar la relación entre los potenciales químicos de las dos fases: a) Hg(l)/Hg(s) en su punto de fusión normal; b) H₂O(l)/H₂O(g) a 99 °C y 1 atm; c) a 100 °C y 1 atm; d) a 101 °C y 1 atm.',
   'a) μ(l) = μ(s); b) μ(l) < μ(g); c) μ(l) = μ(g); d) μ(l) > μ(g)',
   'En la temperatura de transición los potenciales son iguales; por debajo de 100 °C el líquido es la fase estable (menor μ) y por encima lo es el vapor.', S3, k='open')
it(FA, 'Calcular el cambio de potencial químico de un gas ideal que se expande de 1 atm a 0,1 atm a 100 K.',
   'Δμ = −1914 J/mol', 'Δμ = RT ln(p₂/p₁) = 8,314 × 100 × ln 0,1.', S3)
it(T1, 'Una reacción es espontánea a 450 K y tiene ΔH = +34,5 kJ. ¿Qué se concluye sobre ΔS?',
   'ΔS > +76,7 J/K', 'Para que ΔG = ΔH − TΔS < 0 con ΔH > 0 hace falta TΔS > ΔH: ΔS > 34 500/450.', S3)
it(T1, 'Una reacción tiene ΔH = −32 kJ y ΔS = −98 J/K (constantes). a) ¿A qué T vale ΔG = 0? b) Por encima de esa T, ¿es espontánea?',
   'a) 326,5 K; b) No: solo es espontánea por debajo de 326,5 K',
   'T = ΔH/ΔS. Con ΔH y ΔS negativos, el término −TΔS es positivo y crece con T, así que a alta temperatura ΔG > 0.', S3)
it(T1, 'Calcular ΔG si 2 moles de gas ideal a 2 atm y 300 K se expanden isotérmicamente contra 0,1 atm hasta 200 L.',
   'ΔG = −10,45 kJ', 'G es función de estado: ΔG = nRT ln(p₂/p₁) no depende de que el camino sea irreversible. p₂ = nRT/V₂ = 0,246 atm.', S3)
it(FA, 'C(grafito) → C(diamante) a 25 °C y 1 atm. ΔHcomb: grafito −94,0303 kcal/mol, diamante −94,484 kcal/mol; S°: 1,365 y 0,585 cal/mol·K. a) Hallar ΔG; b) ¿cuál es la forma estable?',
   'a) ΔG = 2,87 kJ/mol; b) el grafito', 'ΔH = ΔHcomb(grafito) − ΔHcomb(diamante); ΔS = S(diamante) − S(grafito); ΔG = ΔH − TΔS > 0, así que la transformación no es espontánea.', S3)
it(FA, 'Estimar la temperatura de transición entre estaño blanco y gris a 1 atm (ΔH° blanco → gris = −530 cal/mol; S° blanco 12,52 y gris 10,70 cal/mol·K). ¿Cuál es estable a 25 °C?',
   'a) 291,2 K; b) estaño blanco', 'T = ΔH/ΔS = −530/(10,70 − 12,52). A 298 K, ΔG(blanco → gris) > 0: el blanco es el estable.', S3)
it(FA, 'Calcular los grados de libertad de: a) solución acuosa de sacarosa; b) solución acuosa de sacarosa con vapor de agua; c) agua y benceno líquidos (inmiscibles) con sus vapores.',
   'a) 3; b) 2; c) 1', 'F = C − P + 2. a) C = 2, P = 1. b) C = 2, P = 2. c) C = 2, P = 3.', S3, k='open')
it(FA, 'a) La presión de vapor del CCl₄ aumenta un 4 % por grado cerca de 25 °C. Calcular ΔHvap y estimar la Teb con Trouton. b) La presión de vapor es 843 Torr a 80 °C y 621 Torr a 70 °C: calcular ΔHvap y Teb.',
   'a) ΔHvap = 29,5 kJ/mol; Tb = 327,8 K. b) ΔHvap = 30,7 kJ/mol; Tb = 349,5 K',
   'a) d ln p/dT = ΔHvap/RT² = 0,04 → ΔHvap = 0,04 × R × 298². Trouton: Tb = ΔHvap/90. b) Clausius-Clapeyron con dos puntos y luego se busca T a 760 Torr.', S3)
it(FA, 'Sobre hielo se ejerce una presión de 3,8 × 10⁸ Pa. Hallar la temperatura de fusión. ΔHfus = 1,4363 kcal/mol; Tfus = 273,16 K; densidad del hielo 0,92 y del agua 0,99 g/cm³.',
   'Tfus ≈ 249,6 K', 'Clapeyron: dT/dp = T·ΔV/ΔH. ΔV = 18/0,99 − 18/0,92 cm³/mol es negativo, así que la presión baja el punto de fusión del hielo.', S3)
it(FA, 'La p-cloroanilina funde a 70 °C; su presión de vapor es 5 Torr a 70 °C y 20 Torr a 100 °C. ΔHfus = 4,7 kcal/mol; densidad del sólido 1,45 y del líquido 1,15 g/cm³. a) Calcular ΔHvap, ΔHsub y Teb; ¿cumple Trouton? b) ¿El punto de fusión a 100 atm es mayor o menor que 70 °C?',
   'a) ΔHvap = 49,2 kJ/mol; ΔHsub = 68,8 kJ/mol; Tb = 546 K, no cumple Trouton. b) Mayor que 70 °C',
   'Clausius-Clapeyron entre los dos puntos; ΔHsub = ΔHfus + ΔHvap. b) El líquido es menos denso (ΔV de fusión > 0), así que más presión sube el punto de fusión.', S3)
it(FA, 'Presión de vapor del Hg: 0,08880 Torr (80 °C), 0,2729 (100 °C), 0,7457 (120 °C), 1,845 (140 °C). a) ΔHvap promedio con ln p vs 1/T; b) presión a 160 °C; c) Teb normal.',
   'a) 61,3 kJ/mol; b) 4,18 Torr; c) Teb ≈ 351 °C', 'La pendiente de ln p vs 1/T vale −ΔHvap/R. Con la recta se extrapola a 433 K y a p = 760 Torr.', S3)
it(FA, 'Calcular la presión necesaria para fundir agua a −10 °C si el volumen molar del líquido es 18,01 mL, el del hielo 19,64 mL y ΔS de fusión = +22,04 J/mol·K.',
   '≈ 1333 atm', 'Clapeyron con ΔS: dp/dT = ΔS/ΔV = 22,04 J/K ÷ (−1,63 × 10⁻⁶ m³). Para bajar 10 K hacen falta unos 1,35 × 10⁸ Pa.', S3)
it(FA, 'El benceno hierve a 353,24 K a 1 atm y su presión de vapor es 1,00 × 10⁴ Pa a 20 °C. Calcular ΔHvap y ΔSvap.',
   'ΔHvap = 33,2 kJ/mol; ΔSvap = 93,9 J/mol·K',
   'Clausius-Clapeyron entre (293,15 K; 10 000 Pa) y (353,24 K; 101 325 Pa). ΔSvap = ΔHvap/Teb.', S3,
   ojo=OJG + ' La guía pone «kJ/mol» en ΔS por error; son J/mol·K.')
it(MZ, 'Un recipiente de 5 L se divide en dos compartimientos iguales: N₂ a 1 atm y 25 °C a un lado y H₂ en las mismas condiciones al otro. Calcular ΔS y ΔG de mezcla al quitar el tabique.',
   'ΔSmezcla = 1,17 J/K; ΔGmezcla = −0,35 kJ', 'n de cada gas = pV/RT = 0,102 mol; x = 0,5. ΔS = −n·R·Σxᵢ ln xᵢ; ΔG = −TΔS.', S4)
it(MZ, 'Cuatro compartimientos a 298,15 K y 1 bar contienen 1,0 mol de He, 3,0 de Ne, 2,0 de Ar y 2,5 de Xe. Calcular ΔG y ΔS de mezcla.',
   'ΔGmezcla = −27,8 kJ; ΔSmezcla = 93,3 J/K', 'n total = 8,5 mol; ΔG = nRT Σxᵢ ln xᵢ; ΔS = −ΔG/T.', S4,
   ojo=OJG + ' La guía escribe «kJ/K» en ΔS por error; son J/K.')
it(MZ, 'Una solución de fracción molar 0,6589 en benceno y 0,3411 en tolueno hierve a 88,0 °C a 1 atm. Las presiones de vapor puras a esa T son 957 y 379,5 mmHg. ¿Cuál es la composición del vapor?',
   'y(benceno) = 0,83; y(tolueno) = 0,17', 'Raoult: p₁ = x₁p₁* = 630,6 mmHg y p₂ = 129,4 mmHg (suman 760). Dalton: yᵢ = pᵢ/P.', S4)
it(MZ, 'Un vapor de A y B a 0,8 atm está en equilibrio con una solución ideal. La fracción de A es 0,5 en el vapor y 0,2 en el líquido. Calcular las presiones de vapor de A y B puros. ¿Cuál es más volátil?',
   'p*A = 2 atm; p*B = 0,5 atm', 'pA = yA·P = 0,4 atm = 0,2·p*A; pB = 0,4 atm = 0,8·p*B.', S4,
   ojo=OJG + ' La guía dice que B es más volátil, pero con estos números el más volátil es A (mayor presión de vapor puro, y se enriquece en el vapor: 0,5 frente a 0,2). Parece un error de la guía.')
it(MZ, 'A y B forman una solución ideal; p*A = 200 mmHg y p*B = 75 mmHg. Si el vapor tiene 50 % en mol de A, ¿cuál es el % de A en el líquido y la presión de vapor de la solución?',
   'x(A) = 27,3 %; P = 109,1 mmHg', 'P = p*A·p*B/(p*A + (p*B − p*A)·yA), o bien: xA·200 = xB·75 (porque yA = yB) → xA = 75/275.', S4)
it(MZ, 'Mezcla de 1 mol de benceno y 1 mol de tolueno a 300 K (p* = 103,01 y 32,06 Torr). Al bajar la presión: a) ¿a qué presión aparece el vapor? b) composición de ese vapor; c) ¿a qué presión desaparece la última gota de líquido? d) composición de esa gota; e) presión y composiciones cuando se vaporizó 1 mol (regla de la palanca).',
   'a) 67,53 Torr; b) y(benceno) = 0,763; c) 48,90 Torr; d) x(benceno) = 0,237; e) 57,47 Torr, x(benceno) = 0,36, y(benceno) = 0,64',
   'a) Punto de burbuja: P = 0,5·103,01 + 0,5·32,06. c) Punto de rocío: el vapor tiene la composición global, P = 1/(0,5/103,01 + 0,5/32,06). e) Con la mitad vaporizada, z = 0,5 queda en el punto medio entre x e y.', S4)
it(MZ, 'Se disuelven 10 g de un soluto no volátil en 180 g de agua. Calcular la disminución relativa de la presión de vapor si la masa molar del soluto es: a) 100; b) 200; c) 10 000 g/mol.',
   'a) 0,0099; b) 0,005; c) 1 × 10⁻⁴', 'Δp/p* = x(soluto) = n(soluto)/(n(soluto) + 10 mol de agua). Con solutos de masa molar alta el efecto es mínimo: por eso para macromoléculas se usa la presión osmótica.', S4)
it(MZ, '¿Cuál es la presión de vapor a 100 °C de una solución de 15,6 g de agua y 1,68 g de sacarosa?',
   '755,4 mmHg', 'x(agua) = (15,6/18)/(15,6/18 + 1,68/342) y P = x(agua)·760 mmHg.', S4)
it(MZ, '1 g de ácido benzoico disuelto en 25 g de benceno baja el punto de congelación 1,68 °C (Kc = 5,12 K·kg/mol). Calcular su masa molar.',
   '≈ 122 g/mol', 'm = ΔT/Kc = 0,328 mol/kg; n = 0,328 × 0,025 kg; M = 1 g / n.', S4)
it(MZ, 'A 25 °C, 2,50 g de una sustancia en 250 cm³ de solución dan una presión osmótica de 400 Pa. ¿Cuál es su masa molar?',
   '≈ 62 kg/mol (62 000 g/mol)', 'Π = cRT → c = 400/(8,314 × 298) mol/m³ = 0,161 mol/m³; n = c × 2,5 × 10⁻⁴ m³; M = m/n. Es típico de una proteína.', S4)
it(RE, 'Para mezclas acetona (A) – cloroformo (C) a 25 °C: xC 0 / 0,2 / 0,4 / 0,6 / 0,8 / 1; pC 0 / 35 / 82 / 142 / 219 / 293 Torr; pA 347 / 270 / 185 / 102 / 37 / 0 Torr. a) ¿En qué rango cada uno cumple Raoult o Henry? b) Hallar las constantes de Henry.',
   'a) Con xC < 0,2 la acetona cumple Raoult y el cloroformo Henry; con xC > 0,9, al revés. b) Kᴴ(cloroformo) = 165 Torr; Kᴴ(acetona) = 175 Torr',
   'Kᴴ es la pendiente inicial de pᵢ vs xᵢ cuando xᵢ → 0. Las presiones quedan por debajo de Raoult: desvío negativo, por el puente de hidrógeno entre el H del cloroformo y el O de la acetona.', S4, k='open')
it(RE, 'Con los mismos datos de acetona–cloroformo, calcular la actividad y el coeficiente de actividad del cloroformo: a) como disolvente (referencia Raoult); b) como soluto (referencia Henry).',
   'a) xC 0,6: a = 0,48, γ = 0,81; xC 0,8: a = 0,75, γ = 0,93; xC 1: a = γ = 1. b) xC 0,4: a = 0,50, γ = 1,24; xC 0,2: a = 0,21, γ = 1,06',
   'Raoult: a = pC/p*C (con p* = 293 Torr). Henry: a = pC/Kᴴ (165 Torr). γ = a/x.', S5, k='open')
it(EQ, 'A(g) + B(g) ⇄ 2 C(g) + 3 D(g): se introducen 15 mmol de A y 18 mmol de B a 600 K. En el equilibrio hay 10 mmol de C y la presión total es 1085 Torr. Calcular Kp y ΔG° (gases ideales).',
   'Kp = 0,0687; ΔG° = 13,3 kJ/mol',
   'Se formaron 10 mmol de C, así que reaccionaron 5 de A y 5 de B y se formaron 15 de D. Moles totales = 10 + 13 + 10 + 15 = 48 mmol. pᵢ = yᵢ × 1085/760 atm; Kp = pC²·pD³/(pA·pB); ΔG° = −RT ln Kp.', S6)
it(EQ, 'A 395 °C, CO y Cl₂ con presiones iniciales de 342,0 y 351,4 Torr forman COCl₂ a volumen constante. En el equilibrio la presión total es 439,5 Torr. Calcular Kp y ΔG°.',
   'Kp = 22,49; ΔG° = 17,3 kJ/mol', 'Por cada x Torr de COCl₂ formado la presión baja x: 693,4 − x = 439,5. Kp = pCOCl₂/(pCO·pCl₂) en atm.', S6,
   ojo=OJG + ' Con Kp > 1, ΔG° debería ser negativo (≈ −17,3 kJ/mol); el signo de la guía parece un error.')
it(EQ, 'Una reacción exotérmica entre gases ideales con Δn > 0 está a temperatura constante. ¿Cómo afectan a Kp y al desplazamiento: a) agregar un reactivo; b) agregar un gas inerte; c) aumentar la presión; d) aumentar el volumen; e) cambiar la temperatura?',
   'a) Desplaza a productos; Kp no cambia. b) Kp no cambia; a V constante no hay desplazamiento, a p constante sí (hacia productos). c) Hacia reactivos. d) Hacia productos. e) Si sube T, hacia reactivos (Kp baja); si baja T, hacia productos.',
   'Solo la temperatura cambia K. Las demás perturbaciones cambian Q y el sistema se mueve para volver a K.', S6, k='open')
it(EQ, 'PCl₅ ⇄ PCl₃ + Cl₂ a 250 °C y 2 atm, partiendo de PCl₅ puro; en el equilibrio hay 40,7 % en volumen de Cl₂. Calcular α, las presiones parciales, Kp y ΔG°.',
   'α = 0,686; p(PCl₅) = 0,3725 atm; p(PCl₃) = p(Cl₂) = 0,814 atm; Kp = 1,78; ΔG° = −2,504 kJ/mol',
   'Moles: 1 − α, α, α; total 1 + α. y(Cl₂) = α/(1 + α) = 0,407. Kp = α²P/(1 − α²).', S6)
it(EQ, 'N₂O₄ ⇄ 2 NO₂ a 25 °C (ΔH°f 9,16 y 33,18 kJ/mol; S° 304,29 y 240,06 J/mol·K). a) Composición en el equilibrio a 1 atm partiendo de 0,5 mol de N₂O₄ y 0,3 de NO₂. b) α partiendo de 1 mol de N₂O₄: i) a 1 atm; ii) con 5 mol de Ar a 1 atm; iii) con 5 mol de Ar a volumen constante.',
   'a) y(N₂O₄) = 0,686; y(NO₂) = 0,314. b) i) α = 0,186; ii) α = 0,378; iii) α = 0,186',
   'ΔG° = ΔH° − TΔS° → Kp ≈ 0,14. ii) El argón a presión constante diluye: es como bajar la presión y favorece el lado con más moles. iii) A volumen constante las presiones parciales no cambian y α tampoco.', S6)
it(EL, 'La conductividad de una solución 0,02 N de BaCl₂ a 25 °C es 0,002382 Ω⁻¹ cm⁻¹. Hallar: a) la conductividad equivalente; b) α, si Λ° = 139,98 S cm² eq⁻¹; c) el coeficiente osmótico.',
   'a) 119,1 S cm² eq⁻¹; b) 0,85; c) 0,9', 'Λeq = 1000·κ/N; α = Λ/Λ°; i = 1 + 2α y g = i/3.', S7)
it(EL, 'Calcular la fuerza iónica de: NaCl 0,001 m; NaOH 0,01 m; CaCl₂ 0,05 m; H₂SO₄ 0,01 m; ZnSO₄ 0,005 m.',
   '0,001; 0,01; 0,15; 0,03; 0,02 m', 'I = ½Σmᵢzᵢ². Para 1:1 I = m; para CaCl₂ y H₂SO₄ (2:1) I = 3m; para ZnSO₄ (2:2) I = 4m.', S7)
it(EL, 'Con la ley límite de Debye-Hückel (A = 0,509), calcular γ± para: NaCl 0,001 m; NaOH 0,01 m; CaCl₂ 0,05 m; H₂SO₄ 0,01 m; ZnSO₄ 0,005 m.',
   '0,964; 0,889; 0,403; 0,666; 0,515', 'log γ± = −A·|z₊z₋|·√I, con las I del problema anterior. A mayor carga de los iones, menor γ±.', S7)
it(EL, 'Una solución de NiSO₄ 0,05 m congela a −0,118 °C y tiene κ = 0,00508 Ω⁻¹ cm⁻¹; Λ° = 133,4 Ω⁻¹ cm² eq⁻¹. Calcular α: a) por conductividad; b) por crioscopía (Kc = 1,86).',
   'a) 0,38; b) 0,27', 'a) N = 0,1 eq/L; Λ = 1000κ/N; α = Λ/Λ°. b) i = ΔT/(Kc·m) y α = i − 1 (ν = 2).', S7)
it(CI, 'X(g) → P(g) tiene velocidad 0,014 mol L⁻¹ s⁻¹ con [X] = 0,50 M. Calcular k si la reacción fuera de orden: a) 0; b) 1; c) 2.',
   'a) 0,014 mol L⁻¹ s⁻¹; b) 0,028 s⁻¹; c) 0,056 L mol⁻¹ s⁻¹', 'k = v/[X]ⁿ con [X] = 0,50 M. Las unidades de k dependen del orden.', S8,
   ojo=OJG + ' El enunciado dice [X] = 1,0 M para k, pero las respuestas salen de usar 0,50 M.')
it(CI, 'SO₂Cl₂ → SO₂ + Cl₂ es de primer orden. En 5000 s la presión del reactivo baja de 1 a 0,895 atm. Calcular k y t½.',
   'k = 2,22 × 10⁻⁵ s⁻¹; t½ = 31 222 s', 'Primer orden: ln(p₀/p) = kt; t½ = ln 2/k.', S8)
it(CI, 'Una sustancia se descompone con cinética de segundo orden, k = 6,8 × 10⁻⁴ L mol⁻¹ s⁻¹. Calcular t½ con [A]₀ = 0,05 M y 0,01 M.',
   'a) 8 h 10 min 12 s; b) 40 h 51 min', 'Segundo orden: t½ = 1/(k[A]₀). A diferencia del primer orden, depende de la concentración inicial.', S8)
it(CI, 'Datos: [A] = 2,3 × 10⁻⁴, [B] = 3,1 × 10⁻⁵, v = 5,2 × 10⁻⁴; [A] = 4,6 × 10⁻⁴, [B] = 6,2 × 10⁻⁵, v = 4,16 × 10⁻³; [A] = 9,23 × 10⁻⁴, [B] = 6,2 × 10⁻⁵, v = 1,664 × 10⁻² (M y M/s). Hallar los órdenes y k.',
   'Orden 2 en A, 1 en B, total 3; k = 3,17 × 10⁵ L² mol⁻² s⁻¹', 'Del 2.º al 3.º experimento solo se duplica A y v se cuadruplica: orden 2. Del 1.º al 2.º se duplican ambos y v se multiplica por 8 = 2²·2: orden 1 en B.', S8)
it(CI, '2 O₃ → 3 O₂. Datos: pO₃ 0,20 / 0,20 / 0,40 mmHg; pO₂ 0,50 / 1,0 / 1,0 mmHg; v 6,0 / 3,0 / 12 mmHg/s. Determinar la ecuación de velocidad.',
   'v = 75 s⁻¹ · pO₃² · pO₂⁻¹ (en mmHg/s)', 'Al duplicar O₂, v se reduce a la mitad: orden −1 en O₂. Al duplicar O₃, v se cuadruplica: orden 2. k = 6,0 × 0,50/0,20².', S8)
it(CI, 'Sacarosa en HCl 0,5 M a 25 °C: t (min) 0, 39, 80, 140, 210; [sacarosa] 0,316, 0,274, 0,238, 0,190, 0,146 M. ¿Primer o segundo orden? Calcular k.',
   'Primer orden; k = 3,7 × 10⁻³ min⁻¹', 'ln[S] vs t da una recta (ln(0,316/0,146)/210 ≈ 3,7 × 10⁻³); 1/[S] vs t no. Es seudo-primer orden porque el agua está en gran exceso.', S8)
it(CI, 'a) ¿Cuál es la Ea de una reacción cuya k se triplica al pasar de 20 a 30 °C? b) Calcular la Ea que implica la regla de que 10 °C más duplican la velocidad, a 100 °C y a 1000 °C.',
   'a) 83,0 kJ/mol; b) 82,3 kJ/mol a 100 °C y 941 kJ/mol a 1000 °C (la regla no vale a altas T)', 'Arrhenius: ln(k₂/k₁) = (Ea/R)(1/T₁ − 1/T₂).', S8)
it(CI, 'H₂ + I₂: k = 2,45 × 10⁻⁵ L/mol s a 302 °C y 0,950 L/mol s a 508 °C. a) Ea y factor de frecuencia; b) velocidad a 400 °C con ambos reactivos 0,1 M (primer orden en cada uno); c) Ea inversa si ΔH = 28 kJ/mol.',
   'a) Ea = 190,96 kJ/mol; b) v = 8,23 × 10⁻⁵ mol/L s; c) Ea inversa = 162,96 kJ/mol', 'Arrhenius con los dos puntos; A = k·e^(Ea/RT). c) Ea(directa) − Ea(inversa) = ΔH.', S8)
it(CI, 'Una reacción enzimática a 36 °C es 10 veces más rápida que sin enzima (todo lo demás igual). ¿Cuánto baja la Ea?',
   '≈ 5,9 kJ/mol', 'Con el mismo factor A: k_cat/k = e^(ΔEa/RT) = 10 → ΔEa = RT ln 10 = 8,314 × 309 × 2,303.', S8)

SP = 'Fisicoquímica · ejercicios de preparación del 1.er parcial 2023 (prof. Arellano)'
SI = 'Fisicoquímica · integrador 2023 (prof. Arellano)'
OJC = 'Resuelto por Claude con código. El archivo de la cátedra no trae la resolución o la trae a mano.'
def ip(t, q, a, s, src, w='', ojo=OJC):
    x = {'id': f'fqP-{len([i for i in items if i["id"].startswith("fqP")])+1:03d}', 'm': 'fq', 'k': 'prob', 't': t, 'q': q, 'a': a, 's': s, 'src': src, 'ojo': ojo}
    if w: x['w'] = w
    items.append(x)

ip(T1, 'Dos moles de un gas ideal diatómico a 4,5 atm ocupan 10 dm³. Primero se enfría a volumen constante hasta la presión externa de 2 atm; luego duplica su volumen contra esa presión constante; después vuelve a duplicar el volumen en forma isotérmica cuasiestática, y por último una compresión adiabática cuasiestática lo devuelve a la temperatura inicial. Calcular los estados y W, ΔU, Q, ΔH y ΔS de cada paso.',
   'Estados: 1 (4,5 atm; 10 dm³; 274 K), 2 (2 atm; 10 dm³; 122 K), 3 (2 atm; 20 dm³; 244 K), 4 (1 atm; 40 dm³; 244 K), 5 (1,51 atm; 29,8 dm³; 274 K). Totales: W = −3569 J; Q = +3569 J; ΔU = ΔH = 0; ΔS = 18,16 J/K',
   [{'t': 'Estados', 'f': 'T = pV/nR; en 4 → 5: p₅ = p₄(T₅/T₄)^(γ/(γ−1)), γ = 7/5', 'e': 'T₁ = 4,5·10/(2·0,08206) = 274 K; T₂ = 122 K; T₃ = 244 K; p₄ = 1 atm; p₅ = 1,51 atm; V₅ = 29,8 dm³', 'r': '5 estados'},
    {'t': '1 → 2 isocórico', 'f': 'W = 0; ΔU = Q = nCvΔT; ΔH = nCpΔT; ΔS = nCv ln(T₂/T₁)', 'e': 'Cv = 5/2 R, Cp = 7/2 R', 'r': 'ΔU = Q = −6332 J; ΔH = −8865 J; ΔS = −33,71 J/K'},
    {'t': '2 → 3 isobárico', 'f': 'W = −pΔV; ΔU = nCvΔT; Q = ΔH = nCpΔT; ΔS = nCp ln(T₃/T₂)', 'e': 'W = −2 atm × 10 L × 101,3', 'r': 'W = −2027 J; ΔU = 5066 J; Q = ΔH = 7092 J; ΔS = 40,34 J/K'},
    {'t': '3 → 4 isotérmico reversible', 'f': 'W = −nRT ln(V₄/V₃); Q = −W; ΔS = nR ln 2', 'e': 'T = 244 K', 'r': 'W = −2809 J; Q = 2809 J; ΔU = ΔH = 0; ΔS = 11,53 J/K'},
    {'t': '4 → 5 adiabático reversible', 'f': 'Q = 0; ΔU = W = nCvΔT; ΔS = 0', 'e': 'De 244 K a 274 K', 'r': 'W = ΔU = 1266 J; ΔH = 1773 J'},
    {'t': 'Totales', 'e': 'T final = T inicial: ΔU = ΔH = 0', 'r': 'W = −3569 J; Q = 3569 J; ΔS = 18,16 J/K'}],
   SP, w='El estado final no es el inicial: tiene la misma temperatura pero otra presión y otro volumen, por eso ΔS total no es cero.',
   ojo=OJC + ' La lectura de las etapas sigue la resolución manuscrita que está en el Drive (isocórica, isobárica, isotérmica y adiabática).')
ip(T1, 'Combustión del metanol: CH₃OH(l) + 3/2 O₂ → CO₂ + 2 H₂O(l). Datos: ΔH°f CH₃OH −238,66, CO₂ −393,51, H₂O −285,83 kJ/mol; ΔHvap CH₃OH 35,21 y H₂O 40,7 kJ/mol; ΔSvap 104,1 y 109,1 J/mol·K; Cp (J/K·mol) CH₃OH 81,6, O₂ 29,355, CO₂ 37,11, H₂O 75,291. a) ΔH°r a 298 K; b) ΔCp; c) ΔG del cambio de fase del agua a 373 K. ¿Es espontáneo?',
   'a) −726,51 kJ/mol; b) ΔCp = 62,06 J/K (ΔCp·ΔT hasta 370 K = +4,47 kJ); c) ΔG ≈ 0: a 373 K el agua está en equilibrio líquido-vapor',
   [{'t': 'ΔH°r a 298 K', 'f': 'ΣΔH°f productos − ΣΔH°f reactivos', 'e': '2(−285,83) + (−393,51) − (−238,66)', 'r': '−726,51 kJ/mol'},
    {'t': 'ΔCp de la reacción', 'f': 'ΣCp productos − ΣCp reactivos', 'e': '2(75,291) + 37,11 − 1,5(29,355) − 81,6', 'r': '62,06 J/K'},
    {'t': 'ΔG de vaporización del agua a 373 K', 'f': 'ΔG = ΔH − TΔS', 'e': '40,7 − 373 × 0,1091', 'r': '≈ 0,006 kJ/mol ≈ 0: equilibrio, no es espontáneo en ningún sentido'}],
   SP, ojo=OJC + ' La resolución manuscrita del Drive calcula ΔH a 370 K sumando la vaporización del metanol (−687 kJ/mol). Como el metanol es reactivo, su vaporización debería restarse: ≈ −757 kJ/mol. Consultalo con la cátedra.')
ip(FA, 'El níquel funde a 1452 °C; la presión de vapor del líquido es 1,316 × 10⁻⁴ atm a 1606 °C y 1,316 × 10⁻³ atm a 1805 °C; ΔHfus = 17,47 kJ/mol. Calcular ΔHvap, ΔHsub y el punto de ebullición normal; comparar con Trouton.',
   'ΔHvap ≈ 375,7 kJ/mol; ΔHsub ≈ 393,1 kJ/mol; Teb (Clausius-Clapeyron) ≈ 2990 K; Trouton daría ≈ 4270 K: no se cumple en metales',
   [{'t': 'ΔHvap', 'f': 'ln(p₂/p₁) = (ΔHvap/R)(1/T₁ − 1/T₂)', 'e': 'ln 10 = (ΔHvap/8,314)(1/1879,15 − 1/2078,15)', 'r': '375,7 kJ/mol'},
    {'t': 'ΔHsub', 'f': 'ΔHsub = ΔHfus + ΔHvap', 'e': '17,47 + 375,67', 'r': '393,1 kJ/mol'},
    {'t': 'Teb normal', 'f': 'Clausius-Clapeyron hasta p = 1 atm', 'e': '1/Tb = 1/2078,15 − R·ln(1/1,316 × 10⁻³)/ΔHvap', 'r': '≈ 2990 K'},
    {'t': 'Trouton', 'f': 'Tb ≈ ΔHvap/88', 'e': '375 670/88', 'r': '≈ 4270 K: muy lejos; los metales no cumplen Trouton'}], SP)
ip(MZ, 'Un recipiente a 400 K se divide en dos compartimientos: 3 L a 2 atm y 6 L a 2 atm, con gases distintos. Calcular ΔS y ΔG de mezcla (totales y molares) al retirar el tabique. Moles con 4 decimales y fracciones molares con 2.',
   'ΔS = 2,89 J/K; ΔG = −1,2 kJ (por mol de mezcla: 5,27 J/K y −2,11 kJ/mol)',
   [{'t': 'Moles', 'f': 'n = pV/RT', 'e': '2·3/(0,08206·400) y 2·6/(0,08206·400)', 'r': 'n₁ = 0,1828; n₂ = 0,3656; total 0,5484 mol'},
    {'t': 'Fracciones molares', 'e': '0,1828/0,5484', 'r': 'x₁ = 0,33; x₂ = 0,67'},
    {'t': 'Entropía de mezcla', 'f': 'ΔS = −nR(x₁ ln x₁ + x₂ ln x₂)', 'e': '−0,5484 × 8,314 × (0,33 ln 0,33 + 0,67 ln 0,67)', 'r': '2,89 J/K'},
    {'t': 'Energía libre de mezcla', 'f': 'ΔG = −TΔS', 'e': '−400 × 2,89', 'r': '−1,16 kJ ≈ −1,2 kJ'}], SI)
ip(MZ, 'Una mezcla líquida de benceno (1) y tolueno (2) tiene presión de vapor de 50 mmHg; p₁* = 95,1 y p₂* = 28,4 mmHg. Calcular las presiones parciales y la composición del vapor.',
   'p₁ = 30,8 mmHg; p₂ = 19,2 mmHg; y₁ = 0,62; y₂ = 0,38',
   [{'t': 'Composición del líquido', 'f': 'P = p₂* + (p₁* − p₂*)·x₁', 'e': 'x₁ = (50 − 28,4)/(95,1 − 28,4)', 'r': 'x₁ = 0,324'},
    {'t': 'Presiones parciales (Raoult)', 'e': '0,324 × 95,1 y 0,676 × 28,4', 'r': 'p₁ = 30,8; p₂ = 19,2 mmHg'},
    {'t': 'Vapor (Dalton)', 'f': 'y = p/P', 'e': '30,8/50', 'r': 'y₁ = 0,62; y₂ = 0,38'}], SI)
ip(MZ, 'Hallar la masa molar de una sustancia que, al disolver 10 g en 50 mL de agua, baja el punto de fusión 5,17 K (Kc = 2,38 K·kg/mol, dato del examen).',
   'MM ≈ 92 g/mol',
   [{'t': 'Molalidad', 'f': 'm = ΔT/Kc', 'e': '5,17/2,38', 'r': '2,17 mol/kg'},
    {'t': 'Moles de soluto', 'e': '2,17 × 0,050 kg', 'r': '0,1086 mol'},
    {'t': 'Masa molar', 'e': '10 g / 0,1086 mol', 'r': '92 g/mol'}], SI,
   ojo=OJC + ' El Kc real del agua es 1,86; se usa el valor que da el enunciado.')

ids = {x['id'] for x in d['items']}
new = [x for x in items if x['id'] not in ids]
for x in new: x['t0'] = x['t']
d['items'].extend(new)
json.dump(d, open(P, 'w'), ensure_ascii=False)
print('fq items', len(d['items']), 'nuevos', len(new), 'teoria', len(d['teoria']))
