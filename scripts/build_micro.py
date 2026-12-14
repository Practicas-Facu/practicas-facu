"""Microbiología General: banco a partir de «FINALES choice micro yo.docx» (Drive).
Las respuestas marcadas en el archivo se respetan salvo error evidente; donde el archivo no marcaba
respuesta o la marca era incorrecta, la resolvió Claude y queda indicado en «ojo»."""
import json
SRC = "FINALES choice micro yo (final 2017 y rejunte)"
CL = "En el archivo original esta pregunta no tenía la respuesta marcada; la resolvió Claude."
FIX = "La marca del archivo original era incorrecta; se corrigió."
I = []
def mc(t, q, o, c, w, ojo=None):
    I.append(dict(k="mc", t=t, q=q, o=o, c=c, a=o[c], w=w, ojo=ojo))
def ms(t, q, o, c, w, ojo=None):
    I.append(dict(k="ms", t=t, q=q, o=o, c=c, a="; ".join(o[i] for i in c), w=w, ojo=ojo))
def vf(t, q, c, w, ojo=None):
    I.append(dict(k="vf", t=t, q=q, c=c, a="Verdadero" if c else "Falso", w=w, ojo=ojo))

BG, GEN, MET, ATB, CLI, MIC, VIR, PAR, LAB = ("Bacteriología general", "Genética bacteriana", "Metabolismo microbiano",
  "Antimicrobianos", "Bacteriología clínica", "Micología", "Virología", "Parasitología", "Técnicas de laboratorio")

# --- Micología (V/F del final 2017)
vf(MIC, "Los hongos poseen pared celular.", True, "La pared fúngica está formada por quitina, glucanos y mananos.")
vf(MIC, "El dimorfismo de los hongos puede demostrarse en el laboratorio con distintos medios de cultivo incubados a la misma temperatura.", False, "El dimorfismo térmico se demuestra cambiando la temperatura: a 25 °C crecen como moho y a 37 °C como levadura.")
vf(MIC, "En la reproducción asexual de los hongos hay intercambio de material genético.", False, "El intercambio genético ocurre en la reproducción sexual; la asexual produce esporas (conidios) genéticamente iguales.")
vf(MIC, "La mayoría de las especies fúngicas conocidas pueden causar enfermedad en animales y humanos.", False, "Solo una pequeña fracción de las especies de hongos es patógena.")
vf(MIC, "Todos los hongos tienen una fase de reproducción sexuada conocida.", False, "Muchos hongos (antes «Deuteromycetes» u hongos imperfectos) no tienen fase sexual conocida.")
mc(MIC, "Los Ascomycetes se reproducen asexualmente por:", ["Ascosporas", "Conidias", "Esporangiosporas", "Clamidoconidias"], 1, "Las ascosporas son las esporas sexuales; la reproducción asexual de los Ascomycetes es por conidios.", CL)
mc(MIC, "Marcar la opción correcta sobre micosis:", ["Histoplasma capsulatum produce meningitis en inmunosuprimidos", "El género Trichophyton puede causar infección en pelo, piel y uñas", "Candida albicans es una levadura patógena adquirida de una fuente exógena", "Los dermatofitos producen infecciones superficiales y profundas", "La lesión que produce Candida albicans se denomina tiña"], 1,
   "Trichophyton es un dermatofito que invade queratina (pelo, piel y uñas). Candida es endógena, los dermatofitos dan micosis superficiales y «tiña» corresponde a dermatofitos.")
mc(MIC, "Candida albicans es:", ["Una levadura oportunista exógena", "Un moho oportunista endógeno", "Una levadura que puede formar pseudomicelios", "Una levadura termodimórfica", "Ninguna es correcta"], 2,
   "Candida albicans es una levadura oportunista endógena que forma pseudohifas (pseudomicelio) e hifas verdaderas.")

