# -*- coding: utf-8 -*-
# Introducción a la Problemática Farmacéutica (plan 3, 1.º año)
# Fuente: carpeta «Introduccion a la problematica farmaceutica» del Drive:
# capítulos de «Historia de la Farmacia» (HF, páginas 1 a 37, en siete PDF),
# las fichas de arqueología de la cátedra (Migliaro, Dodera y Raccagni, IPF Verano 2015):
# «Los sistemas de datación en arqueología», «Prospección arqueológica» y «Dónde excavar: recursos»,
# más los TP 1 y 2 v2023, el cronograma y el trabajo de campo verano 2026.
import json
K = 'ipf'
T = {
 'arq': 'Arqueología y registro arqueológico',
 'rel': 'Datación relativa',
 'abs': 'Datación absoluta',
 'pros': 'Prospección arqueológica: dónde excavar',
 'arc': 'La farmacia arcaica y simbólica',
 'civ': 'Mesopotamia y Egipto',
 'cla': 'India, China y el mundo clásico griego',
 'rom': 'Roma: Celso, Dioscórides y Galeno',
 'med': 'Bizancio, la farmacia árabe y la Edad Media latina',
 'alq': 'La alquimia farmacéutica',
 'ren': 'Renacimiento, Paracelso y la yatroquímica',
 'ame': 'Drogas americanas, triaca y farmacopeas',
 'ilu': 'Ilustración: Jenner, Hahnemann y las expediciones',
}
teoria = [
 {'t': T['arq'], 'tit': 'Qué estudia la arqueología', 'tb': [], 'p': [
  'La arqueología es la ciencia que estudia la cultura humana a través de la recuperación, documentación, análisis e interpretación de las evidencias materiales, es decir la cultura material, y de su relación con el medio ambiente o paisaje. Su objeto principal es el hombre y la sociedad humana, y su meta es interpretar el comportamiento y el cambio y desarrollo cultural del pasado.',
  'El registro arqueológico es el conjunto de elementos formales originados por la acción social pasada que perduran hasta la actualidad y que constituyen las fuentes de la arqueología: todo el material mueble e inmueble hallado en un yacimiento, hecho y utilizado por el hombre hasta ser abandonado.',
  'La cronología es la columna vertebral tanto de la arqueología como de la historia: sin un marco temporal no se puede establecer una secuencia de acontecimientos ni saber qué apareció primero. De ahí que la ambición de todo arqueólogo sea colocar los sucesos en el tiempo.',
  'Para datar hay un doble camino. La cronología relativa fija que un objeto o una cultura es anterior o posterior a otro, sin dar fechas. La cronología absoluta ubica el objeto en un sistema cronológico universal, dando una fecha en años calendáricos, antes o después de Cristo. Hasta que aparecieron las primeras técnicas científicas de datación, a comienzos del siglo XX, la datación arqueológica dependía casi por completo de los métodos relativos.']},
 {'t': T['rel'], 'tit': 'Técnicas de datación relativa', 'tb': [], 'p': [
  'La datación relativa no da fechas exactas ni aproximadas, sino períodos de tiempo bastante amplios que permiten ordenar temporalmente los registros. Es una forma de inferencia que hace el arqueólogo y, por eso mismo, es arbitraria: no necesariamente es correcta.',
  'La estratigrafía es el estudio de la deposición de estratos o niveles superpuestos. Su principio fundamental es que el nivel inferior se depositó antes que el superior y por lo tanto es más antiguo, así que una sucesión de estratos da una secuencia relativa de lo más antiguo, abajo, a lo más moderno, arriba.',
  'La tipología parte de los atributos de un artefacto (material, forma y decoración): varias piezas con los mismos atributos constituyen un tipo y los distintos tipos forman una secuencia tipológica. Se apoya en dos ideas: que los productos de un período y lugar tienen un estilo reconocible, característico de la sociedad que los creó, y que el cambio estilístico suele ser gradual y evolutivo.',
  'La seriación ordena los conjuntos de artefactos en una sucesión que después se usa para determinar su orden temporal. Hay dos versiones: la seriación contextual, donde lo que determina el orden es la duración de los distintos estilos, y la seriación de frecuencia, que se apoya en la medición de los cambios en la abundancia proporcional de un estilo, por ejemplo cerámico.',
  'Las monedas son una oportunidad de datación inconfundible para los períodos romano y medieval europeo, porque suelen llevar el nombre del gobernante que las emitió, cuya cronología se conoce. La fecha de la moneda indica el año en que se fabricó, así que su inclusión en un depósito sellado establece un término post quem, una fecha máxima antes de la cual el depósito no puede ser. En los Andes, la cerámica es una de las principales fuentes de datación relativa, como en la cronología de la costa norte basada en estilos cerámicos o las cinco etapas Moche definidas por la forma de las vasijas y los cambios en el asa estribo.']},
 {'t': T['abs'], 'tit': 'Técnicas de datación absoluta', 'tb': [], 'p': [
  'La datación absoluta se basa en técnicas científicas y da una fecha aproximada con más o menos desviación, lo que permite armar cuadros cronológicos mucho más precisos, en años calendáricos.',
  'La dendrocronología se basa en el crecimiento anual diferencial de los anillos de los árboles. Empezó a aplicarse en 1930, cuando el astrónomo A. E. Douglas, trabajando con troncos bien conservados del suroeste de Estados Unidos, pudo asignar fechas absolutas a muchos yacimientos de la zona. Los anillos no tienen el mismo grosor: en regiones áridas una precipitación por encima de la media da un anillo grueso, y en zonas templadas la luz y la temperatura pesan más que la lluvia, de modo que un enfriamiento repentino en primavera da un anillo estrecho.',
  'Comparando secuencias de troncos cada vez más antiguos de la misma especie y la misma zona se construye una secuencia prolongada. Esa es su gran limitación: solo se aplica a árboles de regiones fuera de los trópicos, donde los contrastes estacionales producen anillos anuales bien definidos. Se hizo en Norteamérica con abetos y secuoyas, algunas de hasta 4.900 años, y en Europa con robles. Su mayor contribución fue justamente permitir contrastar y calibrar las fechas radiocarbónicas.',
  'El radiocarbono fue desarrollado en 1947 por el químico estadounidense Willard Frank Libby y sus colaboradores en la Universidad de Chicago, trabajo por el que Libby recibió el Nobel en 1960. El carbono se produce continuamente por el bombardeo cósmico en la atmósfera superior, se combina con el oxígeno dando CO₂, entra en las plantas por fotosíntesis y pasa a los animales al alimentarse. De los tres isótopos del carbono, el C14 es inestable y radiactivo.',
  'Cuando la planta o el animal muere cesa la absorción de C14 y su concentración empieza a caer por desintegración. Libby demostró que, conociendo la vida media, se puede calcular el tiempo transcurrido desde la muerte del organismo: en los primeros 5.730 años el C14 se reduce a la mitad, en los siguientes 5.730 a la cuarta parte, y así sucesivamente.',
  'Hay dos variantes: la convencional y la AMS, espectrometría de masas con acelerador, que detecta directamente el número de átomos de C14 en relación con el C13 y el C12. La AMS permite muestras mucho más pequeñas, de 5 a 10 mg, lo que minimiza la destrucción del material, pero es más costosa. Se puede aplicar a madera, carbón, hueso, sedimentos y cualquier material orgánico de la biosfera, con un error promedio de unos 80 años.']},
 {'t': T['pros'], 'tit': 'Prospección: cómo se decide dónde excavar', 'tb': [], 'p': [
  'Algunos restos estuvieron siempre a la vista, otros se descubren por casualidad y un tercer grupo aflora gracias a arduas investigaciones previas. Las crónicas de historiadores antiguos dieron pistas a los arqueólogos: Heródoto describió en el siglo V a.C. el zigurat que inspiró la bíblica Torre de Babel y Tucídides habló de las excavaciones de tumbas en Delfos. En el siglo XIX, el alemán Heinrich Schliemann abandonó su oficio de comerciante para localizar la Troya descrita por Homero.',
  'La prospección arqueológica es el uso de varias técnicas que, aplicadas a un sitio, sirven para determinar su ubicación y la de sus rasgos enterrados. Su principal limitación es que la interpretación de los resultados se restringe a localizar estructuras.',
  'Según Limbrey, la información sobre las actividades del hombre y el medio en que vive reside en el suelo mismo y en las cosas encontradas en, bajo y sobre él. La información intrínseca está contenida en el material que forma el suelo y en su distribución; la información contenida es la que aportan los residuos orgánicos y los utensilios depositados sobre, dentro o debajo del suelo.',
  'Para obtener esa información hay que combinar técnicas en una secuencia ordenada y aplicar cada una en el momento en que resulte más valiosa y eficiente. Esa secuencia busca la información más completa estudiando las propiedades químicas y físicas de los sedimentos, y con eso evita destruir el contexto, ayuda a decidir dónde y cuánto excavar y hace que la operación rinda más en datos, en tiempo y en dinero.',
  'El primer reconocimiento aéreo aplicado a la arqueología lo hizo Crawford alrededor de 1920, y su publicación «Wessex from the Air» inició el uso de la fotografía aérea como técnica de prospección; más tarde Bradford aprovechó su experiencia como piloto en la Segunda Guerra y publicó «Ancient Landscapes». Las líneas de Nazca, en Perú, jamás se habrían descubierto sin la aviación. Pero la fotografía aérea tiene límites: necesita luz diurna, tiempo apacible y ausencia de bruma, y no sirve cuando una espesa capa arbórea se interpone. En fechas recientes se usaron globos de helio, y también satélites y radares.',
  'Para que los restos dejen una marca en la superficie en general tienen que estar a menos de un metro de profundidad. Las huellas superficiales se deben a diferencias químicas, físicas y biológicas de las capas superiores, y la mayoría se producen por el comportamiento diferencial del suelo cuando un agente actúa uniformemente sobre él.']},
 {'t': T['arc'], 'tit': 'La farmacia arcaica depende del entorno', 'tb': [], 'p': [
  'En las sociedades anteriores a las grandes civilizaciones la farmacia dependía del entorno, sobre todo del vegetal: si era rico en plantas medicinales la sociedad tenía medicamentos, y si era pobre la farmacia no los tenía. Con el desarrollo y los intercambios comerciales las comunidades pasaron a disponer también de los fármacos de entornos próximos.',
  'Que el entorno proporcione una sustancia no garantiza que la comunidad sepa identificarla y emplearla, ni que tenga la tecnología para darle forma farmacéutica. El ejemplo del libro es claro: las tribus de la Amazonía convivieron durante siglos con plantas que son medicinales para la farmacia actual porque esta puede extraer sus principios activos, pero que no eran curativas para los indígenas, que carecían de esa tecnología.',
  'Sea por pobreza del medio o por escasez de recursos técnicos, en muchos escenarios la farmacia fue de extraordinaria pobreza: recolectar plantas, atribuirles por semejanza propiedades muchas veces erróneas o imaginarias, molturarlas en morteros, incorporarles productos animales como carne y grasa y administrarlas en formas elementales por vía oral y dérmica.',
  'Esa pobreza se compensaba con recursos terapéuticos de tipo psicológico: sugestión, oración, magia, encantamiento, trance y éxtasis. Es la farmacia creencial, en la que la eficacia, cuando existe, no se consigue por la actividad de principios activos desconocidos, sino por la movilización de los recursos psicológicos que ayudan a combatir la enfermedad.',
  'La farmacia arcaica es una mezcla de empirismo y magia: por empirismo se asignan a las plantas las propiedades observadas tras su administración, para volver a usarlas en casos similares, y la magia pone a las plantas en relación con los espíritus mediante los ritos terapéuticos. En el mundo simbólico nada ocurre por azar y todo está regido por el principio de afinidad y hostilidad: la enfermedad aparece cuando se mantienen relaciones con los factores hostiles, y por eso importa respetar los tabúes y estar protegido por los fetiches.',
  'Esa sociedad necesita un experto capaz de rebajar las tensiones del grupo, explicar lo que sucede y devolver la salud: el curandero, brujo o chamán, especialista en comunicarse con el mundo espiritual, que adquirió sus conocimientos por revelación o por un largo aprendizaje junto a otro chamán. Es a la vez sacerdote, pedagogo, enfermero, asesor, psicólogo, cirujano, médico y farmacéutico: diagnostica, pronostica y prescribe, recupera las almas perdidas, somete a los espíritus maléficos, conoce las plantas, prepara y administra los medicamentos y es pieza imprescindible de la cohesión social.',
  'Las plantas no se eligen por sus principios activos, sino por su aspecto, color y forma: es la teoría de las señales, signos o signaturas. Si una planta es roja tendrá afinidad por la sangre y se creerá que detiene las hemorragias; si es amarilla servirá para la ictericia; si tiene forma de cerebro será útil en los trastornos mentales; si su raíz es antropomórfica se la cree una panacea.',
  'Cuando se interpreta la enfermedad como la entrada de una suciedad material, la respuesta es una farmacia catártica que limpia y purifica el cuerpo: el agua y el fuego son los dos agentes purificadores por excelencia. Cuando se la atribuye a una energía patógena, en cambio, se bloquea esa energía con amuletos y talismanes, o se recurre a la transferencia, transmitir la enfermedad a otra persona, objeto o animal, que enferma, mientras el enfermo queda liberado; con frecuencia se usan piedras que se frotan contra la parte afectada y después se entierran o se arrojan al mar.',
  'La terapéutica de las comunidades arcaicas no se puede juzgar con el criterio de la sociedad contemporánea: vista así parece arbitraria y desconcertante, cuando en realidad era coherente y lógica según los criterios de esas comunidades. Si se cree que un espíritu robó el alma, no hay medicamento más eficaz que el rito del chamán para recuperarla; si se cree que la enfermedad es consecuencia de un pecado, ningún medicamento curará algo que exige confesión, arrepentimiento y penitencia.']},
 {'t': T['civ'], 'tit': 'Mesopotamia y Egipto', 'tb': [], 'p': [
  'Mesopotamia tenía una visión angustiosa del mundo, regida por poderes sobrenaturales, demonios malignos y fuerzas incontrolables, con las influencias astrales sumadas a las espirituales. Pese a eso, la farmacia alcanzó un desarrollo notable y se desvinculó de la magia: algunas enfermedades se explicaban de forma natural y las curaban médicos laicos, y aunque la farmacia se incorporara a ritos donde la magia era predominante, la farmacia misma no era mágica. Los mesopotámicos escribían sobre barro húmedo con cañas afiladas, de donde viene la escritura cuneiforme.',
  'El primer tratado de medicina que se conserva es, justamente, un tratado técnico de farmacia: la tablilla de Nippur, el texto más antiguo de medicina y farmacia, un recetario de un médico de Nippur que vivió en el tercer milenio antes de Cristo.',
  'La farmacia egipcia fue muy parecida a la mesopotámica e incluía remedios animales, minerales y vegetales. Entre los minerales destacan mercurio, azufre, antimonio, sales de hierro, cobre, cal, betún, nafta y piedras preciosas. Como excipientes se usaban vino, cerveza, agua, miel, mucílagos, leche, orina, grasas, harina de trigo, aceites, resinas, jugos y cera; la leche de mujer, que aparece en muchos remedios y sobre todo en los colirios del papiro de Ebers, debía ser preferentemente de una mujer que hubiese dado a luz un niño.',
  'La terapéutica excrementicia incluía piel de serpiente, sangre de pájaros, esperma, orina e insectos. Según la terapéutica de las señales y las analogías, la sangre se usaba para las dolencias sanguíneas y las enfermedades que cursan con pérdida de sangre, y por su aspecto también para la claridad de la vista; el hígado de buey crudo, macerado y en forma de jugo, se instilaba en el ojo de quienes veían mal de noche.']},
 {'t': T['cla'], 'tit': 'India, China y Grecia', 'tb': [], 'p': [
  'El Ayurveda hindú postula la igualdad entre el macrocosmos, la naturaleza, y el microcosmos, el hombre, regidos por las mismas leyes y constituidos por los mismos cinco elementos: tres principales, viento, fuego y agua, y dos secundarios, éter y tierra. En el organismo cada elemento tiene su localización, por ejemplo el éter en los huesos.',
  'Empédocles retomó las ideas chinas e indias y habló de cuatro raíces o elementos que forman la naturaleza y el cuerpo humano: agua, aire, tierra y fuego. Tierra, agua y aire corresponden a los estados sólido, líquido y gaseoso, mientras que el fuego es la energía; el hombre también está formado por esos cuatro elementos.',
  'Los hipocráticos convirtieron los cuatro elementos de Empédocles en el eje de la doctrina humoral y vincularon cada elemento con su humor correspondiente. En los textos hipocráticos la palabra phármakon se usa como medicamento, pero también como alimento y a veces como purgante. Las escuelas de Cos y Cnido describen poco más de 200 plantas medicinales, sin descripción botánica, y las más numerosas son las purgantes, laxantes y diuréticas.',
  'La actitud empírica de la escuela de Alejandría favoreció el desarrollo de la botánica farmacéutica: de las plantas les interesaba la aplicación terapéutica, no el conocimiento científico. Alejandría empleó los medicamentos egipcios y griegos y allí los médicos desarrollaron la toxicología. Al alejandrino Nicandro de Colofón se le atribuyen dos poemas toxicológicos, Theriaka y Alexipharmaka, probablemente del siglo II a.C.; de Theriaka, con 958 hexámetros, circularon varios manuscritos ilustrados en Bizancio.']},
 {'t': T['rom'], 'tit': 'La fase romana: compilación', 'tb': [], 'p': [
  'Durante la fase romana la ciencia griega pierde originalidad y se decanta hacia la compilación: se recogen y ordenan los frutos de los autores anteriores, gracias a Celso, Dioscórides y Galeno. Celso se limitó a ofrecer información sobre la medicina y los medicamentos, sin elaborar doctrinalmente ese material.',
  'Dioscórides nació en Anazarbeo, Cilicia, en el siglo I. Fue médico del ejército romano y en sus expediciones con las legiones pudo estudiar los simples medicinales que se usaban. Realizó la compilación más completa de la materia médica de su tiempo y su obra se volvió un clásico inmortal: todavía hoy parte de sus monografías tiene utilidad, mientras que las obras de Celso y Galeno solo sirven a los historiadores.',
  'Para Galeno, los medicamentos son capaces de producir alteraciones en el organismo, modificaciones humorales, y eso es lo que los diferencia de los alimentos, que no tienen esa capacidad. La importancia que les dio hizo que durante siglos se llamara «galénicos» a las preparaciones vegetales obtenidas siguiendo las instrucciones de sus libros. Galeno fue médico, cirujano, dietista, farmacólogo y farmacéutico, y tenía una botica en su consultorio, como era costumbre.',
  'Galeno recopiló los conocimientos farmacéuticos de muchos autores: Hipócrates, Diocles, Herófilo, Xenócrates de Afrodisia, Apolonio, Mantias, Rufo de Éfeso y sobre todo Dioscórides, su autor preferido en materia de medicamentos. Inspirándose en Aristóteles, desarrolló la idea de que los medicamentos tienen virtud terapéutica en acto y en potencia: el fuego tiene la cualidad caliente en acto y la pimienta la tiene en potencia.',
  'Galeno se inspiró en el humoralismo pero lo decantó hacia la teoría más que hacia la clínica, alejándolo de la actitud del médico clínico y orientándolo hacia una medicina conceptual. Esa tendencia, incipiente en él, fue potenciada al máximo por Oribasio y otros autores bizantinos, que son los responsables del galenismo medieval: una visión esquemática y simplificada del conjunto de su obra.']},
 {'t': T['med'], 'tit': 'Bizancio, los árabes y la Edad Media latina', 'tb': [], 'p': [
  'Oribasio está considerado uno de los mejores médicos bizantinos y fue el compilador del galenismo medieval. Nació en Pérgamo, como Galeno, en el siglo IV, y fue médico del emperador Juliano el Apóstata. Escribió una enciclopedia médica de 60 libros, Iatrica synagogai, que después resumió en una obra más reducida en nueve partes, la Synopsis. Sus compilaciones se usaron en Bizancio, en el mundo islámico y en Europa occidental mucho más que los textos originales de Galeno, así que el galenismo medieval es más la versión de Oribasio que la obra original. Aecio, en el siglo VI, escribió el Tetrabiblon, una compilación práctica en cuatro libros y 16 discursos, los cuatro primeros sobre farmacia.',
  'Los árabes introdujeron los jarabes como nueva forma farmacéutica. Para conservar los medicamentos y adornar sus boticas empleaban albarelos, el recipiente de cerámica específicamente farmacéutico: vasijas cilíndricas de boca ancha, más estrechas en la parte central para facilitar el manejo, frecuentemente vidriados, con tapa para que el contacto con el exterior no estropeara el contenido y una inscripción que indicaba cuál era.',
  'Usaron el sistema de pesas medicinales de griegos y romanos y emplearon tamices, morteros, espátulas, alambiques y aparatos para sublimar. Destilaban, filtraban, sublimaban, molturaban, obtenían cocimientos e infusiones, sabían preparar píldoras, pomadas y pastillas y usaban moldes para grabar en las pastillas el nombre del medicamento. Conservaban los medicamentos en cajas de madera, vasos de oro y plata y botes de cerámica.',
  'En la Edad Media latina, junto al modelo conventual de las farmacias monásticas, subsistió el modelo hipocrático, sobre todo en la Escuela de Salerno, la escuela de medicina más importante de la Edad Media. La tradición atribuye su fundación a cuatro médicos: Salerno, que enseñaba en latín, Pontos en griego, Adela en árabe y Helino en hebreo; probablemente sea una leyenda, pero muestra el carácter laico de la escuela y su respeto por las cuatro grandes tradiciones de la medicina medieval. Salerno estuvo vinculada al cercano monasterio de Montecassino y funcionaba como una versión medieval de la escuela de Cos.',
  'Los Antidotarios salernitanos fueron los textos farmacéuticos más consultados, junto con los Cánones de Mesué y la obra de Nicolás Myrepsós. En el ámbito latino la influencia corporativa consolida a los boticarios y hace que se impongan en tres frentes, entre ellos las farmacias monásticas.']},
 {'t': T['alq'], 'tit': 'La alquimia farmacéutica', 'tb': [], 'p': [
  'Los orígenes de la alquimia se vinculan con la metalurgia. Los señores del fuego son los que pueden manipular y fundir los metales, decisivos en la historia de la humanidad, porque cada metal abre las puertas a nuevas formas de organización social. Los metales adquirieron así un valor simbólico y real a la vez: el oro y la plata son los más preciados.',
  'A los alquimistas los deslumbró el valor de los metales y el poder del oro. Quisieron obtener el oro perfecto, el «oro filosófico», distinto del oro real, todavía imperfecto y sin las propiedades que atribuían al oro de los filósofos. Son los descendientes de los señores del fuego, de los herreros y metalúrgicos, de quienes pusieron el fuego al servicio de la civilización y de la industria.',
  'Pero no se detuvieron ahí y dieron un paso más: transmutar los metales, es decir sanarlos y perfeccionarlos. En su visión los metales reales estaban enfermos, y el trabajo alquímico era curarlos. Esa idea de perfeccionar la materia es la que, aplicada a los remedios, desembocará en la farmacia química del Renacimiento.']},
 {'t': T['ren'], 'tit': 'Renacimiento y revolución paracelsista', 'tb': [], 'p': [
  'El nuevo escenario del Renacimiento trae novedades importantes en medicina: Fracastoro formula una nueva epidemiología, Servet descubre la circulación pulmonar de la sangre, Paracelso defiende el uso de los remedios químicos y Vesalio funda la nueva anatomía, basada en la descripción objetiva del cuerpo humano. Leonardo y Vesalio son los representantes más ilustres de esa actitud, que se aleja de los errores anatómicos de Galeno y abre las puertas a una nueva actitud quirúrgica, la de Paré, que rechaza los tratamientos virulentos y prefiere una conducta restauradora y prudente.',
  'Paracelso se considera el fundador de la yatroquímica, la explicación química del organismo. Sustituyó los humores por los tres principios hipostáticos, azufre, mercurio y sal, y el equilibrio humoral por el equilibrio de esos tres principios: las enfermedades pasaron a ser azufradas, mercuriales y salinas. La fisiología deja de plantearse en términos humorales y se explica de forma química: es una biología química, un inicio muy incipiente de la bioquímica.',
  'Además, Paracelso reemplazó los tres espíritus de los galenistas, animal, vital y natural, por un alquimista interno, el Archeus, que actúa sobre los principios hipostáticos con la finalidad de alcanzar la salud. Su sabotaje del galenismo y su voladura de la medicina oficial, sin embargo, no lo alejaron de ideas que compartía con ella.',
  'La materia médica renacentista se formó con tres aportes: los simples, predominantemente vegetales, descritos por los griegos y sus comentadores árabes; los remedios químicos como el mercurio y el antimonio, preconizados por los paracelsistas; y las plantas americanas, como el guayaco.']},
 {'t': T['ame'], 'tit': 'El guayaco, la triaca y las farmacopeas', 'tb': [], 'p': [
  'El guayaco fue la droga americana de mayor impacto en la farmacia renacentista y el medicamento que generó más negocios e intereses. Se introdujo en España a comienzos del siglo XVI y se difundió en Europa a través de Alemania. Los banqueros Fugger fomentaron su comercio y pagaron a varios médicos para que escribieran sobre sus virtudes, porque tenían el monopolio como una de las recompensas por haber contribuido a la campaña que convirtió a Carlos I de España en el emperador Carlos V. Hubo incluso enfermos, probablemente pagados, que escribieron sobre el guayaco.',
  'Nicolás Monardes escribió sobre los antisifilíticos, que garantizaban un mercado excelente: el guayaco, la China (Smilax pseudochina) y las zarzaparrillas, y describió el arte operatorio para preparar pociones sudoríficas y antisifilíticas con palo santo, zarzaparrilla y raíz de China, una fórmula de precio elevado por el lejano origen de sus ingredientes. Entre las plantas americanas describió el tabaco, la canela, el guayaco, los bálsamos de Perú y de Tolú, la jalapa, el michoacán y el sasafrás.',
  'Hay un detalle interesante sobre Monardes: en el Diálogo llamado Pharmacodilosis, publicado en Sevilla en 1536, cuando todavía no tenía intereses en los remedios americanos, se mostró opuesto al uso de plantas exóticas porque se estropeaban durante el transporte y el almacenamiento. Cambió de posición cuando pasó a tener intereses personales en ese comercio.',
  'La triaca siguió gozando de prestigio en el mundo moderno a pesar de su probada ineficacia, y precisamente en el siglo XVI, cuando el galenismo ya había sufrido los primeros ataques de envergadura. Los especieros venecianos la preparaban en público, ante notables y curiosos y en presencia de los ministros de justicia y del colegio de peritos del arte de la especiería, con un ritual riguroso: el operario que mezclaba y trituraba los ingredientes llevaba casaca blanca y pantalones rojos para que el público pudiera distinguirlo en todo momento. Se preparaba preferentemente en mayo, el mes en que los simples de su composición estaban en mejor estado de conservación.',
  'Durante los siglos XVI a XVIII proliferaron en toda Europa las farmacopeas de carácter local o nacional. El primer libro de farmacia impreso en Europa fue el Compendium aromatariorum (Bolonia, 1488), escrito por el médico Saladino de Ascolo a pedido de los boticarios: describe las virtudes del buen boticario, la distribución de la botica, los libros que debe consultar y los criterios para confeccionar las fórmulas, y cita como principales autoridades a Mesué, Avicena, Serapión, Abulcasis y Nicolás de Salerno. En Francia, el primer boticario que escribió sobre farmacia fue Miguel Dusseau, autor del Enchiridion o Manipul des Mirapoles, de 1561.']},
 {'t': T['ilu'], 'tit': 'Jenner, Hahnemann y las expediciones ilustradas', 'tb': [], 'p': [
  'Edward Jenner, discípulo de John Hunter, el mejor cirujano inglés de su época, observó que las ordeñadoras afectadas por la viruela de las vacas no padecían la viruela humana y decidió «vacunar» a las personas tras comprobar que la viruela vacuna adopta en el hombre formas benignas. En 1796 inoculó a un niño sano, James Phipps, viruela vacuna procedente de una ordeñadora, Sarah Nelmes: el niño quedó inmunizado y no padeció la viruela aunque estuvo expuesto al contagio. Era el inicio de la profilaxis antiinfecciosa moderna, y el Parlamento aprobó dos donativos nacionales en su reconocimiento, en 1802 y 1807.',
  'Francisco Piguillem fue el primer defensor de la vacunación en España, con La vacuna en España o cartas familiares sobre esta nueva inoculación, de 1801. España organizó además una expedición dirigida por el médico alicantino Francisco Javier de Balmis (1753-1819), que zarpó en 1803 hacia Canarias, Puerto Rico, Caracas, Centroamérica, los virreinatos meridionales, Filipinas, Macao y Cantón, y realizó numerosas vacunaciones con éxito: un programa de vacunación masiva a partir de una iniciativa gubernamental destinada a mejorar la salud pública.',
  'Samuel Hahnemann (1755-1843) es el fundador de la homeopatía como disciplina que se aleja del simbolismo y se fundamenta en la farmacología. Reelaboró las teorías arcaicas sobre la cura por semejantes y las formuló al gusto de la Ilustración, de forma racional y científica, desengañado por sus fracasos como médico.',
  'El cambio de fondo es metodológico: Hahnemann deja de basarse en señales externas, en la forma y el color de las plantas, para ensayar la acción de las sustancias puras. La forma, antes decisiva, pasa a ser irrelevante. Hay que ensayar en el laboratorio todas las sustancias puras a diferentes dosis y catalogar los síntomas que producen.',
  'Las expediciones ilustradas recorrieron América y Asia: Hipólito Ruiz y Joseph Pavón el Perú y Chile de 1777 a 1788, José Celestino Mutis dirigió la de Nueva Granada entre 1783 y 1808, Martín Sessé y Vicente Cervantes viajaron a Nueva España de 1787 a 1803, Juan de Cuéllar a Filipinas de 1786 a 1801 y Malaspina dio la vuelta al mundo entre 1789 y 1794 con varios botánicos a bordo.',
  'En todas las expediciones hubo un desfase entre objetivos casi quiméricos y la posibilidad real de hacer el trabajo de campo: la de Sessé y Mociño por México, Centroamérica, Cuba y Puerto Rico debía durar seis años, de 1787 a 1793, y se prolongó hasta 1803. Ese desfase complicó las expediciones, las encareció y dificultó la publicación de materiales más extensos de lo previsto.']},
]
SR = 'Capítulos de «Historia de la Farmacia» y fichas de arqueología de la cátedra (Migliaro, Dodera y Raccagni), carpeta «Introduccion a la problematica farmaceutica» del Drive'
OJ = 'No salió de un parcial: es una pregunta de práctica que armó Claude con el material de la cátedra (en la carpeta hay TP y cronograma, pero no parciales con respuestas).'
items = []
def it(k, tk, q, **kw):
    x = {'id': f'ip-{len(items)+1:03d}', 'm': K, 'k': k, 't': T[tk], 'q': q, 'src': SR, 'ojo': OJ}
    x.update(kw); x['t0'] = x['t']; items.append(x)

