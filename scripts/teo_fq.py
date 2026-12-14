T = []
def add(t, tit, p, tb=None):
    d = {"t": t, "tit": tit, "p": p}
    if tb: d["tb"] = tb
    T.append(d)

add("Termodinámica: primera y segunda ley", "Primera y segunda ley de la termodinámica", [
 "Primera ley: ΔU = Q + W (con W como trabajo recibido por el sistema; algunas cátedras usan ΔU = Q − W con W hecho por el sistema). U y H son funciones de estado; Q y W dependen del camino. H = U + pV; a presión constante ΔH = Qp; a volumen constante ΔU = Qv.",
 "Gas ideal: ΔU = nCvΔT y ΔH = nCpΔT siempre; Cp − Cv = R. Monoatómico Cv = 3/2 R, Cp = 5/2 R (γ = 5/3); diatómico Cv = 5/2 R, Cp = 7/2 R (γ = 7/5).",
 "Procesos: isotérmico reversible W = −nRT ln(V₂/V₁), ΔU = 0, Q = −W; isobárico W = −pΔV, Q = ΔH; isocórico W = 0, Q = ΔU; adiabático Q = 0, ΔU = W; si es reversible pVᵞ = cte y T₂/T₁ = (V₁/V₂)^(γ−1) = (p₂/p₁)^((γ−1)/γ). Contra presión externa constante (irreversible) W = −p_ext ΔV.",
 "Termoquímica: ley de Hess (la entalpía de reacción es la suma de las de etapas que llevan de reactivos a productos), ΔH°r = ΣΔH°f productos − ΣΔH°f reactivos = ΣΔHcomb reactivos − ΣΔHcomb productos. Ley de Kirchhoff: ΔH(T₂) = ΔH(T₁) + ΔCp(T₂ − T₁).",
 "Segunda ley: en un sistema aislado la entropía aumenta en los procesos espontáneos. ΔS = Q_rev/T. Gas ideal: ΔS = nCv ln(T₂/T₁) + nR ln(V₂/V₁) = nCp ln(T₂/T₁) − nR ln(p₂/p₁). Calentamiento a p constante: ΔS = nCp ln(T₂/T₁). Cambio de fase: ΔS = ΔH/T. En un ciclo todas las funciones de estado suman cero.",
 "Energía libre de Gibbs: ΔG = ΔH − TΔS; a T y p constantes el proceso es espontáneo si ΔG < 0 y está en equilibrio si ΔG = 0. ΔG° = −RT ln K. Tercera ley: la entropía de un cristal perfecto a 0 K es cero."
])

add("Equilibrio de fases", "Equilibrio de fases: Clapeyron, Clausius-Clapeyron y regla de las fases", [
 "Regla de las fases de Gibbs: F = C − P + 2 (grados de libertad = componentes − fases + 2). En el punto triple de una sustancia pura F = 0.",
 "Ecuación de Clapeyron (cualquier transición): dp/dT = ΔH/(TΔV). Para la fusión se usa con ΔV del sólido al líquido: casi vertical en el diagrama p-T; en el agua la pendiente es negativa porque el hielo es menos denso.",
 "Clausius-Clapeyron (vaporización o sublimación, vapor ideal y volumen de la fase condensada despreciable): ln(p₂/p₁) = −(ΔH/R)(1/T₂ − 1/T₁). Permite obtener ΔHvap con dos presiones de vapor, o la temperatura de ebullición a otra presión. ΔHsub = ΔHfus + ΔHvap.",
 "Regla de Trouton: ΔSvap = ΔHvap/Teb ≈ 85-88 J/(K·mol) para líquidos no asociados; no se cumple bien en líquidos con puentes de hidrógeno (agua, alcoholes) que tienen ΔS mayor."
])

add("Mezclas, soluciones ideales y propiedades coligativas", "Mezclas de gases, soluciones y propiedades coligativas", [
 "Mezcla de gases ideales: ley de Dalton p_total = Σ pᵢ, con pᵢ = xᵢ p_total. Al mezclar gases ideales a T constante ΔH = 0 y ΔS_mezcla = −nR Σ xᵢ ln xᵢ > 0 (espontáneo).",
 "Solución ideal: ley de Raoult pᵢ = xᵢ pᵢ*; la presión total es lineal con la fracción molar y el vapor se enriquece en el componente más volátil (yᵢ = pᵢ/p_total). Ley de Henry para solutos gaseosos diluidos: p = k_H x.",
 "Propiedades coligativas (dependen del número de partículas de soluto): descenso relativo de la presión de vapor Δp/p* = x_soluto; descenso crioscópico ΔTc = Kc·m; ascenso ebulloscópico ΔTe = Ke·m (agua: Kc = 1,86 y Ke = 0,52 K·kg/mol); presión osmótica π = cRT (van't Hoff). Para electrolitos se multiplica por el factor i de van't Hoff. Sirven para calcular masas molares e isotonizar soluciones."
])

add("Cinética química", "Cinética química", [
 "La velocidad de reacción es v = k[A]ᵃ[B]ᵇ; el orden respecto de cada reactivo se determina experimentalmente (método de las velocidades iniciales: comparar experiencias en que cambia la concentración de un solo reactivo).",
 "Orden cero: [A] = [A]₀ − kt, t½ = [A]₀/(2k). Primer orden: ln[A] = ln[A]₀ − kt, t½ = 0,693/k (independiente de la concentración; típico de degradación de fármacos y decaimiento radiactivo). Segundo orden: 1/[A] = 1/[A]₀ + kt, t½ = 1/(k[A]₀). Se identifica el orden por la gráfica que da recta.",
 "Arrhenius: k = A·e^(−Ea/RT); ln(k₂/k₁) = −(Ea/R)(1/T₂ − 1/T₁). Es la base de los estudios de estabilidad acelerada. Los catalizadores bajan la energía de activación sin cambiar el equilibrio."
])