# --- Bacteriología general
mc(BG, "La principal función de la cápsula bacteriana es:", ["Protección frente a antibióticos", "Reemplazar a la pared bacteriana", "Inhibición de la fagocitosis", "Todas son correctas"], 2, "La cápsula es un factor de virulencia antifagocítico.", CL)
mc(BG, "Las endosporas bacterianas se forman durante:", ["La fase de latencia", "La fase logarítmica", "La fase estacionaria", "La fase de muerte", "Ninguna es correcta"], 2, "La esporulación se dispara al agotarse los nutrientes, al entrar en fase estacionaria.", CL)
vf(BG, "La información genética de una bacteria solo se encuentra en el cromosoma.", False, "También puede estar en plásmidos y elementos transponibles.")
vf(BG, "El ácido lipoteicoico es el constituyente principal de la membrana externa de las gramnegativas.", False, "El ácido lipoteicoico es de la pared de las grampositivas; las gramnegativas tienen lipopolisacárido (LPS) en la membrana externa.")
vf(BG, "La membrana celular de las bacterias es la responsable de evitar la lisis osmótica.", False, "Lo que evita la lisis osmótica es la pared celular (peptidoglicano), no la membrana.", "El archivo original marcaba Verdadero; es la pared la que resiste la presión osmótica.")
vf(BG, "La cápsula les confiere a las bacterias resistencia al calor.", False, "La resistencia al calor la da la endospora; la cápsula es antifagocítica.")
vf(BG, "Las endosporas son necesarias para la reproducción bacteriana, por eso todas las especies pueden formarlas.", False, "Las endosporas son formas de resistencia (no de reproducción) y solo las forman algunos géneros, como Bacillus y Clostridium.")
vf(BG, "La cápsula bacteriana sirve para proteger el material genético de la célula.", False, "Su función principal es evitar la fagocitosis y favorecer la adherencia.")
vf(BG, "El periplasma contiene los lipopolisacáridos característicos de las gramnegativas.", False, "El LPS está en la cara externa de la membrana externa, no en el periplasma.")
vf(BG, "El cromosoma bacteriano es una molécula de ADN circular, desnudo y autorreplicante.", True, "No tiene membrana nuclear ni histonas típicas: está en el nucleoide.")
vf(BG, "La endospora bacteriana es una estructura termorresistente y reproductiva.", False, "Es termorresistente pero no reproductiva: una célula forma una sola espora.")
vf(BG, "El lípido A de los lipopolisacáridos es una endotoxina.", True, "El lípido A es la porción tóxica del LPS de las gramnegativas.")
vf(BG, "Las bacterias capsuladas son generalmente grampositivas.", False, "Hay bacterias capsuladas tanto grampositivas como gramnegativas.")
vf(BG, "El pili sexual es requerido para la transducción bacteriana.", False, "El pili sexual interviene en la conjugación; la transducción la media un bacteriófago.")
vf(BG, "Todos los microorganismos del género Corynebacterium son formadores de esporas.", False, "Corynebacterium no forma esporas.")
vf(BG, "La diferencia fundamental en los lípidos de la membrana de procariontes y eucariontes es la distinta proporción de ácidos grasos.", False, "La diferencia clave es que los eucariontes tienen esteroles (colesterol) y los procariontes no (salvo micoplasmas).")
mc(BG, "La fotosíntesis anoxigénica es exclusiva de:", ["El reino Monera (bacterias)", "Miembros del reino Protista (algas)", "Dominio Archaea", "Todas son correctas", "Ninguna es correcta"], 0, "La realizan bacterias fotosintéticas (sulfurosas verdes y púrpuras); algas y plantas hacen fotosíntesis oxigénica.", CL)

# --- Genética bacteriana
mc(GEN, "¿Cómo se denomina la transferencia horizontal de material genético entre bacterias mediante plásmido?", ["Transformación homóloga no recíproca", "Transformación bacteriana", "Conjugación", "Transformación"], 2, "En la conjugación se transfiere un plásmido (por ejemplo, el factor F) por contacto mediante el pili sexual.", CL)
mc(GEN, "Las radiaciones UV son mutagénicas porque:", ["Producen dímeros de timina", "Generan radicales libres del oxígeno", "Producen desaminación de bases púricas", "Todas son correctas"], 0, "La UV forma dímeros de pirimidina (timina) entre bases adyacentes.", CL)
mc(GEN, "La transferencia por conjugación se lleva a cabo por mediación de:", ["Un fago", "Pili sexual", "Dos bacterias de distinto género", "Los flagelos", "Las cilias"], 1, "El pili sexual codificado por el factor F une donante y receptora.")
mc(GEN, "En la transducción generalizada, el material que se transfiere de una bacteria a otra es:", ["Un plásmido", "ARN de un bacteriófago lítico", "ADN de un bacteriófago lisogénico", "Fragmentos de cromosoma bacteriano"], 3, "El fago empaqueta por error cualquier fragmento del cromosoma del hospedador y lo lleva a otra bacteria.")
vf(GEN, "En la transformación es necesario que la célula aceptora esté en estado de competencia.", True, "Solo las células competentes captan ADN libre del medio.")
vf(GEN, "En la transducción, la transferencia de material genético entre dos bacterias se realiza por medio de un bacteriófago.", True, "Es la definición de transducción.")
vf(GEN, "Una mutación sin sentido origina un triplete que codifica un aminoácido distinto.", False, "Eso es una mutación de cambio de sentido (missense); la sin sentido (nonsense) genera un codón de terminación.")
mc(GEN, "Con respecto a los plásmidos es cierto que:", ["Todos llevan genes que aseguran su replicación", "Todos llevan genes para la conjugación", "Todas las bacterias que los poseen son resistentes a los antibióticos", "Todas son correctas"], 0,
   "Todo plásmido tiene su origen de replicación; no todos son conjugativos ni todos llevan resistencia.", "El archivo original marcaba las tres primeras; solo la primera es siempre cierta.")