it('mc', 'arq', '¿Qué es el registro arqueológico?',
   o=['El conjunto de elementos formales originados por la acción social pasada que perduran hasta la actualidad',
      'El libro donde el arqueólogo anota sus hallazgos', 'La secuencia de estratos de un yacimiento',
      'El inventario de piezas de un museo'], c=0, a='Los elementos materiales de la acción social pasada que perduran',
   w='Es todo el material mueble e inmueble hallado en un yacimiento, hecho y usado por el hombre hasta ser abandonado, y constituye las fuentes de la arqueología.')
it('mc', 'arq', 'La diferencia entre cronología relativa y absoluta es que:',
   o=['La relativa fija si algo es anterior o posterior a otra cosa; la absoluta da una fecha en un sistema cronológico universal',
      'La relativa es científica y la absoluta no', 'La relativa se usa en Europa y la absoluta en América',
      'Son sinónimos'], c=0, a='Orden versus fecha')
it('vf', 'arq', 'Hasta la aparición de las primeras técnicas científicas de datación, a comienzos del siglo XX, la datación arqueológica dependía casi por completo de los métodos relativos.',
   c=True, a='Verdadero')
it('mc', 'rel', 'El principio fundamental de la estratigrafía para la datación relativa es que:',
   o=['El nivel inferior se depositó antes que el superior, así que es más antiguo',
      'El nivel superior es siempre el más antiguo', 'Todos los niveles son contemporáneos',
      'El espesor del estrato indica su antigüedad'], c=0, a='Lo de abajo es más antiguo')
