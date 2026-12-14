import json
A = {
# farmacocinética
"Vd":"Volumen de distribución","Vss":"Volumen de distribución en estado estacionario","Cl":"Clearance (depuración)","ClR":"Clearance renal","ClH":"Clearance hepático","ClT":"Clearance total",
"t1/2":"Tiempo de vida media","t½":"Tiempo de vida media","ABC":"Área bajo la curva (concentración vs. tiempo)","AUC":"Área bajo la curva (concentración vs. tiempo)","AUMC":"Área bajo la curva del primer momento",
"Cmax":"Concentración máxima","Cmáx":"Concentración máxima","tmax":"Tiempo en que se alcanza la concentración máxima","tmáx":"Tiempo en que se alcanza la concentración máxima","Css":"Concentración en estado estacionario","Cee":"Concentración en estado estacionario",
"Cmin":"Concentración mínima","Cmín":"Concentración mínima","Ke":"Constante de velocidad de eliminación","ke":"Constante de velocidad de eliminación","Ka":"Constante de velocidad de absorción","ka":"Constante de velocidad de absorción",
"TMR":"Tiempo medio de residencia","MRT":"Tiempo medio de residencia","IT":"Índice terapéutico","CME":"Concentración mínima eficaz","CMT":"Concentración mínima tóxica","DC":"Dosis de carga","DM":"Dosis de mantenimiento",
"Fu":"Fracción libre (no unida a proteínas)","fu":"Fracción libre (no unida a proteínas)","Fe":"Fracción excretada sin cambios por orina","Kel":"Constante de velocidad de eliminación","τ":"Intervalo de dosificación (tau)",
"EH":"Coeficiente de extracción hepática","ER":"Coeficiente de extracción renal","FG":"Filtración glomerular","TFG":"Tasa de filtración glomerular","FSR":"Flujo sanguíneo renal","FSH ":"",
# vías y formas
"IV":"Intravenosa","EV":"Endovenosa","VO":"Vía oral","IM":"Intramuscular","SC":"Subcutánea","SL":"Sublingual","LP":"Liberación prolongada","LM":"Liberación modificada","SCB":"Sistema de Clasificación Biofarmacéutica","BCS":"Sistema de Clasificación Biofarmacéutica",
# fisiología / clínica
"SNC":"Sistema nervioso central","SNP":"Sistema nervioso periférico","SNA":"Sistema nervioso autónomo","TGI":"Tracto gastrointestinal","GI":"Gastrointestinal","BHE":"Barrera hematoencefálica",
"HTA":"Hipertensión arterial","PA":"Presión arterial","TA":"Tensión arterial","FC":"Frecuencia cardíaca","GC":"Gasto cardíaco","VS":"Volumen sistólico","RVP":"Resistencia vascular periférica",
"IC":"Insuficiencia cardíaca","ICC":"Insuficiencia cardíaca congestiva","FE":"Fracción de eyección","FEy":"Fracción de eyección","FEVI":"Fracción de eyección del ventrículo izquierdo","VI":"Ventrículo izquierdo","VD":"Ventrículo derecho",
"IAM":"Infarto agudo de miocardio","ACV":"Accidente cerebrovascular","TVP":"Trombosis venosa profunda","TEP":"Tromboembolismo pulmonar","FA":"Fibrilación auricular","ECG":"Electrocardiograma","AV":"Auriculoventricular",
"IRA":"Insuficiencia renal aguda","IRC":"Insuficiencia renal crónica","ERC":"Enfermedad renal crónica","IH":"Insuficiencia hepática","EPOC":"Enfermedad pulmonar obstructiva crónica","SDRA":"Síndrome de distrés respiratorio agudo",
"DBT":"Diabetes","DM1":"Diabetes mellitus tipo 1","DM2":"Diabetes mellitus tipo 2","HbA1c":"Hemoglobina glicosilada","Hb":"Hemoglobina","Hto":"Hematocrito","GR":"Glóbulos rojos","GB":"Glóbulos blancos",
"LDL":"Lipoproteínas de baja densidad","HDL":"Lipoproteínas de alta densidad","VLDL":"Lipoproteínas de muy baja densidad","TG":"Triglicéridos","CT":"Colesterol total",
"CID":"Coagulación intravascular diseminada","RIN":"Razón internacional normatizada (INR)","INR":"Razón internacional normatizada","KPTT":"Tiempo de tromboplastina parcial activado","TP":"Tiempo de protrombina",
"PCR":"Proteína C reactiva / reacción en cadena de la polimerasa (según contexto)","VSG":"Velocidad de sedimentación globular","LCR":"Líquido cefalorraquídeo","LEC":"Líquido extracelular","LIC":"Líquido intracelular",
"SIDA":"Síndrome de inmunodeficiencia adquirida","VIH":"Virus de la inmunodeficiencia humana","HIV":"Virus de la inmunodeficiencia humana","HBV":"Virus de la hepatitis B","HCV":"Virus de la hepatitis C","VHB":"Virus de la hepatitis B","VHC":"Virus de la hepatitis C",
"TBC":"Tuberculosis","ITU":"Infección del tracto urinario","ETS":"Enfermedades de transmisión sexual","ITS":"Infecciones de transmisión sexual","HPV":"Virus del papiloma humano","VPH":"Virus del papiloma humano",
"ADH":"Hormona antidiurética","ACTH":"Hormona adrenocorticotropa","TSH":"Hormona estimulante de la tiroides","T3":"Triyodotironina","T4":"Tiroxina","PTH":"Parathormona","GH":"Hormona de crecimiento","LH":"Hormona luteinizante","FSH":"Hormona folículo estimulante","CRH":"Hormona liberadora de corticotropina",
"SRAA":"Sistema renina-angiotensina-aldosterona","SRA":"Sistema renina-angiotensina","ECA":"Enzima convertidora de angiotensina","AT1":"Receptor tipo 1 de angiotensina II","ANP":"Péptido natriurético auricular","BNP":"Péptido natriurético cerebral (tipo B)",
"ATP":"Adenosín trifosfato","ADP":"Adenosín difosfato","AMPc":"Adenosín monofosfato cíclico","GMPc":"Guanosín monofosfato cíclico","NO":"Óxido nítrico","ROS":"Especies reactivas del oxígeno","ERO":"Especies reactivas del oxígeno",
"ADN":"Ácido desoxirribonucleico","ARN":"Ácido ribonucleico","ARNm":"ARN mensajero","ARNt":"ARN de transferencia","DNA":"Ácido desoxirribonucleico","RNA":"Ácido ribonucleico",
"TNF":"Factor de necrosis tumoral","IL":"Interleuquina","IFN":"Interferón","Ig":"Inmunoglobulina","IgE":"Inmunoglobulina E","IgG":"Inmunoglobulina G","IgM":"Inmunoglobulina M","IgA":"Inmunoglobulina A","MHC":"Complejo mayor de histocompatibilidad","CMH":"Complejo mayor de histocompatibilidad","CPA":"Célula presentadora de antígeno",
# neurotransmisión y fármacos
"ACh":"Acetilcolina","Ach":"Acetilcolina","AChE":"Acetilcolinesterasa","NA":"Noradrenalina","DA":"Dopamina","5-HT":"Serotonina (5-hidroxitriptamina)","GABA":"Ácido gamma-aminobutírico","NMDA":"N-metil-D-aspartato",
"MAO":"Monoaminooxidasa","IMAO":"Inhibidor de la monoaminooxidasa","COMT":"Catecol-O-metiltransferasa","ICOMT":"Inhibidor de la catecol-O-metiltransferasa","ISRS":"Inhibidor selectivo de la recaptación de serotonina","IRSN":"Inhibidor de la recaptación de serotonina y noradrenalina","ATC":"Antidepresivo tricíclico","BZD":"Benzodiazepina",
"AINE":"Antiinflamatorio no esteroideo","AINEs":"Antiinflamatorios no esteroideos","AAS":"Ácido acetilsalicílico","COX":"Ciclooxigenasa","PG":"Prostaglandina","TXA2":"Tromboxano A2",
"IECA":"Inhibidor de la enzima convertidora de angiotensina","ARA":"Antagonista del receptor de angiotensina","ARAII":"Antagonista del receptor de angiotensina II","ARNI":"Inhibidor de neprilisina y del receptor de angiotensina","BB":"Betabloqueante","BCC":"Bloqueante de los canales de calcio",
"SGLT2":"Cotransportador sodio-glucosa tipo 2","DPP-4":"Dipeptidil peptidasa 4","DPP4":"Dipeptidil peptidasa 4","GLP-1":"Péptido similar al glucagón tipo 1","PPAR":"Receptor activado por proliferadores de peroxisomas",
"HMG-CoA":"3-hidroxi-3-metilglutaril coenzima A","CYP":"Citocromo P450","CYP450":"Citocromo P450","P-gp":"Glicoproteína P","PgP":"Glicoproteína P","UGT":"UDP-glucuronosiltransferasa",
"PBP":"Proteínas fijadoras de penicilina","CIM":"Concentración inhibitoria mínima","CBM":"Concentración bactericida mínima","ATB":"Antibiótico","BLEE":"Betalactamasas de espectro extendido","SAMR":"Staphylococcus aureus resistente a meticilina","MRSA":"Staphylococcus aureus resistente a meticilina",
"INTR":"Inhibidor nucleósido de la transcriptasa reversa","INNTR":"Inhibidor no nucleósido de la transcriptasa reversa","IP":"Inhibidor de la proteasa","TAR":"Tratamiento antirretroviral","TARV":"Tratamiento antirretroviral",
"RAM":"Reacción adversa a medicamentos","EA":"Efecto adverso","DL50":"Dosis letal 50","DE50":"Dosis efectiva 50","DT50":"Dosis tóxica 50",
# analítica
"HPLC":"Cromatografía líquida de alta resolución","CG":"Cromatografía gaseosa","GC":"Cromatografía gaseosa","CCD":"Cromatografía en capa delgada","TLC":"Cromatografía en capa delgada","EM":"Espectrometría de masas","MS":"Espectrometría de masas",
"UV":"Ultravioleta","UV-Vis":"Ultravioleta-visible","EAA":"Espectroscopía de absorción atómica","RMN":"Resonancia magnética nuclear","FID":"Detector de ionización de llama","ECD":"Detector de captura de electrones","TCD":"Detector de conductividad térmica",
"HETP":"Altura equivalente a un plato teórico","tR":"Tiempo de retención","tM":"Tiempo muerto","N":"","Rs":"Resolución cromatográfica","LD":"Límite de detección","LQ":"Límite de cuantificación","LOD":"Límite de detección","LOQ":"Límite de cuantificación",
"DER":"Desviación estándar relativa","CV":"Coeficiente de variación","DE":"Desviación estándar","SD":"Desviación estándar","ENH":"Electrodo normal de hidrógeno","ECS":"Electrodo de calomel saturado","EDTA":"Ácido etilendiaminotetraacético","ppm":"Partes por millón","ppb":"Partes por mil millones",
"pKa":"Logaritmo negativo de la constante de acidez","Ka ":"","Kps":"Constante del producto de solubilidad","Kf":"Constante de formación","fem":"Fuerza electromotriz",
# calidad, higiene, normativa
"BPF":"Buenas Prácticas de Fabricación","GMP":"Buenas Prácticas de Fabricación (Good Manufacturing Practices)","BPL":"Buenas Prácticas de Laboratorio","POE":"Procedimiento operativo estándar","SOP":"Procedimiento operativo estándar","ICH":"Consejo Internacional de Armonización","ANMAT":"Administración Nacional de Medicamentos, Alimentos y Tecnología Médica",
"OMS":"Organización Mundial de la Salud","OPS":"Organización Panamericana de la Salud","APS":"Atención primaria de la salud","CAA":"Código Alimentario Argentino","FA ":"","USP":"Farmacopea de los Estados Unidos",
"DBO":"Demanda bioquímica de oxígeno","DQO":"Demanda química de oxígeno","OD":"Oxígeno disuelto","UFC":"Unidades formadoras de colonias","NMP":"Número más probable","CMP":"Concentración máxima permisible","IBE":"Índice biológico de exposición","ETA":"Enfermedad transmitida por alimentos","ETAs":"Enfermedades transmitidas por alimentos",
"HACCP":"Análisis de peligros y puntos críticos de control","APPCC":"Análisis de peligros y puntos críticos de control","EPP":"Elementos de protección personal","IDA":"Ingesta diaria admisible","LMR":"Límite máximo de residuos",
}
A = {k.strip(): v for k, v in A.items() if v}
for bad in ("GC","DM","EM","NO","Fe","DE","EA","AAS"): A.pop(bad,None)
# siglas ambiguas según materia
BY = {"analitica2": {"Cl": "", "IV": "", "VI": "", "IC": "", "VO": "", "Ka": "Constante de acidez", "DE": "Desviación estándar", "IR": "Infrarrojo", "EM": "Espectrometría de masas", "AAS": "Espectroscopía de absorción atómica (Atomic Absorption Spectroscopy)", "CG": "Cromatografía gaseosa", "N": "Número de platos teóricos"},
      "biofarmacia": {"AAS": "Ácido acetilsalicílico", "F": "Biodisponibilidad (fracción absorbida)", "IR": "Insuficiencia renal", "DM": "Dosis de mantenimiento"},
      "fisiopato": {"AAS": "Ácido acetilsalicílico", "IR": "Insuficiencia renal", "DM": "Diabetes mellitus", "GC": "Gasto cardíaco", "EM": "Esclerosis múltiple"},
      "farmaco2": {"AAS": "Ácido acetilsalicílico", "IR": "Insuficiencia renal", "DM": "Diabetes mellitus", "GC": "Glucocorticoide"},
      "higiene": {"IR": "Insuficiencia renal", "FA": "Fiebre amarilla"}}
for k in BY:
    for s in ("GC", "DM"):
        pass
open("/home/claude/build/site/abbr.json", "w").write(json.dumps({"all": A, "by": BY}, ensure_ascii=False, separators=(",", ":")))
print(len(A))