# --- Metabolismo
mc(MET, "En el proceso de glucólisis ocurre:", ["Fosforilación a nivel del sustrato", "Fosforilación oxidativa", "Oxidación del NADH", "Todas son correctas"], 0, "En la glucólisis el ATP se forma por fosforilación a nivel de sustrato; el NADH se reduce (no se oxida) y la fosforilación oxidativa ocurre en la cadena respiratoria.")
mc(MET, "Sobre los procesos catabólicos bacterianos se puede afirmar:", ["En la respiración aeróbica solo se produce ATP por fosforilación oxidativa", "En la respiración anaeróbica solo se realiza el ciclo de Krebs", "El aceptor final de electrones en la respiración aeróbica es el agua", "En la respiración anaeróbica el rendimiento energético es menor que en la aeróbica"], 3,
   "Los aceptores alternativos (nitrato, sulfato) tienen menor potencial redox que el O₂, por eso rinden menos ATP. En la aeróbica el aceptor es el O₂, que se reduce a agua.")

# --- Antimicrobianos
mc(ATB, "Las quinolonas fluoradas impiden el superenrollamiento del ADN mediante:", ["La inhibición de la ADN polimerasa", "La inhibición de la transcripción", "El bloqueo de la ADN girasa", "Impedir la unión del ARNt al ribosoma"], 2, "Las fluoroquinolonas inhiben la ADN girasa (topoisomerasa II) y la topoisomerasa IV.", CL)
mc(ATB, "¿Cuál es el blanco de acción de los antibióticos glucopéptidos (por ejemplo, vancomicina)?", ["Ribosomas 50S", "Membrana celular", "Ribosomas 30S", "Pared celular", "ADN"], 3, "La vancomicina se une al D-Ala-D-Ala del precursor del peptidoglicano e impide armar la pared.", CL)
vf(ATB, "Los betalactámicos tienen espectro reducido, pero son muy buena opción para infecciones polimicrobianas.", False, "Hay betalactámicos de espectro amplio (aminopenicilinas, cefalosporinas de 3.ª-4.ª, carbapenemes); la afirmación es contradictoria.", "El archivo original marcaba Verdadero; la consigna es ambigua, revisala con la cátedra.")
vf(ATB, "Los betalactámicos son antibióticos bacteriostáticos.", False, "Son bactericidas.")
vf(ATB, "El principal mecanismo de resistencia a betalactámicos en bacilos gramnegativos está mediado por betalactamasas.", True, "Las betalactamasas hidrolizan el anillo betalactámico.")
vf(ATB, "Los betalactámicos tienen pocos efectos adversos porque su blanco no existe en las células humanas.", True, "Actúan sobre las PBP y el peptidoglicano, ausentes en células humanas; el efecto adverso más relevante es la alergia.")
vf(ATB, "Los betalactámicos actúan inhibiendo la síntesis de proteínas.", False, "Inhiben la síntesis de la pared (transpeptidación por las PBP).")
mc(ATB, "Los antibióticos betalactámicos actúan:", ["Impidiendo la acción de las PBP", "Inhibiendo la ADN girasa", "Uniéndose al ribosoma 30S", "Alterando la membrana externa"], 0, "Las PBP son las transpeptidasas que entrecruzan el peptidoglicano.")
mc(ATB, "¿Cuál de los siguientes antibióticos inhibe la síntesis de proteínas?", ["Polimixina", "Ampicilina", "Cefalosporina de 3.ª generación", "Cloranfenicol", "Norfloxacina"], 3, "El cloranfenicol actúa sobre la subunidad 50S. Polimixina: membrana; ampicilina y cefalosporinas: pared; norfloxacina: ADN girasa.")
vf(ATB, "Los aminoglucósidos son útiles contra gramnegativos y actúan sobre la membrana plasmática produciendo lisis.", False, "Actúan sobre la subunidad 30S del ribosoma.")
vf(ATB, "Las penicilinas son antibióticos de amplio espectro con efecto bacteriostático.", False, "Son bactericidas; la penicilina G es de espectro reducido.")
vf(ATB, "La vancomicina y la bacitracina inhiben la síntesis proteica uniéndose a la subunidad 50S.", False, "Ambas inhiben la síntesis de la pared celular.")
vf(ATB, "Los compuestos de cloro son antisépticos que actúan como tensioactivos desintegrando la membrana.", False, "El cloro es un oxidante; los tensioactivos son, por ejemplo, los amonios cuaternarios.")
mc(ATB, "¿Cuál es el tratamiento de elección de una infección por Streptococcus pyogenes?", ["Eritromicina", "Ciprofloxacina", "Tetraciclina", "Penicilina", "Cefalotina"], 3, "S. pyogenes sigue siendo sensible a penicilina; macrólidos son la alternativa en alérgicos.")