it('mc', 'rel', 'Una moneda hallada en un depósito sellado establece:',
   o=['Un término post quem: una fecha máxima antes de la cual el depósito no puede ser',
      'La fecha exacta del depósito', 'Un término ante quem', 'Nada, porque las monedas circulan'],
   c=0, a='Un término post quem',
   w='Las monedas son una oportunidad de datación inconfundible para los períodos romano y medieval europeo, porque suelen llevar el nombre del gobernante que las emitió. En los Andes el equivalente es la cerámica.')
it('ms', 'rel', '¿En qué dos ideas se apoya la datación relativa por tipología?',
   o=['Los productos de un período y lugar tienen un estilo reconocible, característico de la sociedad que los creó',
      'El cambio estilístico de los artefactos suele ser gradual y evolutivo',
      'Todos los estilos duran exactamente lo mismo', 'El estilo no cambia nunca'],
   c=[0, 1], a='Las dos primeras')
it('mc', 'rel', 'La seriación de frecuencia se apoya principalmente en:',
   o=['La medición de los cambios en la abundancia proporcional de un estilo', 'La duración de los estilos',
      'El peso de los artefactos', 'La profundidad del estrato'], c=0, a='Los cambios de frecuencia de un estilo',
   w='La otra versión es la seriación contextual, donde lo que determina el orden es la duración de los distintos estilos de forma y decoración.')
