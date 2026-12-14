import json
T1='Termodinámica: primera y segunda ley'
T2='Mezclas, soluciones ideales y propiedades coligativas'
T3='Cinética química'
I=[]
def add(it): it['id']='fq-%03d'%(len(I)+1); it['m']='fq'; I.append(it)
SRC='Segundo parcial de Fisicoquímica 18/06/2022 (resuelto, con fórmulas de la cátedra)'
add({'k':'prob','t':T2,'q':'Un recipiente de 6 L está dividido en dos compartimientos. Uno ocupa dos tercios del volumen total y contiene un gas A a 2 atm; en el otro hay un gas B a 1 atm. El recipiente tiene un termostato a 27 °C. Calculá la entropía y la energía libre de Gibbs de mezcla cuando se quita el tabique. Asumí gases ideales.',
 'a':'Δmezcla S = 1,69 J/K y Δmezcla G = −507 J (≈ −0,51 kJ)','src':SRC,
 's':[{'t':'Moles de cada gas','f':'n = P·V / (R·T)','e':'nA = 2 atm · 4 L / (0,08206 · 300 K) = 0,325 mol; nB = 1 atm · 2 L / (0,08206 · 300 K) = 0,0812 mol','r':'nT = 0,406 mol'},
      {'t':'Fracciones molares','e':'xA = 0,325/0,406 = 0,80; xB = 0,20','r':'xA = 0,8; xB = 0,2'},
      {'t':'Entropía de mezcla','f':'Δmez S = −nT·R·Σ xi·ln xi','e':'−0,406 · 8,3145 · (0,8·ln0,8 + 0,2·ln0,2) = −3,377 · (−0,5004)','r':'Δmez S = 1,69 J/K'},
      {'t':'Energía de Gibbs','f':'Δmez G = Δmez H − T·Δmez S, y para gases ideales Δmez H = 0 ⇒ Δmez G = −T·Δmez S','e':'−300 K · 1,69 J/K','r':'Δmez G = −507 J'}],
 'w':'En la mezcla de gases ideales no hay interacciones nuevas, así que ΔH = 0 y todo el ΔG viene de la entropía: la mezcla es espontánea (ΔG < 0) solo por el aumento de desorden. Ojo con usar R en dos unidades: 0,08206 L·atm/K·mol para calcular moles y 8,3145 J/K·mol para la entropía.'})
add({'k':'prob','t':T2,'q':'El metanol (1) y el etanol (2) forman una solución ideal. A una temperatura T las presiones de vapor de los compuestos puros son 3,47×10⁴ Pa y 1,80×10⁴ Pa. Si el vapor sobre la mezcla tiene 80 % molar de metanol: a) ¿cuál es la fracción molar de metanol en la fase líquida? b) ¿cuál es la presión de vapor de la solución?',
 'a':'a) x₁ ≈ 0,67 · b) PT ≈ 2,9×10⁴ Pa','src':SRC,
 's':[{'t':'Planteo','f':'Raoult: Pi = xi·Pi*  |  Dalton: Pi = yi·PT','e':'0,8·PT = x₁·3,47×10⁴ y 0,2·PT = (1−x₁)·1,80×10⁴'},
      {'t':'Dividir las dos ecuaciones para eliminar PT','e':'0,8/0,2 = [x₁·3,47] / [(1−x₁)·1,80] ⇒ 4 = 3,47·x₁ / (1,80·(1−x₁))','r':'7,2 − 7,2·x₁ = 3,47·x₁'},
      {'t':'Despejar x₁','e':'x₁ = 7,2 / 10,67','r':'x₁ = 0,675 ≈ 0,67'},
      {'t':'Presión total','e':'PT = x₁·P₁*/y₁ = 0,675·3,47×10⁴ / 0,8','r':'PT ≈ 2,9×10⁴ Pa'}],
 'w':'El vapor siempre está enriquecido en el componente más volátil: acá y₁ = 0,80 pero x₁ = 0,67, porque el metanol tiene mayor presión de vapor. Si te da y menor que x, revisá el planteo.'})
add({'k':'prob','t':T2,'q':'A 27 °C una solución que contiene 18 g de una sustancia en 500 cm³ de solución ejerce una presión osmótica de 4,99×10⁵ Pa. ¿Cuál es la masa molar de la sustancia? Suponiendo que el solvente es agua, ¿cuánto desciende el punto de fusión? (Kc = 1,86 K·kg/mol)',
 'a':'MM = 180 g/mol y ΔTc = 0,372 K (desciende 0,372 °C)','src':SRC,
 's':[{'t':'Pasar la presión a atm','e':'4,99×10⁵ Pa / 101325 Pa/atm','r':'Π = 4,92 atm'},
      {'t':'Moles de soluto','f':'Π = (n/V)·R·T ⇒ n = Π·V/(R·T)','e':'4,92 atm · 0,5 L / (0,08206 · 300 K)','r':'n = 0,100 mol'},
      {'t':'Masa molar','f':'MM = masa / moles','e':'18 g / 0,1 mol','r':'MM = 180 g/mol'},
      {'t':'Descenso crioscópico','f':'ΔTc = Kc·m, con m = moles soluto / kg solvente','e':'1,86 · (0,1 mol / 0,5 kg)','r':'ΔTc = 0,372 K'}],
 'w':'Se asume que la solución es diluida, así que los 500 cm³ de solución se toman como 0,5 kg de agua. El resultado de 180 g/mol da la pista de que podría ser glucosa.'})