# --- Bacteriología clínica
mc(CLI, "El principal agente de faringitis (faringoamigdalitis) bacteriana es:", ["Escherichia coli", "Staphylococcus aureus", "Streptococcus pyogenes", "Clostridium tetani", "Ninguna es correcta"], 2, "El estreptococo betahemolítico del grupo A es la causa bacteriana más frecuente.")
ms(CLI, "El síndrome urémico hemolítico se caracteriza por (puede ser más de una):", ["Diarrea sanguinolenta", "Insuficiencia renal aguda", "Endocarditis", "Diarrea acuosa", "Plaquetopenia", "Anemia hemolítica"], [0, 1, 4, 5],
   "Tríada: anemia hemolítica microangiopática, plaquetopenia e insuficiencia renal aguda; suele seguir a una diarrea sanguinolenta por E. coli productora de toxina Shiga.", "El archivo original no marcaba la diarrea sanguinolenta, que es el pródromo típico.")
mc(CLI, "¿Cuál es el agente causal de la sífilis?", ["Virus herpes simple tipo II", "Brucella spp.", "Trypanosoma", "Treponema pallidum", "Ninguna es correcta"], 3, "Treponema pallidum es una espiroqueta.", CL)
mc(CLI, "¿Qué género da positiva la tinción de Ziehl-Neelsen?", ["Staphylococcus", "Mycobacterium", "Campylobacter", "Enterococcus", "Ninguna es correcta"], 1, "Las micobacterias son ácido-alcohol resistentes por los ácidos micólicos de su pared (Nocardia es débilmente ácido-resistente).", CL)
mc(CLI, "¿Qué bacteria se asocia más frecuentemente a infecciones de piel y partes blandas?", ["Escherichia coli", "Staphylococcus aureus", "Streptococcus viridans", "Pseudomonas aeruginosa", "Streptococcus agalactiae", "Ninguna es correcta"], 1, "S. aureus causa forúnculos, impétigo, celulitis y abscesos.", CL)
mc(CLI, "¿Qué bacteria debe buscarse a nivel vaginal en embarazadas entre las semanas 35 y 37 por su asociación con enfermedad neonatal?", ["Staphylococcus aureus", "Streptococcus agalactiae", "Neisseria gonorrhoeae", "Escherichia coli", "Mycobacterium tuberculosis"], 1, "El estreptococo del grupo B coloniza la vagina y causa sepsis y meningitis neonatal.", CL)
mc(CLI, "Staphylococcus epidermidis está relacionado con:", ["Sepsis neonatal", "Eritema y prurito", "Micosis superficiales", "Bacteriemias", "Ninguna es correcta"], 3,
   "S. epidermidis es la causa principal de bacteriemias asociadas a catéteres y prótesis.", "El archivo original marcaba «Ninguna es correcta»; S. epidermidis sí causa bacteriemias (asociadas a dispositivos).")
vf(CLI, "La manifestación clínica más frecuente de Bacillus anthracis es el ántrax (carbunco) cutáneo.", True, "La forma cutánea representa la gran mayoría de los casos.")
vf(CLI, "La difteria es producida por un microorganismo del género Clostridium.", False, "La produce Corynebacterium diphtheriae.")
vf(CLI, "Clostridium tetani es un bacilo grampositivo que produce tétanos por una exotoxina.", True, "La tetanospasmina es una exotoxina (neurotoxina).", "El archivo original marcaba Falso; la tetanospasmina es una neurotoxina que además es una exotoxina, así que la afirmación es verdadera.")
mc(CLI, "Uno de los siguientes protozoarios es agente de disentería:", ["Balantidium coli", "Entamoeba coli", "Giardia duodenalis", "Entamoeba histolytica"], 3, "E. histolytica invade la mucosa colónica (disentería amebiana). Balantidium también puede darla, pero la respuesta clásica es E. histolytica; Giardia da diarrea no disentérica.")