it('mc', 'abs', '¿En qué se basa la dendrocronología?',
   o=['En el crecimiento anual diferencial de los anillos de los árboles', 'En la desintegración del C14',
      'En la acumulación de sedimentos', 'En el campo magnético terrestre'], c=0, a='Los anillos de crecimiento',
   w='Empezó a aplicarse en 1930, cuando el astrónomo A. E. Douglas asignó fechas absolutas a yacimientos del suroeste americano con troncos bien conservados.')
it('mc', 'abs', 'La principal limitación espacial de la dendrocronología es que:',
   o=['Solo se aplica a árboles de regiones fuera de los trópicos, donde los contrastes estacionales dan anillos bien definidos',
      'Solo sirve en los trópicos', 'Solo funciona con madera quemada',
      'Solo sirve para los últimos 500 años'], c=0, a='No sirve en los trópicos',
   w='Se hizo en Norteamérica con abetos y secuoyas, algunos ejemplares de 4.900 años, y en Europa con robles. Su mayor aporte fue permitir calibrar las fechas radiocarbónicas.')
it('prob', 'abs', 'Una muestra orgánica conserva la cuarta parte del C14 que tenía cuando el organismo murió. ¿Hace cuántos años murió, aproximadamente?',
   pi='La vida media del C14 es de 5.730 años: en ese tiempo la cantidad se reduce a la mitad.',
   d=['Fracción de C14 remanente = 1/4', 'Vida media del C14 = 5.730 años'],
   s=[{'t': 'Contar las vidas medias', 'e': 'De 1 a 1/2 pasa una vida media y de 1/2 a 1/4 pasa otra.', 'r': 'Dos vidas medias'},
      {'t': 'Calcular', 'c': '2 × 5.730 años = 11.460 años', 'r': '≈ 11.460 años'}],
   a='Unos 11.460 años, es decir dos vidas medias. El error promedio del método es de unos 80 años, así que la fecha se informa con esa desviación.',
   x='En los primeros 5.730 años el C14 se reduce a la mitad, en los siguientes 5.730 a la cuarta parte, y así sucesivamente.')