add({'k':'prob','t':T3,'q':'La descomposición del pentóxido de dicloro, Cl₂O₅ ⇄ Cl₂O₃ + O₂, es de orden cero respecto del oxígeno. Con estos datos de velocidad inicial, determiná la ley de velocidad.\n\nExp 1: [Cl₂O₅] = 2 · [Cl₂O₃] = 3 · v = 1,603\nExp 2: [Cl₂O₅] = 2 · [Cl₂O₃] = 6 · v = 0,401\nExp 3: [Cl₂O₅] = 4 · [Cl₂O₃] = 6 · v = 0,567',
 'a':'v = 10,2 · [Cl₂O₅]^0,5 · [Cl₂O₃]^−2 (orden 0,5 en Cl₂O₅, orden −2 en Cl₂O₃ y orden total −1,5)','src':SRC,
 's':[{'t':'Comparar exp 1 y 2 (cambia solo Cl₂O₃)','e':'1,603/0,401 = (3/6)^m ⇒ 4 = (1/2)^m','r':'m = −2'},
      {'t':'Comparar exp 2 y 3 (cambia solo Cl₂O₅)','e':'0,401/0,567 = (2/4)^n ⇒ 0,707 = (1/2)^n ⇒ n = ln0,707/ln0,5','r':'n = 0,5'},
      {'t':'Calcular k con cualquier experimento','f':'k = v / ([Cl₂O₅]^0,5·[Cl₂O₃]^−2) = v·[Cl₂O₃]²/[Cl₂O₅]^0,5','e':'Con los tres experimentos da 10,201 · 10,208 · 10,206','r':'k ≈ 10,2'},
      {'t':'Escribir la ley','r':'v = 10,2 · [Cl₂O₅]^0,5 · [Cl₂O₃]^−2'}],
 'w':'Un orden negativo (−2) significa que el producto Cl₂O₃ frena la reacción: es inhibición por producto, típica de reacciones reversibles o con mecanismo de varios pasos. El orden no tiene por qué ser entero ni positivo: se saca de los datos, no de los coeficientes. Las unidades de k salen de la ecuación, no se adivinan.'})
add({'k':'mc','t':T1,'q':'Un mol de gas ideal diatómico se expande adiabáticamente y de forma cuasiestática. La temperatura inicial era 600 K y la final 250 K; la presión inicial era 10 atm. Calculá Pf, Vf, ΔU, W, ΔH y ΔS, y elegí la opción correcta.',
 'o':['Pf = 0,1 atm · Vf = 43,7 L · ΔU = −7,2 kJ · W = −7,2 kJ · ΔH = −7,2 kJ · ΔS = −25,5 J/K',
      'Pf = 0,47 atm · Vf = 43,7 L · ΔU = −7,2 kJ · W = −7,2 kJ · ΔH = −10,2 kJ · ΔS = 0',
      'Pf = 4,17 atm · Vf = 4,9 L · ΔU = 7,3 kJ · W = −0,4 kJ · ΔH = 0 · ΔS = 0',
      'Pf = 0,47 atm · Vf = 205 L · ΔU = −10,2 kJ · W = −1,8 kJ · ΔH = −10,2 kJ · ΔS = −10,3 J/K'],
 'c':1,'a':'Pf = 0,47 atm · Vf = 43,7 L · ΔU = −7,2 kJ · W = −7,2 kJ · ΔH = −10,2 kJ · ΔS = 0',
 'src':'Tema 2 del primer parcial de Fisicoquímica (opción múltiple de la cátedra)',
 's':[{'t':'Datos del gas diatómico','e':'Cv = 5/2·R = 20,8 J/mol·K; Cp = 7/2·R = 29,1 J/mol·K; γ = Cp/Cv = 1,4'},
      {'t':'ΔU (adiabático: Q = 0, así que W = ΔU)','f':'ΔU = n·Cv·ΔT','e':'1 · 20,8 · (250 − 600) = −7,28 kJ','r':'ΔU = W ≈ −7,2 kJ'},
      {'t':'ΔH','f':'ΔH = n·Cp·ΔT','e':'1 · 29,1 · (−350)','r':'ΔH ≈ −10,2 kJ'},
      {'t':'Presión final','f':'P^(1−γ)·T^γ = cte ⇒ Pf = Pi·(Tf/Ti)^(γ/(γ−1))','e':'10 · (250/600)^3,5','r':'Pf = 0,467 ≈ 0,47 atm'},
      {'t':'Volumen final','f':'Vf = n·R·Tf/Pf','e':'0,08206 · 250 / 0,467','r':'Vf ≈ 43,9 L ≈ 43,7 L'},
      {'t':'Entropía','e':'El proceso es adiabático Y reversible (cuasiestático), así que Qrev = 0','r':'ΔS = 0'}],
 'w':'La clave está en ΔS = 0: adiabático reversible es isoentrópico, y eso solo lo cumple una opción junto con Pf = 0,47 atm. Dos trampas: ΔU y ΔH no son iguales (una va con Cv y la otra con Cp), y W = ΔU únicamente porque Q = 0.'})
json.dump({'key':'fq','items':I,'teoria':[],'exams':[],'lessons':[]},open('site/data/fq.json','w'),ensure_ascii=False)
B=json.load(open('site/bank.json'))
B['materias']=[m for m in B['materias'] if m['key']!='fq']+[{'key':'fq','nombre':'Fisicoquímica','corto':'Fisicoquímica','color':'#c62828','n':len(I),'anio':3,'nplan':17,'nt':0}]
for p in B['plan']:
    if p['n']==17: p['key']='fq'
json.dump(B,open('site/bank.json','w'),ensure_ascii=False)
print(len(I))