# --- Virología
ms(VIR, "¿Cuáles de los siguientes están relacionados con la infección por HIV? (puede ser más de una)", ["Virus tipo ADN", "Receptor CD42", "Proteína p24", "Receptor CD4", "Virus tipo ARN", "Glicoproteína gp120", "Transcriptasa reversa"], [2, 3, 4, 5, 6],
   "HIV es un retrovirus ARN con transcriptasa reversa; gp120 se une a CD4 y p24 es la proteína de la cápside.")
vf(VIR, "Los virus con genoma ARN deben usar su propia ARN polimerasa para la transcripción.", True, "La célula no tiene ARN polimerasa dependiente de ARN, por eso el virus la codifica (salvo retrovirus, que usan la transcriptasa reversa).")
vf(VIR, "La liberación de los virus envueltos se produce por gemación.", True, "Al brotar toman la envoltura de una membrana de la célula.")
vf(VIR, "La transcriptasa reversa de los retrovirus sintetiza ADN a partir de ARN.", True, "Es una ADN polimerasa dependiente de ARN.")
mc(VIR, "Respecto a los virus es cierto que:", ["Se clasifican según su reproducción sexual", "Todos contienen ácido nucleico", "Todos poseen una envoltura lipoproteica", "Ninguna es correcta"], 1, "Todos tienen ADN o ARN; solo los envueltos tienen envoltura lipídica.")
mc(VIR, "Marcar la correcta:", ["La mononucleosis infecciosa es una de las infecciones virales más frecuentes en pacientes con sida", "El virus de la hepatitis C es el de mayor tendencia a la cronicidad y puede transmitirse por vía parenteral", "Los herpes simple 1 y 2 son los únicos herpesvirus que producen reactivaciones", "El virus de la hepatitis A tiene envoltura con antígeno de superficie"], 1,
   "El VHC se cronifica en la mayoría de los infectados y se transmite por sangre. Todos los herpesvirus hacen latencia y el VHA es desnudo.")
mc(VIR, "Sobre el HIV es cierto que:", ["El virus no se transmite durante el período asintomático", "Ingresa a los linfocitos B por medio de receptores CD8", "Se integra al genoma humano como provirus", "Presenta gp120 en su nucleocápside"], 2, "La integrasa inserta el ADN viral en el cromosoma (provirus). gp120 está en la envoltura y el blanco son los linfocitos T CD4.")
mc(VIR, "En cuanto al HIV es cierto que:", ["Es un virus con genoma ADN bicatenario", "Es un virus desnudo con genoma ARN", "Provoca disminución de los linfocitos T CD8+", "Se replica en el citoplasma y núcleo de los macrófagos"], 3, "Infecta macrófagos (también CD4): la retrotranscripción ocurre en el citoplasma y la integración en el núcleo.")
ms(VIR, "Enfermedades causadas por miembros de la familia Herpesviridae (puede ser más de una):", ["Rubéola", "Varicela", "Sarcoma de Kaposi", "Linfoma de Burkitt", "Gingivoestomatitis"], [1, 2, 3, 4], "Varicela (VZV), Kaposi (HHV-8), Burkitt (EBV) y gingivoestomatitis (HSV-1). La rubéola es un togavirus/matonavirus.")
mc(VIR, "El virus de la hepatitis B:", ["Solo se transmite por vía parenteral", "Es un virus desnudo", "Es un virus envuelto con ADN que puede cronificarse", "No presenta cronicidad"], 2,
   "VHB: ADN parcialmente bicatenario, envuelto (HBsAg), transmisión parenteral, sexual y perinatal, con riesgo de cronicidad.", "La opción marcada en el archivo original («sensible al pasaje por el aparato digestivo») no es la característica que evalúan; se reformuló la opción correcta.")
mc(VIR, "En relación a los virus es cierto que:", ["Contienen ADN y ARN en igual proporción", "Son sensibles a los antibióticos", "Los virus ARN se replican en el núcleo de la célula", "Ninguna es correcta"], 3,
   "Tienen ADN o ARN, no responden a antibióticos y la mayoría de los virus ARN se replican en el citoplasma.", "El archivo original marcaba la c; la regla general es que los virus ARN se replican en el citoplasma (con excepciones como influenza).")