it('mc', 'abs', '¿Quién desarrolló la datación por radiocarbono y en qué año?',
   o=['Willard Frank Libby, en 1947, en la Universidad de Chicago', 'A. E. Douglas, en 1930',
      'Colin Renfrew, en 1993', 'Crawford, en 1920'], c=0, a='Libby, 1947',
   w='Recibió el premio Nobel en 1960 por ese trabajo.')
it('ms', 'abs', 'Ventajas y desventajas del método AMS frente al radiocarbono convencional:',
   o=['Detecta directamente el número de átomos de C14 en relación con el C13 y el C12',
      'Permite muestras mucho más pequeñas, de 5 a 10 mg', 'Minimiza la destrucción del material a datar',
      'Es más costoso', 'Es menos sensible'], c=[0, 1, 2, 3], a='Todas menos la última')
it('mc', 'abs', '¿Por qué deja de incorporarse C14 a un organismo?',
   o=['Porque la absorción cesa cuando la planta o el animal muere, y desde ahí la concentración solo cae por desintegración',
      'Porque el C14 se vuelve estable', 'Porque el CO₂ deja de formarse',
      'Porque el organismo lo excreta'], c=0, a='Porque se interrumpe con la muerte')
it('mc', 'pros', '¿Cuál es la principal limitación de la prospección arqueológica?',
   o=['La interpretación de los resultados se restringe a la localización de estructuras',
      'Destruye el contexto del yacimiento', 'Solo sirve en zonas desérticas',
      'No puede aplicarse antes de excavar'], c=0, a='Solo localiza estructuras')
it('ms', 'pros', '¿Qué limitaciones tiene la fotografía aérea como técnica de prospección?',
   o=['Requiere luz diurna', 'Requiere tiempo apacible y ausencia de bruma',
      'No sirve cuando una espesa capa arbórea se interpone', 'Solo se puede hacer desde satélites'],
   c=[0, 1, 2], a='Las tres primeras',
   w='El primer reconocimiento aéreo aplicado a la arqueología lo hizo Crawford alrededor de 1920, con «Wessex from the Air». Las líneas de Nazca no se habrían descubierto sin la aviación.')
it('mc', 'pros', 'Para que los restos arqueológicos dejen una marca visible en la superficie, en general:',
   o=['No deben estar a más de un metro de profundidad', 'Deben estar a más de cinco metros',
      'Deben ser de piedra', 'Deben estar bajo el agua'], c=0, a='Menos de un metro de profundidad',
   w='Las huellas superficiales se deben a diferencias químicas, físicas y biológicas de las capas superiores, y la mayoría se producen por el comportamiento diferencial del suelo frente a un agente que actúa uniformemente.')
it('open', 'pros', '¿Por qué conviene combinar las técnicas de prospección en una secuencia ordenada antes de excavar?',
   a='Porque así se obtiene la información más completa posible del sitio estudiando las propiedades químicas y físicas de los sedimentos, aplicando cada técnica en el momento '
     'en que resulta más valiosa y eficiente. Eso tiene tres consecuencias prácticas: evita destruir el contexto, ayuda al arqueólogo a decidir dónde y cuánto debe excavar, '
     'y hace que la operación proporcione más datos y rinda más en tiempo y en dinero. La excavación destruye lo que excava, así que todo lo que pueda saberse sin cavar es información que no se pierde.')
it('mc', 'pros', 'Según Limbrey, la «información intrínseca» del suelo es:',
   o=['La contenida en el material que forma el suelo y en su distribución en el entorno',
      'La que aportan los residuos orgánicos y los utensilios depositados en él',
      'La que surge de la fotografía aérea', 'La de los documentos históricos'],
   c=0, a='La del material del suelo y su distribución',
   w='La otra es la «información contenida»: la que proporcionan los residuos orgánicos y los utensilios arqueológicos depositados sobre, dentro o debajo del suelo.')
it('mc', 'arc', '¿De qué depende la farmacia arcaica?',
   o=['Del entorno natural, de las sustancias que le proporciona el entorno inmediato',
      'Del comercio internacional', 'De la escritura', 'De los textos hipocráticos'],
   c=0, a='Del entorno inmediato',
   w='Si el entorno era rico en plantas medicinales la sociedad tenía medicamentos; si era pobre, la farmacia no los tenía.')
it('mc', 'arc', 'Las tribus amazónicas convivieron siglos con plantas que hoy son medicinales pero que para ellos no eran curativas. ¿Por qué?',
   o=['Porque carecían de la tecnología necesaria para obtener los principios activos y convertirlos en medicamentos',
      'Porque no las conocían', 'Porque estaban prohibidas por tabú',
      'Porque el clima las degradaba'], c=0, a='Por falta de tecnología',
   w='El punto del libro es que el entorno proporcione una sustancia no garantiza que la comunidad sepa identificarla ni darle forma farmacéutica: no siempre se aprovechan al máximo las posibilidades del entorno.')
