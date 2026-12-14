import json,re
Q=json.load(open('/home/claude/bc/bc.json')); keep=json.load(open('/home/claude/bc/keep.json'))
keep=sorted(set(keep)|{'212'},key=int)
FIX={'18':('c','La clave del archivo marca «eliminar información redundante», pero lo que permiten los intrones es el corte y empalme alternativo: varias proteínas a partir de un único gen.'),
 '211':('a','La clave del archivo marca 200. Con 100 moléculas de ADN en G1, 2n = 100; el ovocito II tiene n = 50 cromosomas de dos cromátidas: 100 moléculas.'),
 '212':('d','La clave del archivo marca 50. En G2 hay 100 moléculas (4C); el espermatozoide tiene C: 100/4 = 25.'),
 '227':('b','La clave del archivo marca 32 (errata). En anafase I van a cada polo 23 cromosomas de dos cromátidas: 46 cromátidas.'),
 '228':('b','La clave del archivo marca «cuatro cromátides hermanas». En profase mitótica cada cromosoma tiene dos cromátidas hermanas con la misma información.'),
 '233':('d','La clave del archivo marca c. Los hijos varones reciben el X de la madre, así que portar la mutación depende del genotipo materno (d). La c no es siempre cierta: si la madre es portadora, una hija puede manifestarla.'),
 '247':('d','La clave del archivo marca c. Al quitar intrones, el ARNm maduro es más corto que el transcripto primario.'),
 '266':('c','La clave del archivo marca 2 óvulos. La ovogénesis da un solo óvulo; las otras células son cuerpos polares.'),
 '275':('d','La clave del archivo marca b (explicación lamarckiana). La resistencia ya existía por mutación previa al azar; el insecticida solo seleccionó a los portadores.')}
OJO={'51':'Enunciado ambiguo: tras la meiosis I cada célula tiene 2C, igual que la célula madre en G1 pero la mitad que esa célula en G2. La clave toma «la mitad».',
 '128':'La opción c tampoco ocurre (las cadenas las separa la helicasa, no la ADN polimerasa); la clave elige a.'}
def tema(s):
    s=s.lower()
    R=[('Evolución',r'evoluc|darwin|selección natural|deriva|pool|hardy|especia|neutral|saltacion|flujo génico|cuello de botella|variabilidad dentro|homogeneidad|raza|lamark|insecticida|reloj molecular|eficacia biológica|reproducción sexual|asexual|selección natural'),
     ('Genética mendeliana y ligada al sexo',r'grupo sanguíneo|\brh[+-]|factor sanguíneo|mendel|daltón|ligad|heterocig|homocig|ojos|pelo|guisante|semilla|plant|conej|ratón|ratones|alcaptonuria|hemicig|pecos|alelo|visión|hijo'),
     ('Meiosis y gametogénesis',r'meiosis|meiótic|ovocito|espermat|ovog|gamet|bivalente|crossing|entrecruz|telofase i|anafase i|profase i|metafase i|homólogos'),
     ('Ciclo celular',r'mitosis|mitótic|ciclo celular|g1|g2|interfase|cariotipo|huso|ciclina|colchicina|2n=|cromátid|cromosoma'),
     ('Expresión génica',r'operón|lac|represor|enhancer|intensificador|diferenciación|expresión|factores de transcripción específicos|regulación'),
     ('Señalización',r'proteína g|ampc|adrenalina|receptor'),
     ('Traducción y código genético',r'traduc|código|codón|anticod|ribosom|aminoac|peptidil|metionina|leucina|marco de lectura|síntesis de proteínas|polipéptido|inserción|deleción|mutación'),
     ('Transcripción',r'transcrip|arn pol|promotor|splicing|corte y empalme|intrón|intron|policistr|monocistr|capuchón|arnm|sigma|rho'),
     ('Replicación',r'replicac|duplicación del adn|autoduplic|okaz|okas|ligasa|helicasa|topoisom|cebador|adn pol|primasa'),
     ('Núcleo y cromatina',r'núcle|nucleosoma|cromatina|histona|poro|lámina|genoma|transpos|retrotrans')]
    for t,p in R:
        if re.search(p,s): return t
    return 'Núcleo y cromatina'
fn='site/data/bcm.json'; D=json.load(open(fn))
D['items']=[i for i in D['items'] if not i['id'].startswith('bcC-')]
from collections import Counter; C=Counter()
for j,n in enumerate(keep,1):
    s,o,k=Q[n]; ojo=None
    if n in FIX: k,ojo=FIX[n]
    elif n in OJO: ojo=OJO[n]
    c=ord(k)-97; t=tema(s) if tema(s)!='Núcleo y cromatina' or re.search(r'núcle|nucleosoma|cromatina|histona|poro|lámina|genoma|transpos',s.lower()) else tema(s+' '+' '.join(o)); C[t]+=1
    it={'id':'bcC-%03d'%j,'m':'bcm','k':'mc','t':t,'q':s,'o':o,'c':c,'a':o[c],'src':'Final de Biología Celular (CBC), compilado con clave'}
    if ojo: it['ojo']=ojo; it['w']=ojo
    D['items'].append(it)
json.dump(D,open(fn,'w'),ensure_ascii=False)
B=json.load(open('site/bank.json'))
for m in B['materias']:
    if m['key']=='bcm': m['n']=len(D['items'])
json.dump(B,open('site/bank.json','w'),ensure_ascii=False)
print(len(keep),len(D['items']),C)
OV={'Transcripción':[2,17],'Traducción y código genético':[27,38],'Expresión génica':[56,99,256,222],'Evolución':[75],
 'Núcleo y cromatina':[95,164,165,240,136,241],'Meiosis y gametogénesis':[10,13,51,55,89,264,261,76],'Ciclo celular':[92,120,266,263],
 'Genética mendeliana y ligada al sexo':[232]}
inv={'bcC-%03d'%n:t for t,l in OV.items() for n in l}
D=json.load(open(fn))
for i in D['items']:
    if i['id'] in inv: i['t']=inv[i['id']]
json.dump(D,open(fn,'w'),ensure_ascii=False)
print(Counter(i['t'] for i in D['items'] if i['id'].startswith('bcC')))