mc(VIR, "Con respecto a la envoltura viral es cierto que:", ["El virus la obtiene de la célula hospedante", "Posee glicoproteínas de origen viral", "Es de naturaleza proteica", "Todas son correctas"], 0,
   "La envoltura es una bicapa lipídica tomada de la célula, con glicoproteínas virales insertadas; no es proteica.", "El archivo original marcaba «todas son correctas», pero la envoltura es lipídica, no proteica. La b también es cierta: si en tu examen aparece «a y b», elegí esa.")
I.append(dict(k="open", t=VIR, q="Relacioná cada virus con su principal mecanismo de transmisión: dengue, hepatitis C, HIV, influenza A y herpes simple tipo 1.",
   a="Dengue: vector (mosquito Aedes aegypti). Hepatitis C: parenteral (sangre, transfusiones). HIV: sexual, parenteral y vertical. Influenza A: respiratoria (gotas). Herpes simple 1: contacto directo con lesiones o saliva.",
   kp=["Dengue por vector (Aedes aegypti)", "Hepatitis C por sangre (parenteral)", "HIV sexual, sanguínea y vertical", "Influenza por vía respiratoria", "HSV-1 por contacto con lesiones o saliva"], w=None, ojo=None))

# --- Parasitología
mc(PAR, "En la enfermedad de Chagas-Mazza es cierto que:", ["Es causada por un parásito intracelular obligado (amastigote)", "El vector es Trypanosoma cruzi", "Se transmite solo por vía parenteral", "El hospedador definitivo es solo el hombre"], 0,
   "T. cruzi es el agente (no el vector, que es la vinchuca). Su forma amastigote se multiplica dentro de las células; puede infectar a muchos mamíferos.")

# --- Laboratorio
mc(LAB, "En la coloración de Gram:", ["El yodo forma con el cristal violeta un complejo soluble en solventes orgánicos", "Tras el cristal violeta, grampositivas y gramnegativas quedan violetas", "El alcohol-acetona disuelve el complejo en las gramnegativas", "Todas son correctas"], 3, "Las tres son pasos ciertos de la técnica: el decolorante extrae el complejo de las gramnegativas por su pared delgada.", "El archivo original marcaba las tres primeras por separado; la opción que las reúne es «Todas son correctas».")
ms(LAB, "¿Qué características se evidencian en el medio TSI (agar hierro triple azúcar)? (puede ser más de una)", ["Movilidad", "Producción de gas", "Producción de SH₂", "Fermentación de hidratos de carbono", "Descarboxilación de la lisina"], [1, 2, 3], "TSI muestra fermentación de glucosa, lactosa y sacarosa, gas (ruptura del medio) y H₂S (ennegrecimiento).")
ms(LAB, "¿Qué características se evidencian en el medio SIM? (puede ser más de una)", ["Producción de H₂S", "Degradación de triptófano (indol)", "Producción de gas", "Hidrólisis de urea", "Movilidad"], [0, 1, 4], "SIM = Sulfuro, Indol, Movilidad.")
I.append(dict(k="open", t=CLI, q="Completar: E. coli enterohemorrágica puede provocar en niños ______ debido a la producción de toxina ______. Esa entidad se caracteriza por ______.",
   a="Síndrome urémico hemolítico, por la toxina Shiga (verotoxina). Se caracteriza por diarrea sanguinolenta seguida de anemia hemolítica microangiopática, plaquetopenia e insuficiencia renal aguda.",
   kp=["Síndrome urémico hemolítico", "Toxina Shiga (verotoxina)", "Anemia hemolítica, plaquetopenia e insuficiencia renal aguda", "Precedido por diarrea sanguinolenta"], w=None,
   ojo="El archivo original decía «enterotoxinas»; la toxina responsable es la Shiga (verotoxina)."))

out = []
for n, x in enumerate(I, 1):
    d = {"id": f"micro-{n:03d}", "m": "micro", "src": SRC}
    d.update({k: v for k, v in x.items() if v is not None})
    out.append(d)
data = {"items": out, "teoria": [], "lessons": {}}
json.dump(data, open("/home/claude/build/site/data/micro.json", "w"), ensure_ascii=False, separators=(",", ":"))
print(len(out), {k: sum(1 for q in out if q["k"] == k) for k in ("mc", "ms", "vf", "open")})