it('mc', 'arc', '¿Qué es la farmacia creencial?',
   o=['Una farmacia en la que la eficacia, cuando existe, se consigue por la movilización de recursos psicológicos y no por principios activos',
      'La farmacia de los templos griegos', 'La farmacia basada en la doctrina humoral',
      'La farmacia monástica medieval'], c=0, a='La que dinamiza los productos mediante la creencia',
   w='En ausencia de medicamentos seguros y eficaces se recurría a la sugestión, la oración, la magia, el encantamiento, el trance y el éxtasis.')
it('mc', 'arc', 'La teoría de las señales, signos o signaturas sostiene que:',
   o=['Las plantas se eligen por su aspecto, color y forma, no por sus principios activos',
      'Cada planta lleva escrito su nombre', 'Las plantas actúan por los cuatro humores',
      'La dosis determina el efecto'], c=0, a='Se eligen por los signos externos',
   w='Si la planta es roja detiene las hemorragias, si es amarilla sirve para la ictericia, si tiene forma de cerebro sirve para los trastornos mentales y si su raíz es antropomórfica se la cree una panacea.')
it('ms', 'arc', '¿Qué funciones cumple el chamán en una sociedad simbólica?',
   o=['Diagnostica, pronostica y prescribe', 'Conoce las plantas, prepara y administra los medicamentos',
      'Recupera las almas perdidas y somete a los espíritus maléficos',
      'Es pieza imprescindible en la cohesión social del grupo',
      'Se limita exclusivamente a lo religioso'], c=[0, 1, 2, 3], a='Todas menos la última',
   w='Es a la vez sacerdote, pedagogo, enfermero, asesor, psicólogo, cirujano, médico y farmacéutico. Adquirió sus conocimientos por revelación de los espíritus o por un largo aprendizaje junto a otro chamán.')
it('mc', 'arc', 'Si la enfermedad se interpreta como la entrada al cuerpo de una suciedad material, la respuesta es:',
   o=['Una farmacia catártica, que limpia y purifica el cuerpo con agua y fuego',
      'El uso de amuletos y talismanes', 'La transferencia a un animal', 'La administración de un purgante galénico'],
   c=0, a='Una farmacia catártica',
   w='Cuando en cambio se la atribuye a una energía patógena, se la bloquea con amuletos y talismanes, o se recurre a la transferencia a otra persona, objeto o animal.')
it('open', 'arc', '¿Por qué el libro sostiene que la terapéutica de las comunidades arcaicas no puede juzgarse con el criterio de la sociedad contemporánea?',
   a='Porque juzgada así parece algo sin sentido, arbitrario y desconcertante, cuando en realidad fue una terapéutica coherente y lógica según los criterios de esas comunidades. '
     'Si se cree que un espíritu robó el alma, no hay medicamento más eficaz que el rito del chamán para recuperarla; si se está convencido de que la enfermedad es consecuencia de un pecado, '
     'ningún medicamento curará algo que exige confesión, arrepentimiento y penitencia. '
     'El principio general es que cada comunidad responde a la enfermedad con la terapéutica más acorde con su realidad, sus creencias, sus puntos de vista y sus valores.')
it('mc', 'civ', '¿Cuál es el texto más antiguo que se conserva de medicina y farmacia?',
   o=['La tablilla de Nippur, un recetario del tercer milenio antes de Cristo', 'El papiro de Ebers',
      'El Corpus hippocraticum', 'La Materia Médica de Dioscórides'], c=0, a='La tablilla de Nippur',
   w='El dato interesante es que el primer tratado de medicina que se conserva es, en realidad, un tratado técnico de farmacia.')
it('mc', 'civ', 'Sobre la farmacia mesopotámica, el libro sostiene que:',
   o=['Alcanzó un desarrollo notable y se desvinculó de la magia, aunque se incorporara a ritos donde la magia era predominante',
      'Fue enteramente mágica', 'No existió como tal', 'Era idéntica a la griega'],
   c=0, a='Era técnica, aunque se usara dentro de ritos mágicos',
   w='Algunas enfermedades se explicaban de forma natural y las curaban médicos laicos; otras se atribuían a los espíritus.')
it('mc', 'civ', 'En los remedios egipcios, ¿cómo debía ser preferentemente la leche de mujer que se usaba como excipiente?',
   o=['De una mujer que hubiese dado a luz un niño', 'De una mujer primeriza',
      'De una mujer mayor de 40 años', 'De cualquier mujer'], c=0, a='De una mujer que hubiera tenido un varón',
   w='Aparece en muchos remedios de la farmacopea egipcia, sobre todo en los colirios descritos en el papiro de Ebers.')
it('mc', 'civ', 'El hígado de buey crudo, macerado e instilado en el ojo se usaba en Egipto para:',
   o=['Las personas que ven mal de noche', 'Las hemorragias', 'La ictericia', 'Los trastornos mentales'],
   c=0, a='La ceguera nocturna',
   w='Es un ejemplo de la terapéutica de las señales y las analogías. Hoy sabemos que el hígado es rico en vitamina A, cuya deficiencia produce justamente ceguera nocturna, pero el criterio de la época era analógico, no bioquímico.')
it('mc', 'cla', 'El Ayurveda hindú postula la igualdad entre macrocosmos y microcosmos, con cinco elementos. ¿Cuáles son los tres principales?',
   o=['Viento, fuego y agua', 'Agua, aire y tierra', 'Azufre, mercurio y sal', 'Éter, tierra y fuego'],
   c=0, a='Viento, fuego y agua',
   w='Los dos secundarios son el éter y la tierra. En el organismo, por ejemplo, el éter está en los huesos.')
it('mc', 'cla', 'Empédocles habló de cuatro elementos. ¿Cuál de ellos representa la energía?',
   o=['El fuego', 'El agua', 'El aire', 'La tierra'], c=0, a='El fuego',
   w='Tierra, agua y aire corresponden a los estados sólido, líquido y gaseoso; el fuego es la energía.')
it('mc', 'cla', '¿Qué hicieron los hipocráticos con los cuatro elementos de Empédocles?',
   o=['Los convirtieron en el eje de la doctrina humoral, vinculando cada elemento con su humor',
      'Los rechazaron por completo', 'Los redujeron a tres', 'Los reemplazaron por los principios hipostáticos'],
   c=0, a='Los volvieron el eje del humoralismo',
   w='Los principios hipostáticos son de Paracelso, mucho después.')
it('mc', 'cla', 'En los textos hipocráticos, la palabra phármakon se usa como:',
   o=['Medicamento, alimento y a veces purgante', 'Solamente veneno', 'Solamente medicamento',
      'Instrumento quirúrgico'], c=0, a='Medicamento, alimento y purgante',
   w='Las escuelas de Cos y Cnido describen poco más de 200 plantas medicinales, sin descripción botánica, y las más numerosas son purgantes, laxantes y diuréticas.')
it('mc', 'cla', 'Los poemas toxicológicos Theriaka y Alexipharmaka se atribuyen a:',
   o=['Nicandro de Colofón', 'Dioscórides', 'Oribasio', 'Celso'], c=0, a='Nicandro de Colofón',
   w='Son probablemente del siglo II a.C. Theriaka tiene 958 hexámetros y de él circularon varios manuscritos ilustrados en Bizancio. En Alejandría, la actitud empírica favoreció la botánica farmacéutica y los médicos desarrollaron la toxicología.')
it('mc', 'rom', '¿Qué caracteriza a la fase romana de la ciencia griega?',
   o=['Pierde originalidad y se decanta hacia la compilación, con Celso, Dioscórides y Galeno',
      'Rompe con toda la tradición anterior', 'Abandona la farmacia',
      'Se centra en la cirugía'], c=0, a='La compilación')
it('mc', 'rom', '¿Cuál de estos autores antiguos conserva todavía hoy utilidad práctica en parte de sus monografías?',
   o=['Dioscórides', 'Celso', 'Galeno', 'Oribasio'], c=0, a='Dioscórides',
   w='Hizo la compilación más completa de la materia médica de su tiempo. Según el libro, las obras de Celso y Galeno hoy solo son útiles para los historiadores.')
