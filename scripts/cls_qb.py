import re,json
MERGE={'Agua y biomoléculas':'Compuestos de interés biológico','Ácidos nucleicos':'Ácidos nucleicos y biosíntesis de proteínas','Enzimas':'Enzimas y cinética enzimática',
'Bioenergética y termodinámica':'Bioenergética','Cadena respiratoria':'Bioenergética','Ciclo de Krebs':'Metabolismo terminal y de glúcidos'}
GEN={'Metabolismo','Parciales Canvas · 1.er parcial','Parciales Canvas · 2.º parcial','Parciales Canvas · 3.er parcial','Glucólisis y digestión'}
R=[('Fotosíntesis',r'fotosínt|fotosist|calvin|clorofil|rubisco|fotofosfor'),
('Vitaminas, minerales y xenobióticos',r'xenobiót|citocromo p450|detoxific|vitamina|coenzima|mineral|hierro|hemo\b|porfirin|aminolevul'),
('Hormonas e integración metabólica',r'hormon|insulin|glucag|adrenalin|cortisol|ayuno|integración|segundo mensajero|ampc|transducción'),
('Digestión',r'digest|amilasa|lipasa|pepsin|tripsin|absorción|bilis|sales biliares|quilomic'),
('Metabolismo de compuestos nitrogenados',r'urea|transamin|desamin|amoní|nitrogen|glutamin|aminoácido.*(degrad|catabol)|nucleótid.*(síntesis|degrad)|purin|pirimid|ácido úrico|nitrogenasa'),
('Metabolismo de lípidos',r'β-oxid|beta-oxid|beta oxid|ácidos grasos|cetogén|cuerpos cetón|colesterol|lipogén|acil|carnitin|malonil|lipólisis|triacilglic|fosfolíp'),
('Metabolismo terminal y de glúcidos',r'glucól|gluconeog|glucógen|krebs|ciclo del ácido cítrico|piruvato|pentosa|lactato|fermentac|hexoquin|fosfofructo|citrato|oxalacet|lanzadera|isocitrato|succin|fumar|malato'),
('Bioenergética',r'atp|cadena respiratoria|fosforilación oxidativa|energía libre|δg|ΔG|termodin|entalp|entrop|ubiquinon|citocromo|nadh|fadh|gradiente de protones|desacopl|oxidorreduc|potencial redox'),
('Enzimas y cinética enzimática',r'enzim|km\b|vmax|michaelis|inhibi|lineweaver|alostér|catalí|cofactor|isoenzim'),
('Ácidos nucleicos y biosíntesis de proteínas',r'adn|arn|dna|rna|replicac|transcrip|traduc|codón|ribosom|okazaki|polimerasa|nucleótid|chaperon|síntesis proteica'),
('Aminoácidos y proteínas',r'aminoácid|proteín|péptid|hemoglobin|colágen|isoeléctric|desnatural'),
('Lípidos',r'lípid|grasa|fosfolíp|esteroid|ceras|saponific|triglic'),
('Hidratos de carbono',r'glúcid|hidratos de carbono|azúcar|monosacár|disacár|polisacár|almidón|glucosa|fructosa|sacarosa|lactosa|celulosa|aldosa|cetosa'),
('Compuestos de interés biológico',r'agua|ph\b|buffer|biomolécul')]
def cls(s):
    s=s.lower()
    for t,p in R:
        if re.search(p,s): return t
if __name__=='__main__':
    fn='site/data/qbio.json';D=json.load(open(fn));from collections import Counter;miss=Counter()
    for i in D['items']:
        i.setdefault('t0',i['t']);t=i['t0']
        if t in MERGE: t=MERGE[t]
        elif t in GEN:
            t=cls(i['q']) or cls(i['q']+' '+str(i.get('a',''))+' '+' '.join(map(str,i.get('o') or []))) or t
            if t in GEN: miss[t]+=1
        i['t']=t
    json.dump(D,open(fn,'w'),ensure_ascii=False)
    print(Counter(i['t'] for i in D['items']).most_common(),miss)