it('mc', 'rom', 'Para Galeno, ¿qué distingue a un medicamento de un alimento?',
   o=['Que el medicamento es capaz de producir modificaciones humorales y el alimento no',
      'Que el medicamento se administra en dosis menores', 'Que el alimento es vegetal y el medicamento mineral',
      'Que el medicamento necesita receta'], c=0, a='La capacidad de producir alteraciones humorales')
it('mc', 'rom', '¿Por qué a las preparaciones vegetales se las llamó durante siglos «galénicas»?',
   o=['Porque se obtenían siguiendo las instrucciones descritas en los libros de Galeno sobre medicamentos',
      'Porque las inventó Galeno', 'Porque se preparaban en Galia',
      'Porque Galeno las prohibió'], c=0, a='Por las instrucciones de sus libros',
   w='Galeno fue médico, cirujano, dietista, farmacólogo y farmacéutico, y tenía una botica en su consultorio, como era costumbre en su época.')
it('mc', 'rom', 'Inspirándose en Aristóteles, Galeno sostuvo que los medicamentos tienen virtud terapéutica en acto y en potencia. Su ejemplo era:',
   o=['El fuego tiene la cualidad caliente en acto y la pimienta la tiene en potencia',
      'El agua tiene la cualidad fría en acto y el hielo en potencia',
      'El oro tiene la perfección en acto y el plomo en potencia', 'La triaca tiene todas las virtudes en acto'],
   c=0, a='El fuego en acto, la pimienta en potencia')
it('mc', 'med', '¿Quién es considerado el compilador del galenismo medieval?',
   o=['Oribasio', 'Aecio', 'Avicena', 'Mesué'], c=0, a='Oribasio',
   w='Nació en Pérgamo, como Galeno, en el siglo IV, y fue médico de Juliano el Apóstata. Escribió la Iatrica synagogai, de 60 libros, y la resumió en la Synopsis, de nueve partes. Sus compilaciones se usaron más que los textos originales de Galeno, así que el galenismo medieval es más la versión de Oribasio que la obra original.')
it('mc', 'med', '¿Qué nueva forma farmacéutica introdujeron los árabes?',
   o=['Los jarabes', 'Las cápsulas', 'Los comprimidos', 'Los supositorios'], c=0, a='Los jarabes')
it('mc', 'med', '¿Qué es un albarelo?',
   o=['El recipiente de cerámica específicamente farmacéutico: una vasija cilíndrica de boca ancha, más estrecha en el centro, con tapa e inscripción',
      'Un mortero de piedra', 'Un alambique de destilación', 'Un molde para grabar pastillas'],
   c=0, a='El bote de farmacia de cerámica',
   w='Era frecuente que fueran vidriados, porque los árabes dominaban esa técnica. El estrechamiento central servía para facilitar el manejo.')
it('ms', 'med', '¿Qué operaciones farmacéuticas dominaban los árabes?',
   o=['Destilar, filtrar y sublimar', 'Molturar y obtener cocimientos e infusiones',
      'Preparar píldoras, pomadas y pastillas', 'Grabar el nombre del medicamento en las pastillas con moldes',
      'Esterilizar por calor seco'], c=[0, 1, 2, 3], a='Todas menos la esterilización',
   w='Usaron además el sistema de pesas medicinales de griegos y romanos, con tamices, morteros, espátulas, alambiques y aparatos para sublimar.')
it('mc', 'med', 'La tradición atribuye la fundación de la Escuela de Salerno a cuatro médicos que enseñaban en cuatro lenguas. ¿Qué muestra esa leyenda?',
   o=['El carácter laico de la escuela y su respeto a las cuatro grandes tradiciones de la medicina medieval',
      'Que la escuela era religiosa', 'Que solo se enseñaba en latín',
      'Que la escuela rechazaba la medicina árabe'], c=0, a='Su carácter laico y plural',
   w='Los cuatro eran Salerno en latín, Pontos en griego, Adela en árabe y Helino en hebreo. La escuela funcionaba como una versión medieval de la escuela de Cos y estuvo vinculada al monasterio de Montecassino.')
it('mc', 'med', '¿Cuáles fueron los textos farmacéuticos más consultados de la Edad Media latina?',
   o=['Los Antidotarios salernitanos, junto con los Cánones de Mesué y la obra de Nicolás Myrepsós',
      'La Materia Médica de Dioscórides', 'El Compendium aromatariorum', 'El Tetrabiblon de Aecio'],
   c=0, a='Los Antidotarios salernitanos')
it('mc', 'alq', 'El libro vincula los orígenes de la alquimia con:',
   o=['La metalurgia y los «señores del fuego»', 'La astrología', 'La botánica', 'La cirugía'],
   c=0, a='La metalurgia',
   w='Los que podían manipular y fundir los metales tenían un poder decisivo, porque cada metal abría las puertas a nuevas formas de organización social.')
it('mc', 'alq', '¿Qué buscaban los alquimistas al hablar de «oro filosófico»?',
   o=['Un oro perfecto, distinto del oro real, que seguía siendo imperfecto',
      'Una moneda de curso legal', 'Un colorante para medicamentos', 'Un disolvente universal'],
   c=0, a='El oro perfecto, el de los filósofos')
it('open', 'alq', '¿Cómo entendían los alquimistas la transmutación de los metales?',
   a='No la veían solo como un cambio de un metal en otro, sino como una curación. Para ellos los metales reales estaban enfermos e imperfectos, y transmutarlos era sanarlos y perfeccionarlos. '
     'Esa idea de perfeccionar la materia es la que después, aplicada a los remedios, desemboca en la farmacia química del Renacimiento: si la materia puede purificarse y perfeccionarse, '
     'entonces se pueden preparar remedios químicos, que es exactamente lo que defenderá Paracelso.')
it('mc', 'ren', '¿Quién es considerado el fundador de la yatroquímica?',
   o=['Paracelso', 'Vesalio', 'Fracastoro', 'Servet'], c=0, a='Paracelso',
   w='La yatroquímica es la explicación química del organismo. En el mismo período, Fracastoro formula una nueva epidemiología, Servet descubre la circulación pulmonar y Vesalio funda la nueva anatomía.')
it('mc', 'ren', '¿Cuáles son los tres principios hipostáticos con los que Paracelso reemplazó a los humores?',
   o=['Azufre, mercurio y sal', 'Agua, aire y fuego', 'Viento, fuego y agua', 'Sangre, flema y bilis'],
   c=0, a='Azufre, mercurio y sal',
   w='Las enfermedades pasaron a ser azufradas, mercuriales y salinas, y el equilibrio humoral fue reemplazado por el equilibrio de los tres principios.')
it('mc', 'ren', 'Paracelso reemplazó los tres espíritus de los galenistas (animal, vital y natural) por:',
   o=['Un alquimista interno, el Archeus', 'El pneuma', 'El Archeus y el Mercurius', 'La vis medicatrix naturae'],
   c=0, a='El Archeus',
   w='Actúa sobre los principios hipostáticos con la finalidad de alcanzar la salud.')
it('ms', 'ren', '¿Con qué tres aportes se formó la materia médica renacentista?',
   o=['Los simples, predominantemente vegetales, descritos por los griegos y sus comentadores árabes',
      'Los remedios químicos como el mercurio y el antimonio, preconizados por los paracelsistas',
      'Las plantas americanas, como el guayaco', 'Los antibióticos'], c=[0, 1, 2], a='Los tres primeros')
it('vf', 'ren', 'Según el libro, la fisiología paracelsista, al explicarse de forma química, es un inicio muy incipiente de la bioquímica.',
   c=True, a='Verdadero')
it('mc', 'ame', '¿Cuál fue la droga americana de mayor impacto en la farmacia renacentista?',
   o=['El guayaco', 'La quina', 'El tabaco', 'La jalapa'], c=0, a='El guayaco',
   w='Fue el medicamento que generó mayores negocios e intereses: los banqueros Fugger tenían su monopolio y pagaron a médicos para que escribieran sobre sus virtudes.')
it('mc', 'ame', '¿Por qué los banqueros Fugger tenían el monopolio del guayaco?',
   o=['Como una de las recompensas por haber contribuido a la campaña que convirtió a Carlos I de España en el emperador Carlos V',
      'Por un privilegio papal', 'Porque lo descubrieron ellos',
      'Porque lo cultivaban en Alemania'], c=0, a='Como recompensa por financiar a Carlos V')
it('mc', 'ame', 'Monardes se opuso al uso de plantas exóticas en su Pharmacodilosis de 1536 y después cambió de opinión. ¿Qué dice el libro sobre ese cambio?',
   o=['Que cambió cuando tuvo intereses personales en el comercio de los remedios americanos',
      'Que cambió por nuevas pruebas experimentales', 'Que nunca cambió de opinión',
      'Que lo obligó la Corona'], c=0, a='Por intereses personales',
   w='Su objeción original era razonable: sostenía que las plantas exóticas se estropeaban durante el transporte y el almacenamiento.')
it('ms', 'ame', '¿Cuáles de estas plantas americanas describió Monardes?',
   o=['El tabaco', 'Los bálsamos de Perú y de Tolú', 'La jalapa, el michoacán y el sasafrás',
      'El guayaco y las zarzaparrillas', 'La belladona'], c=[0, 1, 2, 3], a='Todas menos la belladona',
   w='Escribió sobre los antisifilíticos, que garantizaban un mercado excelente: el guayaco, la China (Smilax pseudochina) y las zarzaparrillas.')
it('mc', 'ame', '¿Por qué los especieros venecianos preparaban la triaca preferentemente en mayo?',
   o=['Porque en ese mes los simples que entraban en su composición estaban en mejor estado de conservación',
      'Porque era el mes del santo patrono', 'Porque en mayo bajaba el precio de los ingredientes',
      'Porque el calor del verano aceleraba la mezcla'], c=0, a='Por el estado de los simples',
   w='La preparación era un acto público ante notables y curiosos, con los ministros de justicia y el colegio de peritos del arte de la especiería presentes, y el operario que mezclaba llevaba casaca blanca y pantalones rojos para que el público pudiera distinguirlo.')
it('mc', 'ame', '¿Cuál fue el primer libro de farmacia impreso en Europa?',
   o=['El Compendium aromatariorum, de Saladino de Ascolo (Bolonia, 1488)',
      'El Enchiridion de Miguel Dusseau (1561)', 'La Materia Médica de Dioscórides',
      'Los Antidotarios salernitanos'], c=0, a='El Compendium aromatariorum',
   w='Lo escribió el médico Saladino de Ascolo a pedido de los boticarios: describe las virtudes del buen boticario, la distribución de la botica, los libros que debe consultar y los criterios para confeccionar las fórmulas.')
it('vf', 'ame', 'La triaca perdió todo su prestigio en cuanto el galenismo sufrió sus primeros ataques de envergadura, en el siglo XVI.',
   c=False, a='Falso',
   w='Al contrario: siguió gozando de prestigio durante todo el mundo moderno a pesar de su probada ineficacia, y precisamente en el siglo XVI los especieros más ricos y famosos la preparaban con gran ceremonia.')
it('mc', 'ilu', '¿Qué observación llevó a Jenner a la vacunación antivariólica?',
   o=['Que las ordeñadoras afectadas por la viruela de las vacas no padecían la viruela humana',
      'Que la viruela no afectaba a los niños', 'Que los enfermos de viruela no volvían a enfermar',
      'Que el pus variólico perdía virulencia con el calor'], c=0, a='La inmunidad de las ordeñadoras',
   w='Era discípulo de John Hunter, el mejor cirujano inglés de su época.')
it('prob', 'ilu', 'Reconstruí el experimento de Jenner de 1796: quién fue inoculado, con qué, de quién provenía el material y cuál fue el resultado.',
   pi='El libro da los nombres de las dos personas involucradas.',
   d=['Año: 1796', 'Observación previa: la viruela vacuna adopta en el hombre formas benignas'],
   s=[{'t': 'A quién', 'e': 'Jenner inoculó a un niño sano.', 'r': 'James Phipps'},
      {'t': 'Con qué', 'e': 'Viruela vacuna, no viruela humana.', 'r': 'Material procedente de una ordeñadora, Sarah Nelmes'},
      {'t': 'Resultado', 'e': 'El niño quedó expuesto después al contagio de la viruela humana.',
       'r': 'No la padeció: quedó inmunizado, es decir «vacunado»'}],
   a='En 1796 Jenner inoculó al niño sano James Phipps con viruela vacuna procedente de la ordeñadora Sarah Nelmes. El niño quedó inmunizado y no padeció la viruela humana aunque estuvo expuesto al contagio. '
     'Fue el inicio de la profilaxis antiinfecciosa moderna.',
   x='El Parlamento británico aprobó dos donativos nacionales a favor de Jenner, en 1802 y 1807, en reconocimiento de su obra.')
it('mc', 'ilu', '¿Quién dirigió la expedición española de vacunación antivariólica que zarpó en 1803?',
   o=['Francisco Javier de Balmis', 'Francisco Piguillem', 'José Celestino Mutis', 'Hipólito Ruiz'],
   c=0, a='Balmis',
   w='Fue a Canarias, Puerto Rico, Caracas, Centroamérica, los virreinatos meridionales, Filipinas, Macao y Cantón: un programa de vacunación masiva por iniciativa gubernamental para mejorar la salud pública. Piguillem fue el primer defensor de la vacunación en España, con su obra de 1801.')
it('mc', 'ilu', '¿Cuál es el cambio metodológico de fondo que introduce Hahnemann?',
   o=['Deja de basarse en señales externas, como la forma y el color de las plantas, para ensayar la acción de las sustancias puras a diferentes dosis y catalogar los síntomas que producen',
      'Vuelve a la teoría de las signaturas', 'Abandona el laboratorio',
      'Reemplaza los humores por los principios hipostáticos'], c=0, a='Ensayar sustancias puras en lugar de leer signos',
   w='Hahnemann (1755-1843) reelaboró las teorías arcaicas sobre la cura por semejantes y las formuló al gusto de la Ilustración, de forma racional y científica: la forma, antes decisiva, pasa a ser irrelevante.')
it('ms', 'ilu', 'Relacioná las expediciones ilustradas con su destino:',
   o=['Hipólito Ruiz y Joseph Pavón: Perú y Chile (1777-1788)',
      'José Celestino Mutis: Nueva Granada (1783-1808)',
      'Martín Sessé y Vicente Cervantes: Nueva España (1787-1803)',
      'Juan de Cuéllar: Filipinas (1786-1801)', 'Malaspina: solo el Río de la Plata'],
   c=[0, 1, 2, 3], a='Todas menos la de Malaspina',
   w='Malaspina hizo la circunnavegación alrededor del mundo entre 1789 y 1794, y viajaron con él varios botánicos.')
it('open', 'ilu', '¿Qué problema común tuvieron todas las expediciones ilustradas?',
   a='Un desfase entre los objetivos, casi quiméricos, y la posibilidad real de que los naturalistas llevaran adelante el trabajo de campo. '
     'Eso complicó las expediciones, las encareció y dificultó la publicación de materiales que resultaron más extensos de lo que las autoridades habían previsto. '
     'El caso más claro es la expedición de Sessé y Mociño por México, Centroamérica, Cuba y Puerto Rico: debía durar seis años, de 1787 a 1793, y se prolongó hasta 1803.')

data = {'key': K, 'items': items, 'teoria': teoria, 'exams': [], 'lessons': {}}
json.dump(data, open(f'site/data/{K}.json', 'w'), ensure_ascii=False)
b = json.load(open('site/bank.json'))
b['materias'] = [m for m in b['materias'] if m['key'] != K]
b['materias'].append({'key': K, 'nombre': 'Introducción a la Problemática Farmacéutica', 'corto': 'Intro. Problemática',
                      'color': '#5d4037', 'n': len(items), 'nt': len(teoria), 'anio': 1, 'nplan': 3})
for p_ in b['plan']:
    if p_['n'] == 3: p_['key'] = K
json.dump(b, open('site/bank.json', 'w'), ensure_ascii=False)
p = json.load(open('site/pref.json')); p['ip-'] = K; json.dump(p, open('site/pref.json', 'w'), ensure_ascii=False)
print(len(items), 'items ·', len(teoria), 'temas')
