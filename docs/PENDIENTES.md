# PENDIENTES — Prácticas Facu

Inventario del Drive y registro de lo que falta cargar. Se actualiza en cada versión.

Última actualización: 14/12/2026 (v38).

## Lo que cambió en v36: acceso al disco

Desde esta versión leo los archivos **directamente desde «Mi unidad» sincronizada en la PC** (`C:\Users\matia\Mi unidad\Facu\Materias`, acceso de solo lectura). Eso cambia todo el cuadro de bloqueos:

- **El límite de 10 MB dejó de existir** para las 28 carpetas sincronizadas. Desde el disco puedo leer archivos de hasta 400 MB. Los 154 archivos de más de 10 MB que había ahí ya son legibles.
- **Las subcarpetas sin resolver dejaron de ser un problema**: el listado del disco trae la ruta completa de cada archivo. El listado recursivo se cortó en 2.000 entradas (de 28 carpetas, llegó hasta Higiene); las que faltan se listan de a una.
- **Cuatro carpetas no están en el disco**: Anatomía, Histología, Bromatología y Farmacología II están en «Compartido conmigo», que no sincroniza. Para leerlas así: clic derecho → «Organizar» → «Añadir acceso directo» a «Mi unidad». Mientras tanto se leen por el conector, con el límite de 10 MB.

## Novedades v38

- **Biotecnología** creada y **Farmacología II** con teoría: ya no están bloqueadas.
- **Carpetas compartidas: todas revisadas.** Anatomía cargada; Fisiología, Fisiopatología y «5to año» ya estaban cubiertas.
- **Audios de Farmacognosia:** la parte 1 ya está transcrita; falta que termine la parte 2 y cargar las dos.
- **Bromatología (plan n.º 33):** hay material en la carpeta de Biotecnología («RESUMEN SEGUNDO PARCIAL»). Falta crear la materia.
- **Bloqueados por el filtro, no se reintentan:** Química Medicinal de Fandiño; la parte de Farmacognosia sobre drogas de uso indebido.
- **Sincronización de Drive para escritorio:** sigue pendiente revisar el ícono de Drive en la PC.

## Novedades v37

- **Videos de Inmunología: resuelto.** Las 12 clases están transcritas, cargadas y subidas a Drive.
- **Audios de Farmacognosia (2):** pendientes. Se transcriben con el mismo script pasándole la carpeta.
- **Sincronización de Drive para escritorio:** la carpeta «Mi unidad» del disco dejó de sincronizar a fines de noviembre. Hay que revisar el ícono de Drive en la barra de tareas (pausado o con error). Mientras tanto, lo que está en el disco se puede leer, pero lo nuevo de Drive no aparece ahí.
- **Carpetas compartidas pendientes de abrir:** Química Medicinal Fandiño (apuntes 2021, 7 MB), Fisiología, Libros de Fisiología, Fisiopatología, «5to año», y el resto de la de Anatomía (temas del 1.er parcial de 25 MB, clases con audio, sistema nervioso y endocrino). Como no están en el disco, rige el límite de 10 MB del conector.
- **Decisión pendiente:** si se intenta cargar Farmacología II y Biotecnología de a partes.

## Qué queda bloqueado y por qué

### Apuntes manuscritos
Son la nueva categoría que más pesa. Hay dos casos:
- **Prolijos y legibles** (por ejemplo el «Resumen final» de Química Medicinal): el OCR falla pero **leerlos como imagen, página por página, funciona bien**. Es lento pero viable.
- **Desprolijos o con mala foto**: ni OCR ni imagen. En esta categoría quedaron «carpeta tecnia 3.pdf» (Farmacotecnia III, 45 pág.), la «Carpeta Fisicoquímica Teórico-Práctico 2019» (116 pág.), los apuntes y el resumen de Farmacotecnia II (47 y 19 pág.), «CLASE 1 Y 2.pdf» de Valoración y la mayor parte del parcial escaneado de Farmacognosia. Lo legible de Farmacotecnia III (polvos, molienda, mezclado) ya está en sus temas.

### Videos sin transcripción
- **Inmunología**: 12 clases, 1,2 GB. **En curso**: está instalado faster-whisper en la PC con el script `transcribir.py`; falta correrlo. Deja un `.txt` al lado de cada video y yo lo leo desde el disco.
- **Farmacognosia**: dos audios de clase en .aac («clase 17-06 parte 1», «parte 2», 60 y 44 MB). El mismo script los transcribe si se le pasa esa carpeta.

### Temas bloqueados por el clasificador (no se reintentan)
- **41. Toxicología Farmacéutica** — carpeta entera, sin materia creada.
- **Microbiología** — virología y bacteriología.
- **Química Medicinal** — opioides (también se omitió esa sección del «Resumen final»).

### Libros de texto
No se cargan: Robbins, Lodish, Alberts, Lehninger, Goodman & Gilman, Abbas, Brock, Harrison y similares. Son material editorial, y lo que la app necesita está en los apuntes de cátedra.

### Archivos mal ubicados
- En `28.Inmunologia/Parciales` hay **parciales de Farmacognosia**. Ya se cargaron en Farmacognosia (v36), pero conviene moverlos a su carpeta.

## Próximos archivos grandes con más valor (ya legibles desde el disco)
- Farmacognosia: «RESUMEN FARMACOGNOSIA 2026 - Carolina Law.s» (55 MB), «Recu 87» (23 MB), «Guía de Ejercicios de extracción» (28 MB), «Control de calidad» (43 MB), «Hplc» (13 MB).
- Biofarmacia: «Resumen 2do parcial biofarmacia» (34 MB).
- Química Biológica: «RESUMEN Felipe» (52 MB), unidades IX y X en .pptx.
- Higiene: «Agua 2026», «Clase 1», enfermedades por grupo.
- Fisiopatología: ya tiene 1.266 preguntas; el banco «05-10-21» (533 pág.) estaba cargado de antes.

## Inventario por materia

### 22.Fisiopatologia — 150 archivos, 1587 MB (7 sobre el límite, 18 imágenes sueltas)

- Cuadros Por Patología.pdf — 0.25 MB
- Link Interactivo — 0.00 MB
- 1 Páncreas Endocrino-1 Clase y DBT.pdf — 8.62 MB `Claudia`
- 1-ANEMIAS-GENERALIDADES_ Clase 2 Parte 1.pdf — 1.51 MB `Claudia`
- 1-Generalidades - Clase 1 parte 1_s.pdf — 4.09 MB `Claudia`
- 1-HEMORRAGIA DIGESTIVA Clase.pdf — 2.47 MB `Claudia`
- 1-ICTERICIAS-COLELITIASIS Clase.pdf — 2.74 MB `Claudia`
- 1-RESTRICTIVAS Y OBSTRUCTIVAS Clase.pdf — 7.55 MB `Claudia`
- 2 Paratiroides -1 Clase.pdf — 0.96 MB `Claudia`
- 2-ANEMIAS-I__Clase 2_Parte   2.pdf — 5.15 MB `Claudia`
- 2-DIARREAS clase.pdf — 1.39 MB `Claudia`
- 2-HT PORTAL Clase.pdf — 0.86 MB `Claudia`
- 2-NEUMONIAS, INSUF RESP, HT PULMONAR Clase.pdf — 3.85 MB `Claudia`
- 2-Neoplasias - Clase 1 parte 2.pdf — 4.27 MB `Claudia`
- 3 - POLICITEMIA - Clase 3_ Parte 2.pdf — 0.83 MB `Claudia`
- 3-ANEMIAS-II - Clase 3 _Parte 1.pdf — 6.00 MB `Claudia`
- 3-HEPATITIS-CIRROSIS-INSUF HEPATICA Clase.pdf — 3.90 MB `Claudia`
- 3-PATOLOGÍA PLEURAL Clase.pdf — 1.02 MB `Claudia`
- 3-PATOLOGÍAS ESOFAGO-GASTRO-DUODENAL Clase.pdf — 5.13 MB `Claudia`
- 3_Hipotálamo e Hipófisis 2025 Clase.pdf — 1.36 MB `Claudia`
- 4-PATOLOGIA PANCREATICA clase.pdf — 1.02 MB `Claudia`
- 4-PATOLOGÍAS INTESTINO DELGADO-GRUESO clase.pdf — 7.28 MB `Claudia`
- 5 suprarrenal-1.pdf — 4.06 MB `Claudia`
- 6 - LEUCEMIAS Y LINFOMAS Clase Lunes 25_8.pdf — 7.61 MB `Claudia`
- ACV Clase.pdf — 3.91 MB `Claudia`
- ALZHEIMER.pdf — 1.41 MB `Claudia`
- ARRITMIAS Clase.pdf — 6.42 MB `Claudia`
- ATEROSCLEROSIS clase.pdf — 4.28 MB `Claudia`
- CARDIOPATIAS ISQUEMICAS  Clase.pdf — 6.20 MB `Claudia`
- CASO CLINICO RENAL FISIOPATOLOGIA.pptx — 1.10 MB `Claudia`
- CASOS CLÍNICOS SISTEMA NERVIOSO.pdf — 0.11 MB `Claudia`
- COMA.pdf — 2.98 MB `Claudia`
- Caso clinico. Fisiopatologia - Final.pdf — 0.44 MB `Claudia`
- Casos Clínicos SN.pdf — 16.21 MB **[+10MB]** `Claudia`
- ENF NEUROMUSCULARES.pdf — 6.02 MB `Claudia`
- ESCLEROSIS MULTIPLE Clase.pdf — 1.08 MB `Claudia`
- Exposicion_Fisiopatologia_Digestivo_Hepatobiliar.pdf — 3.51 MB `Claudia`
- HEMORRAGIAS Clase 30_8.pdf — 3.54 MB `Claudia`
- HIPERTENSION Clase.pdf — 2.17 MB `Claudia`
- INFLAMACIÓN Y AUTOINMUNIDAD - Clase Sa 23_8.pdf — 4.79 MB `Claudia`
- INSUF CARDIACA Clase.pdf — 4.44 MB `Claudia`
- INSUF RENAL AGUDA-NEFROTICO-NEFRITICO-LITIASIS clase.pdf — 4.04 MB `Claudia`
- INSUF RENAL CRONICA Clase.pdf — 2.80 MB `Claudia`
- PARKINSON.pdf — 1.28 MB `Claudia`
- SHOCK clase.pdf — 1.42 MB `Claudia`
- SIND MENINGEO Clase.pdf — 3.42 MB `Claudia`
- TROMBOSIS Y EMBOLIAS Clase.pdf — 2.81 MB `Claudia`
- Fisiopatología temas que tomaron en el final.docx — 0.01 MB `Javi`
- 1 Parcial.pdf — 180.10 MB **[+10MB]** `WP`
- 2do parcial fisiopato TN.pdf — 6.89 MB `WP`
- 2parcial pato.pdf — 141.97 MB **[+10MB]** `WP`
- Fisiopatologia_Cuadro_comparativo.pdf — 0.68 MB `WP`
- SEGUNDO PARCIAL 2025 - FISIOPATOLOGÍA-1.pdf — 4.35 MB `WP`
- Segundo_parcial_Fisiopatologia_2026.docx — 0.02 MB `WP`
- WhatsApp Image 2026-12-03 at 10.53.15.jpeg — 0.04 MB `WP`
- WhatsApp Image 2026-12-03 at 10.53.16.jpeg — 0.19 MB `WP`
- WhatsApp Image 2026-12-03 at 10.53.18.jpeg — 0.15 MB `WP`
- WhatsApp Image 2026-12-03 at 10.53.18m.jpeg — 0.09 MB `WP`
- WhatsApp Image 2026-12-03 at 10.53.19.jpeg — 0.26 MB `WP`
- WhatsApp Image 2026-12-03 at 10.53.19m.jpeg — 0.15 MB `WP`
- WhatsApp Image 2026-12-03 at 10.53.20m.jpeg — 0.15 MB `WP`
- WhatsApp Image 2026-12-03 at 10.53.20mm.jpeg — 0.16 MB `WP`
- WhatsApp Image 2026-12-03 at 10.53.20mmm.jpeg — 0.13 MB `WP`
- WhatsApp Image 2026-12-03 at 10.53.20mmmm.jpeg — 0.04 MB `WP`
- WhatsApp Image 2026-12-03 at 10.53.38mmmmm.jpeg — 0.15 MB `WP`
- WhatsApp Image 2026-12-03 at 10.53.39mmmm.jpeg — 0.14 MB `WP`
- WhatsApp Image 2026-12-03 at 10.53.39mmmmm.jpeg — 0.15 MB `WP`
- WhatsApp Image 2026-12-03 at 10.53.39mmmmmmm.jpeg — 0.13 MB `WP`
- cuadro_fisiopatologia.pdf — 0.03 MB `WP`
- fisiopatologia-20261203T134312Z-1-001.zip — 882.31 MB **[+10MB]** `WP`
- m.jpeg — 0.09 MB `WP`
- mm.jpeg — 0.04 MB `WP`
- mmm.jpeg — 0.14 MB `WP`
- mmmmmm.jpeg — 0.16 MB `WP`
- primer-parcial-autocorrejido javivale-resuelto.docx — 0.05 MB `WP`
- resumen-fisiopatologia-anemias-v2.docx — 0.04 MB `WP`
- segundo_parcial_fisiopato (3).html — 0.13 MB `WP`
- segundo_parcial_fisiopato.html — 0.12 MB `WP`
- 1 - APUNTE MELI NEOPLASIAS Y GENERALIDADES.pdf — 0.28 MB `resumenes`
- 10 - APUNTE MELI CARDIOPATÍAS ISQUÉMICAS.pdf — 1.41 MB `resumenes`
- 11- APUNTE MELI INSUFICIENCIA CARDÍACA.pdf — 2.45 MB `resumenes`
- 12 - APUNTE MELI ARRITMIAS.pdf — 1.18 MB `resumenes`
- 13 - APUNTE MELI TIPOS DE SHOCK.pdf — 1.58 MB `resumenes`
- 14 - APUNTE MELI PATOLOGÍAS RESPIRATORIAS I.pdf — 2.49 MB `resumenes`
- 15 - APUNTE MELI PATOLOGÍAS RESPIRATORIAS II.pdf — 3.29 MB `resumenes`
- 16 - APUNTE MELI PATOLOGÍA PLEURAL.pdf — 1.99 MB `resumenes`
- 17 - APUNTE MELI PATOLOGÍAS RENALES I.pdf — 2.02 MB `resumenes`
- 18 - APUNTE MELI PATOLOGÍAS RENALES II.pdf — 2.27 MB `resumenes`
- 19 - APUNTE MELI HEMORRAGIAS DIGESTIVAS.pdf — 3.12 MB `resumenes`
- 2 - APUNTES MELI ANEMIAS.pdf — 0.35 MB `resumenes`
- 20 - APUNTE MELI PATOLOGIAS ESOFAGO GASTRO DUODENAL RESUMEN.pdf — 0.20 MB `resumenes`
- 21 - APUNTE MELI DIARREAS.pdf — 1.80 MB `resumenes`
- 22 - APUNTE MELI PATOLOGÍAS INTESTINO DELGADO Y GRUESO.pdf — 3.60 MB `resumenes`
- 23 - APUNTES MELI PATOLOGÍAS HEPÁTICAS I.pdf — 0.20 MB `resumenes`
- 24 - APUNTES MELI PATOLOGÍAS HEPÁTICAS II.pdf — 0.62 MB `resumenes`
- 25 - APUNTES MELI PATOLOGIAS HEPÁTICAS III.pdf — 1.65 MB `resumenes`
- 26 - APUNTES MELI PATOLOGÍA PANCREÁTICA.pdf — 0.69 MB `resumenes`
- 27 - APUNTE MELI ACV.pdf — 1.93 MB `resumenes`
- 28 - APUNTE MELI COMA Y SÍNDROME MENINGEO.pdf — 0.23 MB `resumenes`
- 29 - APUNTE MELI PARKINSON.pdf — 1.13 MB `resumenes`
- 3 - APUNTES MELI POLICITEMIA.pdf — 0.22 MB `resumenes`
- 30 - APUNTE MELI ALZHEIMER.pdf — 0.66 MB `resumenes`
- 31 - APUNTE MELI ESCLEROSIS MÚLTIPLE.pdf — 1.35 MB `resumenes`
- 32 - APUNTE MELI HIPOTALAMO E HIPOFISIS.pdf — 0.91 MB `resumenes`
- 33 - APUNTE MELI DIABETES MELITUS.pdf — 0.98 MB `resumenes`
- 34 - APUNTE MELI TIROIDES.pdf — 0.35 MB `resumenes`
- 35 - APUNTE MELI GLÁNDULA SUPRARRENAL.pdf — 4.27 MB `resumenes`
- 4 - APUNTES MELI INFLAMACIÓN Y AUTOINMUNIDAD.pdf — 0.59 MB `resumenes`
- 5 - APUNTE MELI LEUCEMIAS Y LINFOMAS 2026.pdf — 0.43 MB `resumenes`
- 6 - APUNTE MELI TRANSTORNO DE LA HEMOSTASIA.pdf — 0.56 MB `resumenes`
- 7 - APUNTE MELI TROMBOSIS Y EMBOLIAS.pdf — 0.55 MB `resumenes`
- 8 - APUNTE MELI ATEROESCLEROSIS.pdf — 0.08 MB `resumenes`
- 9 - APUNTE MELI HIPERTENSIÓN ARTERIAL.pdf — 0.34 MB `resumenes`
- ALZHEIMER.pdf — 0.17 MB `resumenes`
- APUNTES FISIOPATOLOGIA seg parcial.pdf — 9.80 MB `resumenes`
- APUNTES FISIOPATOLOGIA.docx — 46.28 MB **[+10MB]** `resumenes`
- APUNTES FISIOPATOLOGIA.pdf — 8.10 MB `resumenes`
- ATOMOXETINA.pdf — 0.06 MB `resumenes`
- Anemias - frotis.docx — 2.49 MB `resumenes`
- PUNTES FISIOPATOLOGIA.docx — 49.99 MB **[+10MB]** `resumenes`
- PUNTES FISIOPATOLOGIA.pdf — 8.07 MB `resumenes`
- RESUMEN PREGUNTAS ANEMIA.pdf — 0.20 MB `resumenes`
- RESUMEN PREGUNTAS ARRITMIAS.pdf — 0.10 MB `resumenes`
- RESUMEN PREGUNTAS COMA Y OTROS TRAST DE CONC.pdf — 0.33 MB `resumenes`
- RESUMEN PREGUNTAS FISIOPATO 1ER PARCIAL.pdf — 1.04 MB `resumenes`
- RESUMEN PREGUNTAS HIPERTENSION ARTERIAL , ISQUEMIAS ,ANGINAS.pdf — 0.19 MB `resumenes`
- RESUMEN PREGUNTAS INSUFICIENCIA CARDIACA.pdf — 0.20 MB `resumenes`
- RESUMEN PREGUNTAS SHOCK.pdf — 0.14 MB `resumenes`
- RESUMEN PREGUNTAS TORMBOSIS Y ATEROESCLEROSIS.pdf — 0.36 MB `resumenes`
- RESUMEN PREGUNTAS TRASTORNOS HEMOSTATICOS.pdf — 0.33 MB `resumenes`
- RESUMEN SDM MENINGEO.pdf — 0.39 MB `resumenes`
- Renal_1.docx — 1.22 MB `resumenes`
- Resumen final de FisioPatologia.docx — 23.08 MB **[+10MB]** `resumenes`
- SEUMEN DE ACV.pdf — 0.19 MB `resumenes`
- Test Pancreas Endocrino.pdf — 0.15 MB `resumenes`
- acv.pdf — 0.19 MB `resumenes`
- coma y otros trastornos.pdf — 0.19 MB `resumenes`
- esclerosis multiple-1.pdf — 0.08 MB `resumenes`
- hemorragias digestivas y diarrea.pdf — 0.13 MB `resumenes`
- insuf renal cronica.pdf — 0.05 MB `resumenes`
- insuficiencia renal aguda (1).pdf — 0.17 MB `resumenes`
- parkinson final.pdf — 0.14 MB `resumenes`
- patologias de lintestino delgado y grueso.pdf — 0.17 MB `resumenes`
- patologias del esofago.pdf — 0.17 MB `resumenes`
- patologias hepaticas (1).pdf — 0.33 MB `resumenes`
- patologias pancreaticas (1).pdf — 0.06 MB `resumenes`
- resumen preguntas neoplasia.pdf — 0.14 MB `resumenes`
- resumen preguntas respiratorio.pdf — 0.17 MB `resumenes`
- resumen preguntas sanguineo, inflamacion.pdf — 0.50 MB `resumenes`
- sdm meningeo.pdf — 0.43 MB `resumenes`

### 37.Higiene — 143 archivos, 398 MB (5 sobre el límite, 15 imágenes sueltas)

- 0120-386X-rfnsp-35-02-00236  Indicadores microbiologicos de la calidad de agua..pdf — 0.59 MB `Archivos Canvas`
- 11-CIRCULAR-DEL-31-DE-JULIO-2013-ACTUALIZACION-ALERTA-DE-BROTE-MULTICENTRICO-POR-COMPLEJO-BUKHOLDERIA-CEPACIA-N3.pdf — 0.25 MB `Archivos Canvas`
- 16-CONTROL MICROBIOLOGICO DE AMBIENTES, SUPERFICIES, PERSONAL.ppt — 2.10 MB `Archivos Canvas`
- 17-CONTROLES HIGIENICOS 2026.ppt — 2.44 MB `Archivos Canvas`
- 18.1-TP CONTROLES HIGIÉNICOS MEDICAMENTOS, MATERIAS PRIMAS, COSMÉTICOS Y ALIMENTOS.pdf — 0.30 MB `Archivos Canvas`
- 3-Agua gus 5.pdf — 27.10 MB **[+10MB]** `Archivos Canvas`
- 30 - HIGIENE LISTADO ENFERMEDADES TN.xlsx — 0.01 MB `Archivos Canvas`
- 31 - Consignas TP ET.docx — 0.02 MB `Archivos Canvas`
- 32-DESINFECCIÓN  2026.pptx — 5.64 MB `Archivos Canvas`
- 33-GUIA DE PROCEDIMIENTOS Y METODOS DE ESTERILIZACIONpdf.pdf — 0.35 MB `Archivos Canvas`
- 34-Diseño informes de los trabajos prácticos de Higiene.docx — 0.02 MB `Archivos Canvas`
- 35-Medios y Reactivos.pdf — 0.94 MB `Archivos Canvas`
- 36-Controles MP PTnoE Gus_1.pdf — 5.62 MB `Archivos Canvas`
- 37-introduccion al control higienico 2026.pdf — 0.26 MB `Archivos Canvas`
- 38-API-20E-FT.pdf — 0.48 MB `Archivos Canvas`
- 39-CAP 90 FA.pdf — 0.21 MB `Archivos Canvas`
- 40-aviso_270610.pdf — 0.21 MB `Archivos Canvas`
- 9.1-ENFERMEDADES TRANSMISIBLES GENERALIDADES vero.ppt — 3.43 MB `Archivos Canvas`
- AGUA 2026.pptx — 17.03 MB **[+10MB]** `Archivos Canvas`
- AGUA-MUESTREO COLOR TURBIDEZ.pdf — 0.20 MB `Archivos Canvas`
- API 20 NE    GUIA DE USO.pdf — 0.35 MB `Archivos Canvas`
- API 20E  GUIA DE USO.pdf — 0.75 MB `Archivos Canvas`
- API Marchas para eleccion de galeria. P. Sibikowski..pdf — 3.99 MB `Archivos Canvas`
- API RapiD 20 E  GUIA DE USO.pdf — 0.68 MB `Archivos Canvas`
- Alerta epidemiológica_ brote relacionado a Fentanilo contaminado.pdf — 0.13 MB `Archivos Canvas`
- Analisis_microbiologico_de_los_alimentos_vol_II.pdf — 9.51 MB `Archivos Canvas`
- Anquilostomiasis & GG_Combine.pdf — 5.81 MB `Archivos Canvas`
- BOTULISMO Y S.AEREUS.pdf — 0.76 MB `Archivos Canvas`
- CONTROL MICROBIOLOGICO DE AMBIENTES, SUPERFICIES, PERSONAL.ppt — 2.10 MB `Archivos Canvas`
- CONTROLES HIGIENICOS 2026.ppt — 2.43 MB `Archivos Canvas`
- CONTROLES HIGIENICOS P1 gus 2.pdf — 0.85 MB `Archivos Canvas`
- CONTROLES HIGIENICOS P2 gus 1.pdf — 1.27 MB `Archivos Canvas`
- Cap 80 FA. Conservantes - Test Eficacia Antimicrobiana.pdf — 2.61 MB `Archivos Canvas`
- Cap. 80 CONSERVANTES - Farmacopea Argentia.pdf — 3.19 MB `Archivos Canvas`
- Cap. 90 Farmacopea Argentina.pdf — 5.08 MB `Archivos Canvas`
- Control higienico de ambientes gus 2.pdf — 0.72 MB `Archivos Canvas`
- DENGUE Y CHAGAS.pdf — 1.16 MB `Archivos Canvas`
- Desinfectantes Gus 3.pdf — 2.39 MB `Archivos Canvas`
- Disenteria, Legionelosis, Leptospirosis - Grupo 2.pdf — 17.51 MB **[+10MB]** `Archivos Canvas`
- Disp. 7667-2010 ANMAT.pdf — 3.36 MB `Archivos Canvas`
- Disp. ANMAT 4159  16.6.23 BPF  ANEXO.pdf — 4.04 MB `Archivos Canvas`
- Disp. ANMAT 4159  16.6.23 BPF.pdf — 0.18 MB `Archivos Canvas`
- Disp. ANMAT 6967  31.8.22 Control microbiológico Anexos y M.Objetables.pdf — 8.90 MB `Archivos Canvas`
- Disp. ANMAT 6967-2022.pdf — 6.95 MB `Archivos Canvas`
- Dispo ANMAT _7667-10  CH.pdf — 0.23 MB `Archivos Canvas`
- Disposición 3602.2018 ANMAT anexo1.pdf — 1.14 MB `Archivos Canvas`
- Disposición 3602.2018 ANMAT anexo9.pdf — 0.87 MB `Archivos Canvas`
- ENFERMEDADES TRANSMISIBLES GENERALIDADES gus 4.pdf — 1.86 MB `Archivos Canvas`
- ESQUEMA DE TRABAJO TP AGUA  sin fluoruros.docx — 0.28 MB `Archivos Canvas`
- Enfermedades Transmisibles TBC.pdf — 0.14 MB `Archivos Canvas`
- Enfermedades_Infecciosas_Bcereus_EIEC.pdf — 0.62 MB `Archivos Canvas`
- Esquemas Metodologias Aplicada a Controles Microbiologicos PT Farmaceutico.pdf — 2.50 MB `Archivos Canvas`
- Esquemas Metodologias Aplicada a Controles Microbiológicos NO esteriles 20255.pdf — 2.79 MB `Archivos Canvas`
- Esquemas Metodologias Aplicada a Controles Microbiológicos.pdf — 2.78 MB `Archivos Canvas`
- Estrongiloidiasis y Tetanos.pdf — 135.57 MB **[+10MB]** `Archivos Canvas`
- Farmacopea Argentina - 90..pdf — 5.08 MB `Archivos Canvas`
- Farmacopea Argentina - 90.pdf — 10.36 MB **[+10MB]** `Archivos Canvas`
- Farmacopea Argentina Agua cap 88.pdf — 0.44 MB `Archivos Canvas`
- Farmacopea Argentina Analisis Microbiologico de Aguas. cap.88 No imprimir solo info.pdf — 0.43 MB `Archivos Canvas`
- Grupo 1 Fiebre Tifoidea y Cólera.pdf — 1.75 MB `Archivos Canvas`
- HANTAVIRUS Y COVID.pdf — 0.42 MB `Archivos Canvas`
- HEP A Y POLIO.pdf — 1.91 MB `Archivos Canvas`
- HIV-SIDA-HepB - Baño-Egui-Udrizar.cleaned.pdf — 0.90 MB `Archivos Canvas`
- HYS Muestreo resumen 1.pdf — 0.18 MB `Archivos Canvas`
- HYS TP CONTROL HIGIÉNICO DEL AMBIENTE DE TRABAJO, SUPERFICIES Y PERSONALl.pdf — 0.11 MB `Archivos Canvas`
- HYS TP CONTROLES HIGIENICOS Resumen protocolos controles higienicos alimentos .pdf — 0.18 MB `Archivos Canvas`
- HYS TP CONTROLES HIGIENICOS Resumen protocolos controles higienicos mat primas cosm medi .pdf — 0.11 MB `Archivos Canvas`
- HYS TP CONTROLES HIGIENICOS especificaciones alimentos.pdf — 0.06 MB `Archivos Canvas`
- HyS TP AGUA S medi fluroruro .pdf — 0.59 MB `Archivos Canvas`
- HyS TP DESINFECTANTES.pdf — 0.40 MB `Archivos Canvas`
- IF-2023-92046933-APN-DFYGR%ANMAT Inv. Microorganismos Objetables 2023.pdf — 0.08 MB `Archivos Canvas`
- IF-2023-92046952-APN-DFYGR%ANMAT control microbiológico de especialidades medicinales con aplicación sobre escaras, 2023.pdf — 0.08 MB `Archivos Canvas`
- MEDIOS DE CULTIVOS 2022.pdf — 1.42 MB `Archivos Canvas`
- MEDIOS DE CULTIVOS apunte comp 2.pdf — 1.78 MB `Archivos Canvas`
- MEDIOS DE CULTIVOS parte 1 2023.pdf — 0.94 MB `Archivos Canvas`
- MEDIOS DE CULTIVOS parte 2. 2023.pdf — 1.53 MB `Archivos Canvas`
- MEDIOS DE CULTIVOS parte 3 2023.pdf — 1.68 MB `Archivos Canvas`
- Medios y Reactivos 2da Parte.pdf — 0.54 MB `Archivos Canvas`
- Monitoreo Ambiental.pdf — 4.54 MB `Archivos Canvas`
- NMP Tabla 1.pdf — 0.06 MB `Archivos Canvas`
- NMP Tabla 2.pdf — 0.10 MB `Archivos Canvas`
- NORMA Oficial Mexicana.pdf — 0.89 MB `Archivos Canvas`
- Presentacion Paludismo-Malaria Higiene y Saneamiento UK.pdf — 0.51 MB `Archivos Canvas`
- Presentación TRIQUINOSIS-HIDATIDOSIS.pdf — 1.74 MB `Archivos Canvas`
- R2A -  A New Medium for the Enumeration and Subculture of Bacteria..pdf — 1.32 MB `Archivos Canvas`
- RESOLUCIÓN 22-2021.pdf — 0.10 MB `Archivos Canvas`
- Residuos peligrosos gus 5.pdf — 4.81 MB `Archivos Canvas`
- TOXOPLASMOSIS Y  BRUCELOSIS - Grupo 7.pdf — 1.52 MB `Archivos Canvas`
- TP AGUA2026.pdf — 0.31 MB `Archivos Canvas`
- Test Coagulasa - Investigacion de Staphylococcus aureus.pdf — 3.17 MB `Archivos Canvas`
- Test de esterilidad. pdf.pdf — 1.67 MB `Archivos Canvas`
- Tp clostridium grupo 6.pdf — 2.47 MB `Archivos Canvas`
- USP. Aguas Microbiologia. No imprimir solo info..pdf — 0.79 MB `Archivos Canvas`
- Verificaciones Microbiologicas 2022.pdf — 2.12 MB `Archivos Canvas`
- analisis_microbiologico_de_los_alimentos_vol_i.pdf — 1.14 MB `Archivos Canvas`
- analisis_microbiologico_de_los_alimentos_vol_iii.pdf — 1.89 MB `Archivos Canvas`
- anmat_caa_capitulo_xii_aguas_actualiz_2021-08.pdf — 0.89 MB `Archivos Canvas`
- apunte API 20 E.pdf — 0.53 MB `Archivos Canvas`
- enfermedades transmisibles por  agua.pdf — 1.16 MB `Archivos Canvas`
- enfermedades transmisibles por  alimentos.pdf — 2.53 MB `Archivos Canvas`
- enfermedades transmisibles por  suelo.pdf — 1.01 MB `Archivos Canvas`
- enfermedades transmisibles por  vectores.pdf — 2.16 MB `Archivos Canvas`
- enfermedades transmision directa.pdf — 1.36 MB `Archivos Canvas`
- guia_de_interpretacion_resultados_microbiologicos.pdf — 0.10 MB `Archivos Canvas`
- sífilis y clamidia presentación .pdf — 3.96 MB `Archivos Canvas`
- 2ParcialHyS.pdf — 6.41 MB `Otros`
- Choice 1° Parcial Resuelto (2).docx — 0.03 MB `Otros`
- Enfermedades.xlsx — 0.02 MB `Otros`
- FINAL DE HIGIENE Y SANEAMIENTO PARA JUNIO 2017.pdf — 0.47 MB `Otros`
- Gmail - Enfermedades.pdf — 0.23 MB `Otros`
- Higiene y Saneamiento trabajo practico N3.docx — 0.64 MB `Otros`
- HyS Monografia  Pérez Adorno.docx — 0.16 MB `Otros`
- Loli Monografia Higiene.docx — 0.83 MB `Otros`
- PARCIAL 1 HYS.docx — 0.22 MB `Otros`
- PELAEZ 1P - HIGIENE Y SANEAMIENTO (1).pdf — 1.34 MB `Otros`
- Parcial higiene.docx — 0.03 MB `Otros`
- Parcial.pdf — 0.09 MB `Otros`
- Parciales 2005.doc — 1.20 MB `Otros`
- ParcialesHyS.pdf — 2.42 MB `Otros`
- Preguntas_higiene.docx — 0.02 MB `Otros`
- RESUMEN PARA EL 2 PARCIAL 2017.pdf — 0.51 MB `Otros`
- RESUMEN TEORIA PARA FINAL.pdf — 0.35 MB `Otros`
- Resumen 2p HyS.pdf — 1.71 MB `Otros`
- Resumen HyS 2do parcial (2).pdf — 0.76 MB `Otros`
- TAGLIANI -Monografia Higiene y Saneamiento.docx — 0.31 MB `Otros`
- TP 2 Desinfectantes.doc — 0.10 MB `Otros`
- TP NRO 2 - DESINFECTANTES.doc — 0.06 MB `Otros`
- higiene 001.jpg.jpeg — 0.27 MB `Otros`
- higiene 005.jpg.jpeg — 0.38 MB `Otros`
- higiene 008.jpg.jpeg — 0.66 MB `Otros`
- higiene 009.jpg.jpeg — 0.59 MB `Otros`
- higiene 010.jpg.jpeg — 0.49 MB `Otros`
- higiene 011.jpg.jpeg — 0.35 MB `Otros`
- higiene 012.jpg.jpeg — 0.55 MB `Otros`
- higiene 013.jpg.jpeg — 0.29 MB `Otros`
- resumen del resumen para el 1 parcial.pdf — 0.24 MB `Otros`
- thumbnail_IMG_3639.jpg.jpeg — 0.34 MB `Otros`
- thumbnail_IMG_3640.jpg.jpeg — 0.30 MB `Otros`
- thumbnail_IMG_3641.jpg.jpeg — 0.23 MB `Otros`
- thumbnail_IMG_3888.jpg.jpeg — 0.33 MB `Otros`
- thumbnail_IMG_3890.jpg.jpeg — 0.38 MB `Otros`
- thumbnail_IMG_3891.jpg.jpeg — 0.31 MB `Otros`
- thumbnail_IMG_3892.jpg.jpeg — 0.19 MB `Otros`

### 16.Biologia Molecular — 115 archivos, 909 MB (4 sobre el límite, 8 imágenes sueltas)

- Biología Molecular de la Célula - Alberts.pdf — 310.18 MB **[+10MB]**
- Examen final 2022- 2023.docx — 0.83 MB
- Lodish Harvey - Biologia Celular Y Molecular (5ed).PDF — 149.79 MB **[+10MB]**
- Preguntas BCM.docx — 0.02 MB
- lodish-molecular-cell-biology-7th.pdf — 375.40 MB **[+10MB]**
- 1-2023 Guia de Seminario  BM Repaso celula.doc — 1.05 MB `Guias`
- 10-2023 Guia de Seminario  BM Tecnicas de biologia molecular.doc — 0.19 MB `Guias`
- 11-2023 Guia de Seminario  BM Comunicacion celular.doc — 0.20 MB `Guias`
- 12-2023 Guia de Seminario  BM Ciclo celular.doc — 0.24 MB `Guias`
- 2-2023 Guia de Seminario  BM Proteinas.doc — 0.50 MB `Guias`
- 3-2023 Guia de Seminario  BM Acidos nucleicos.doc — 0.15 MB `Guias`
- 4-2023 Guia de Seminario  BM Nucleo.doc — 0.52 MB `Guias`
- 5-2023 Guia de Seminario  BM Replicación reparación del ADN.doc — 0.07 MB `Guias`
- 6-2023 Guia de Seminario  BM  Regulación de la expresión génica.doc — 0.10 MB `Guias`
- 7-2023 Guia de Seminario  BM Traduccion e  integracion con expresion genetica.doc — 0.21 MB `Guias`
- 9-2023 Guia de Seminario  BM Distribucion celular de proteinas.doc — 0.25 MB `Guias`
- Guia de TP 2023 Ext ADN.docx — 0.25 MB `Guias`
- El Núcleo y el Nucléolo.doc — 0.42 MB `Molecular yeyati`
- Guia de Seminario  14 Técnicas de Biología Molecular .docx — 0.11 MB `Molecular yeyati`
- Guias BIOLOGIA MOLECULAR SEGUNDA PARTE.pdf — 2.41 MB `Molecular yeyati`
- Guias molecular  primera parte.pdf — 2.03 MB `Molecular yeyati`
- Las proteínas.docx — 0.12 MB `Molecular yeyati`
- NATURALEZA MOLECULAR DEL GEN Y DEL GENOMA- parte 7.docx — 1.27 MB `Molecular yeyati`
- Replicación.doc — 0.50 MB `Molecular yeyati`
- Resumen 2019.pdf — 0.19 MB `Molecular yeyati`
- Resumen de molecular.pdf — 2.96 MB `Molecular yeyati`
- ResumenTest (1).pdf — 0.66 MB `Molecular yeyati`
- TPS BIOLOGIA MOLECULAR SEGUNDA PARTE.pdf — 2.27 MB `Molecular yeyati`
- Tecnicas BMyC vefrsión EY (1).ppt — 13.33 MB **[+10MB]** `Molecular yeyati`
- Transcripción y Regulación de la expresión génica.docx — 0.45 MB `Molecular yeyati`
- examen biolog. molecular.docx — 0.01 MB `Molecular yeyati`
- solo Preguntas  parcial- final molecular 2020.doc — 2.04 MB `Molecular yeyati`
- tp n1 biologia molecular.docx — 1.15 MB `Molecular yeyati`
- videoas de la clase.docx — 0.01 MB `Molecular yeyati`
- Ácidos Nucleicos.docx — 0.73 MB `Molecular yeyati`
- Biología Molecular.jpg — 0.08 MB `Molecular yeyati / fotos`
- replicacion.jpg — 0.10 MB `Molecular yeyati / fotos`
- traducción.jpg — 0.07 MB `Molecular yeyati / fotos`
- transcripción.jpg — 0.08 MB `Molecular yeyati / fotos`
- 1 TT_ BIOLOGIA MOLECULAR (04242) 22252 VIERNES TARDE SARMIENTO (1).docx — 0.16 MB `Parciales`
- 1 parcial TN.docx — 0.17 MB `Parciales`
- Biología Celular Final CBC (1).doc — 0.15 MB `Parciales`
- Evaluacion 1 TM_ BIOLOGIA MOLECULAR (04242) 22202 MIERCOLES MAÑANA SARMIENTO.docx — 0.16 MB `Parciales`
- Evaluación 2 TT BIOLOGIA MOLECULAR (04242) 22252 VIERNES TARDE SARMIENTO.docx — 0.24 MB `Parciales`
- Final Libre_ FINAL BIOLOGIA MOLECULAR (MIE 08_30 SARMIENTO).docx — 0.16 MB `Parciales`
- Trabajo Práctico_ Densimetría.docx — 0.29 MB `Parciales`
- solo Preguntas  parcial molecular 2020.docx — 0.39 MB `Parciales`
- 1511solo Preguntas  parcial- final molecular 2020_copia.pdf — 0.93 MB `WP`
- 2do Parcial Biología M.pdf — 0.48 MB `WP`
- APUNTES CLASE IX - EXPRESIÓN GÉNICA P2 de 22-10-2021 (1).pdf — 2.76 MB `WP`
- APUNTES CLASE X - TÉCNICAS DE ESTUDIO de 29-10-2021.pdf — 4.05 MB `WP`
- APUNTES CLASE XI - SORTING de PROTEÍNAS de 05-11-2021.pdf — 1.42 MB `WP`
- GUÍA DE SEMINARIO 10 - DISTRIBUCIÓN CELULAR DE PROTEÍNAS (1).pdf — 0.33 MB `WP`
- GUÍA DE SEMINARIO 11 - COMUNICACIÓN CELULAR 11.pdf — 0.30 MB `WP`
- Guia de Seminario 7 Transcripción Resuelto (1).docx — 0.10 MB `WP`
- Guia de Seminario 8 Modif post transc y Regulación de la expresión genética resuelto (1).docx — 0.02 MB `WP`
- Seminario 12.pdf — 1.36 MB `WP`
- solo Preguntas  parcial molecular 2020(1).pdf — 0.70 MB `WP`
- 1 TT_ BIOLOGIA MOLECULAR (04242) 22252 VIERNES TARDE SARMIENTO (1).docx — 0.16 MB `WP / Parciales`
- 1 TT_ BIOLOGIA MOLECULAR (04242) 22252 VIERNES TARDE SARMIENTO (1).pdf — 0.28 MB `WP / Parciales`
- 1 TT_ BIOLOGIA MOLECULAR (04242) 22252 VIERNES TARDE SARMIENTO.pdf — 0.22 MB `WP / Parciales`
- 1 parcial TN.docx — 0.17 MB `WP / Parciales`
- 1 parcial TN.pdf — 0.51 MB `WP / Parciales`
- 1er Parcial Biologia Molecular_ BIOLOGIA MOLECULAR (04242) 22282-FUS VIERNES NOCHE SARMIENTO (1).pdf — 0.52 MB `WP / Parciales`
- 1er Parcial Biologia Molecular_ BIOLOGIA MOLECULAR (04242) 22282-FUS VIERNES NOCHE SARMIENTO (2).pdf — 0.51 MB `WP / Parciales`
- 1er Parcial Biologia Molecular_ BIOLOGIA MOLECULAR (04242) 22282-FUS VIERNES NOCHE SARMIENTO (3).pdf — 0.51 MB `WP / Parciales`
- 1er Parcial Biologia Molecular_ BIOLOGIA MOLECULAR (04242) 22282-FUS VIERNES NOCHE SARMIENTO.pdf — 0.28 MB `WP / Parciales`
- 2do Parcial Biología Molecular_ BIOLOGIA MOLECULAR (04242) 22282-FUS VIERNES NOCHE SARMIENTO (1).pdf — 0.20 MB `WP / Parciales`
- 2do Parcial Biología Molecular_ BIOLOGIA MOLECULAR (04242) 22282-FUS VIERNES NOCHE SARMIENTO (2).pdf — 0.19 MB `WP / Parciales`
- 2do Parcial Biología Molecular_ BIOLOGIA MOLECULAR (04242) 22282-FUS VIERNES NOCHE SARMIENTO (3).pdf — 0.48 MB `WP / Parciales`
- 2do Parcial Biología Molecular_ BIOLOGIA MOLECULAR (04242) 22282-FUS VIERNES NOCHE SARMIENTO (4).pdf — 0.49 MB `WP / Parciales`
- 2do Parcial Biología Molecular_ BIOLOGIA MOLECULAR (04242) 22282-FUS VIERNES NOCHE SARMIENTO (5).pdf — 0.48 MB `WP / Parciales`
- 2do Parcial Biología Molecular_ BIOLOGIA MOLECULAR (04242) 22282-FUS VIERNES NOCHE SARMIENTO.pdf — 0.21 MB `WP / Parciales`
- 2do Parcial Biología Molecular_ VG.pdf — 0.08 MB `WP / Parciales`
- 2doParcialBioMolec.pdf — 0.49 MB `WP / Parciales`
- BiologiaMolecularPreguntasParcial.pdf — 0.54 MB `WP / Parciales`
- Biología Celular Final CBC (1).docx — 0.79 MB `WP / Parciales`
- Evaluacion 1 TM_ BIOLOGIA MOLECULAR (04242) 22202 MIERCOLES MAÑANA SARMIENTO.docx — 0.16 MB `WP / Parciales`
- Evaluacion 1 TM_ BIOLOGIA MOLECULAR (04242) 22202 MIERCOLES MAÑANA SARMIENTO.pdf — 0.27 MB `WP / Parciales`
- Evaluación 2 TT BIOLOGIA MOLECULAR (04242) 22252 VIERNES TARDE SARMIENTO.docx — 0.24 MB `WP / Parciales`
- Evaluación 2 TT BIOLOGIA MOLECULAR (04242) 22252 VIERNES TARDE SARMIENTO.pdf — 0.16 MB `WP / Parciales`
- Final Libre_ FINAL BIOLOGIA MOLECULAR (MIE 08_30 SARMIENTO).docx — 0.16 MB `WP / Parciales`
- Final Libre_ FINAL BIOLOGIA MOLECULAR (MIE 08_30 SARMIENTO).pdf — 0.10 MB `WP / Parciales`
- Trabajo Práctico_ Densimetría.docx — 0.29 MB `WP / Parciales`
- solo Preguntas  parcial molecular 2020.docx — 0.39 MB `WP / Parciales`
- solo Preguntas  parcial molecular 2020.pdf — 1.13 MB `WP / Parciales`
- Imagen de WhatsApp 2023-11-17 a las 12.29.48_4f5c8e5e.jpg — 0.08 MB `WP / Parciales / gust`
- Imagen de WhatsApp 2023-11-17 a las 12.29.49_7755226a.jpg — 0.12 MB `WP / Parciales / gust`
- Imagen de WhatsApp 2023-11-17 a las 12.29.49_7ad68a2a.jpg — 0.09 MB `WP / Parciales / gust`
- Imagen de WhatsApp 2023-11-17 a las 12.29.50_e9964feb.jpg — 0.04 MB `WP / Parciales / gust`
- Guia de Seminario  BMyC 2017_P1-1.docx — 0.57 MB `WP / Resueltos`
- Guia de Seminario  BMyC 2017_P1-1.pdf — 1.01 MB `WP / Resueltos`
- Guia de Seminario  BMyC 2017_P2-1.pdf — 0.76 MB `WP / Resueltos`
- Guia de Seminario 1 Repaso célula.docx — 0.79 MB `WP / Resueltos`
- Guia de Seminario 10 - Distribucion celular de proteinas.docx — 0.14 MB `WP / Resueltos`
- Guia de Seminario 2 Proteinas.docx — 0.25 MB `WP / Resueltos`
- Guia de Seminario 4 Nucleo, Cromosomas y citogenética.pdf — 0.26 MB `WP / Resueltos`
- Guia de Seminario 7 Transcripcion.pdf — 0.60 MB `WP / Resueltos`
- Guia de Seminario 9 - Traduccion.pdf — 0.45 MB `WP / Resueltos`
- Resuelto Célula 2.pdf — 0.58 MB `WP / Resueltos`
- Resuelto Célula 3.docx — 0.95 MB `WP / Resueltos`
- Resuelto Célula.docx — 0.43 MB `WP / Resueltos`
- Resuelto Nucleo 3.docx — 3.27 MB `WP / Resueltos`
- Resuelto Nucleo.docx — 0.30 MB `WP / Resueltos`
- Resuelto Proteínas.docx — 0.27 MB `WP / Resueltos`
- Resuelto Replicación ADN-1.docx — 0.08 MB `WP / Resueltos`
- Resuelto Replicación ADN.docx — 0.07 MB `WP / Resueltos`
- Resuelto Transcripción 2.docx — 0.08 MB `WP / Resueltos`
- Resuelto Transcripción.docx — 0.02 MB `WP / Resueltos`
- Resuelto Ácidos Nucleicos 2.pdf — 1.26 MB `WP / Resueltos`
- Resuelto Ácidos Nucleicos 3.docx — 0.44 MB `WP / Resueltos`
- Resuelto Ácidos Nucleicos.docx — 0.10 MB `WP / Resueltos`
- seminario 8.pdf — 0.25 MB `WP / Resueltos`
- tp 7 biologia.pdf — 0.35 MB `WP / Resueltos`
- tp12.docx — 0.14 MB `WP / Resueltos`

### 17.Fisicoquimica — 63 archivos, 96 MB (1 sobre el límite, 14 imágenes sueltas)

- Carpeta Fisicoquimica-Teorico-Practico-Completa-2019.pdf · versión 1-1.pdf — 37.39 MB **[+10MB]**
- FISICOQUIMICA_230727_134105.pdf — 1.08 MB
- FQ Guía problemas y TP´s Rev_2015.pdf — 0.51 MB
- INTEGRADOR FISICOQUIMICA_230728_214923.pdf — 1.95 MB
- INTEGRADOR FISICOQUIMICA_230729_062431.pdf — 2.15 MB
- Integrador+FQ 1.pdf — 0.45 MB
- MARITE+SAN+MARTIN+FQ+parcial+2(1).pdf — 4.86 MB
- Marit%C3%A8+San+Martin+parcial+1.pdf — 3.26 MB
- Ejercicios Práctica P1.pdf — 0.54 MB `1 Parcial`
- Mi parcial 1.jpg — 0.11 MB `1 Parcial`
- Mi parcial 2.jpg — 0.06 MB `1 Parcial`
- Mi parcial 3.jpg — 0.09 MB `1 Parcial`
- Mi parcial 4.jpg — 0.08 MB `1 Parcial`
- Mi parcial 5.jpg — 0.07 MB `1 Parcial`
- Respuestas parcial 1 FQ SAB 2023.pdf — 0.98 MB `1 Parcial`
- Solución ejercicios práctica P1.pdf — 2.33 MB `1 Parcial`
- Tema+2+Parcial+1+FQ.pdf — 0.57 MB `1 Parcial`
- 1 Primera ley TD.pdf — 1.71 MB `1 Parcial / 1 Termodinamica`
- 1-1-1 Clase 1 Primera Ley de la Termodinámica.pdf — 1.58 MB `1 Parcial / 1 Termodinamica`
- 1-1-2 Serie IA ejercicio 1-1.pdf — 1.20 MB `1 Parcial / 1 Termodinamica`
- 1-1-3 Serie IA Ejercicio 2.pdf — 0.63 MB `1 Parcial / 1 Termodinamica`
- 1-1-4 Serie IA Ejercicio 3.pdf — 1.08 MB `1 Parcial / 1 Termodinamica`
- 1-1-5 Serie IA Ejercicio 4.pdf — 0.91 MB `1 Parcial / 1 Termodinamica`
- 1-1-6 Serie IA Ejercicio 5 Trabajo de clase.pdf — 0.84 MB `1 Parcial / 1 Termodinamica`
- 1-1-7 Serie IA Ejercicio 5  Respuestas.pdf — 0.65 MB `1 Parcial / 1 Termodinamica`
- 1-1-8 Serie IA Ejercicio 6.pdf — 1.16 MB `1 Parcial / 1 Termodinamica`
- Serie IA ejercicio 2.pdf — 0.44 MB `1 Parcial / 1 Termodinamica`
- Serie IA ejercicio 4.pdf — 0.35 MB `1 Parcial / 1 Termodinamica`
- Serie IA ejercicio 5.pdf — 0.48 MB `1 Parcial / 1 Termodinamica`
- Serie IA ejercicio 6.pdf — 1.16 MB `1 Parcial / 1 Termodinamica`
- 1-2-1 Clase 2 Entalpía y Termoquímica.pdf — 1.76 MB `1 Parcial / 2 Termoquimica`
- 1-2-2 Ejercicios resueltos serie IB Termoquímica.pdf — 0.42 MB `1 Parcial / 2 Termoquimica`
- 1-3-1 Clase 3 ENTROPÍA II y III Ley de la TD.pdf — 2.20 MB `1 Parcial / 3  Entropia`
- 1-3-2 SERIE II ejercicios 1 al 5.pdf — 0.99 MB `1 Parcial / 3  Entropia`
- 1-3-3 Serie II Ejercicio 7.pdf — 1.50 MB `1 Parcial / 3  Entropia`
- 1-4-1 Clase 4 parte 1 Energía Libre.pdf — 1.41 MB `1 Parcial / 4 Energia Libre`
- 1-4-2 Serie III B Energía Libre.pdf — 0.86 MB `1 Parcial / 4 Energia Libre`
- 1-4-3 Clase 4 parte 2 potencial químico.pdf — 1.00 MB `1 Parcial / 4 Energia Libre`
- 1-4-4 SERIE IIIC.pdf — 1.19 MB `1 Parcial / 4 Energia Libre`
- 1-4-5 Clase 4 parte 3 Equilibrio de fases.pdf — 3.07 MB `1 Parcial / 4 Energia Libre`
- Ley Henry y Raoult Ejercicio 5.pdf — 0.17 MB `2 Parcial`
- Modelo Parcial 2 FQ.pdf — 0.55 MB `2 Parcial`
- Respuestas FQ Parcial 2.pdf — 0.71 MB `2 Parcial`
- Respuestas modelo 2do parcial FQ.pdf — 0.67 MB `2 Parcial`
- 2-1-1 Mezcla de gases y soluciones idelaes.pdf — 1.22 MB `2 Parcial / 1 Mezclas de gases, Soluciones Ideales y Prop. Coligativas`
- 2-1-2 Serie IVA.pdf — 1.04 MB `2 Parcial / 1 Mezclas de gases, Soluciones Ideales y Prop. Coligativas`
- 2-1-3 Serie IVB.pdf — 1.40 MB `2 Parcial / 1 Mezclas de gases, Soluciones Ideales y Prop. Coligativas`
- 2-1-4 Serie V ejercicio 1.pdf — 0.64 MB `2 Parcial / 1 Mezclas de gases, Soluciones Ideales y Prop. Coligativas`
- 2-1-5 Formulario FQ Serie IV A y B.pdf — 1.01 MB `2 Parcial / 1 Mezclas de gases, Soluciones Ideales y Prop. Coligativas`
- 2-1-6 Serie IVC Propiedades coligativas.pdf — 0.79 MB `2 Parcial / 1 Mezclas de gases, Soluciones Ideales y Prop. Coligativas`
- 2-2-1 Equilibrio Químico.pdf — 1.22 MB `2 Parcial / 2 Equilibrio quimico`
- 2-2-2 Serie VI Equilibrio químico.pdf — 1.02 MB `2 Parcial / 2 Equilibrio quimico`
- 2-3-1 Cinética química.pdf — 0.81 MB `2 Parcial / 3 Cinematica Quimica`
- 2-3-2 Serie VIII Ejerc 5 y 10.pdf — 0.60 MB `2 Parcial / 3 Cinematica Quimica`
- 1.jpg — 0.13 MB `2 Parcial / Clase`
- 2.jpg — 0.10 MB `2 Parcial / Clase`
- 3.jpg — 0.14 MB `2 Parcial / Clase`
- 4.jpg — 0.14 MB `2 Parcial / Clase`
- 5.jpg — 0.07 MB `2 Parcial / Clase`
- 6.jpg — 0.16 MB `2 Parcial / Clase`
- 7.jpg — 0.11 MB `2 Parcial / Clase`
- 8.jpg — 0.15 MB `2 Parcial / Clase`
- 9.jpg — 0.13 MB `2 Parcial / Clase`

### 25.Farmacotecnia I — 31 archivos, 50 MB (2 sobre el límite)

- Cuaderno Tecnia I ..pdf — 11.14 MB **[+10MB]**
- Farmacotecnia I- Primer Parcial.pdf · versión 1.pdf — 3.00 MB
- Farmacotecnia I- Segundo Parcial.pdf · versión 1.pdf — 2.24 MB
- GUIA DE TP.pdf — 10.38 MB **[+10MB]**
- Resumen PRIMERO. TecniaIII.docx — 0.05 MB
- Tecnia 1 - RESUMEN 1.docx — 1.26 MB
- Tecnia 1 - RESUMEN 2DO PARCIAL.docx — 2.04 MB
- 0 Clase inaugural.pdf — 1.39 MB `Clase 1 Definiciones`
- 1 F I Clase 1 Definiciones.pptx — 0.68 MB `Clase 1 Definiciones`
- 2 F I Clase 1 Sistemas farmacéuticos..pdf — 3.91 MB `Clase 1 Definiciones`
- 3 F I Introducción.docx — 0.02 MB `Clase 1 Definiciones`
- Clase 1 Cuestionario.docx — 0.01 MB `Clase 1 Definiciones`
- 12 F I CLASE 10 SUSPENSIONES.pdf — 1.69 MB `Clase 10 Suspensiones`
- CLASE 10 CUESTIONARIO.docx — 0.01 MB `Clase 10 Suspensiones`
- 13 F I CLASE 11 EMULSIONES.pdf — 2.64 MB `Clase 11 Emulsiones`
- CLASE 11 CUESTIONARIO.docx — 0.01 MB `Clase 11 Emulsiones`
- 4 F I CLASE 2 AGUA DE USO FARMACÉUTICO.pdf — 2.51 MB `Clase 2 Agua de uso farmaceutico`
- CLASE 2 CUESTIONARIO.docx — 0.01 MB `Clase 2 Agua de uso farmaceutico`
- 5 CLASE 3 EXCIPIENTES.pdf — 0.87 MB `Clase 3 Exipientes`
- CLASE 3 CUESTIONARIO.docx — 0.01 MB `Clase 3 Exipientes`
- 6 FI CLASE N 4 SOLUCIONES ACUOSAS.ppt — 1.56 MB `Clase 4 Soluciones Acuosas`
- CLASE 4 CUESTIONARIO.docx — 0.01 MB `Clase 4 Soluciones Acuosas`
- 7 FI CLASE 5 SOLUCIONES FARMACÉUTICAS.pdf — 0.86 MB `Clase 5 Soluciones Farmaceuticas`
- CLASE 5 CUESTIONARIO.docx — 0.01 MB `Clase 5 Soluciones Farmaceuticas`
- 8 F I CLASE 6 SOLUCIONES ALCOHOLICAS.pdf — 0.44 MB `Clase 6 Soluciones Alcoholicas`
- CLASE 6 CUESTIONARIO.docx — 0.01 MB `Clase 6 Soluciones Alcoholicas`
- 9 CLASE 7 POCIONES.pdf — 0.74 MB `Clase 7 Pociones`
- 10 F I Clase 8 Sistemas dispersos.pdf — 0.80 MB `Clase 8 Sistemas dispersos`
- Clase 8 Cuestionario.docx — 0.01 MB `Clase 8 Sistemas dispersos`
- 11 F I Clase 9 Reología.pdf — 1.53 MB `Clase 9 Reologia`
- Clase 9 cuestionario.docx — 0.01 MB `Clase 9 Reologia`

### 28.Inmunologia — 27 archivos, 1248 MB (12 sobre el límite, 12 video)

- Autoinmunidad y autotolerancia.mp4 — 27.36 MB **[+10MB]**
- Clase 1 Inmunología verano 2021.mp4 — 119.64 MB **[+10MB]**
- Clase 2 Inmunología Verano 2021.mp4 — 186.12 MB **[+10MB]**
- Clase 3 Inmunología Verano 2021.mp4 — 147.81 MB **[+10MB]**
- Clase 4 Inmunología Verano 2021.mp4 — 120.46 MB **[+10MB]**
- Clase 5 Inmunología Verano 2021.mp4 — 109.73 MB **[+10MB]**
- Clase 6 Inmunología Verano 2021.mp4 — 154.33 MB **[+10MB]**
- Clase 7 Inmunología Verano 2021.mp4 — 163.00 MB **[+10MB]**
- Clase 8 Inmunología Verano 2021.mp4 — 77.39 MB **[+10MB]**
- INMUNOLOGIA REACCIONES HIPERSENSIBILIDAD 2026.mp4 — 45.13 MB **[+10MB]**
- Inmunidad antitumoral.mp4 — 19.78 MB **[+10MB]**
- Inmunodeficiencias y uso de gammaglobulinas.mp4 — 53.89 MB **[+10MB]**
- 1 - 2 - 3 - 4.docx — 0.06 MB `Loli`
- 5 - 6.docx — 0.26 MB `Loli`
- FINAL INMUNO 2020-1.docx — 0.11 MB `Loli`
- FINAL INMUNO 2020-2.docx — 0.11 MB `Loli`
- FOTOS FINAL INMUNO-1.docx — 4.55 MB `Loli`
- INTEGRADOR INMUNO.docx — 0.03 MB `Loli`
- Vacunas-1.pdf — 1.62 MB `Loli`
- Farmacognosia 1er parcial Diego Paz parte 2 (1).pdf — 0.09 MB `Parciales`
- PRIMER EXAMEN.pdf — 2.04 MB `Parciales`
- PRIMER PARCIAL de 16-05-2023 TEMA 1 RESUELTO.docx — 3.99 MB `Parciales`
- Preguntas VerdaderoFalso (1).pdf — 5.57 MB `Parciales`
- otros.pdf — 1.82 MB `Parciales`
- pARCIAL2.docx — 0.54 MB `Parciales`
- parcial .pdf — 2.19 MB `Parciales`
- primer examne de nogsia.docx — 0.09 MB `Parciales`

### 30.Farmacotecnia II — 24 archivos, 157 MB (5 sobre el límite)

- Farmacotecnia 2 (Apuntes) backup.pdf — 25.45 MB **[+10MB]**
- Farmacotecnia 2 (Apuntes).pdf — 61.17 MB **[+10MB]**
- Farmacotecnia 2 (Resumen)..pdf — 10.50 MB **[+10MB]**
- 1. ESTERILIZACION FII CLASE 1.pdf — 15.59 MB **[+10MB]** `Modulo 1`
- 2. F II ESTERILIZACION FA VIII.pdf — 7.54 MB `Modulo 1`
- 3. F II ESTERILIZACION VILA JATO.pdf — 5.31 MB `Modulo 1`
- 4. F II ESTERILIZACIÓN CUESTIONARIO.docx — 0.01 MB `Modulo 1`
- 1. F II SOLUCIONES PARENTERALES.pdf — 1.34 MB `Modulo 2`
- 2. SOLUCIONES PARENTERALES CUESTIONARIO.docx — 0.01 MB `Modulo 2`
- 1. SOLUCIONES PARA MUCOSAS NASAL BUCAL 2020.pdf — 0.34 MB `Modulo 3`
- 2. SOLUCIONES PARA MUCOSAS OCULAR - OTICA F II.pdf — 0.78 MB `Modulo 3`
- 3. F II CUESTIONARIO SOLUCIOES NASALES BUCALES.docx — 0.01 MB `Modulo 3`
- 5. F II SOLUCIONES OCULARES Y OTICAS CUESTIONARIO..docx — 0.01 MB `Modulo 3`
- 6. Soluciones de aplicación tópica.pdf — 1.16 MB `Modulo 3`
- 7. Guía de TP Farmacotecnia II.pdf — 10.11 MB **[+10MB]** `Modulo 3`
- Supositorios y ovulos- F II.pdf — 0.52 MB `Modulo 4`
- 1. FII CLASE 6 POMADAS.pdf — 2.18 MB `Modulo 5`
- 2. Cosmética y Cosmiatrina 2020.pdf — 0.79 MB `Modulo 5`
- 3. FII CLASE 7 COSMETICA.pdf — 0.79 MB `Modulo 5`
- 4. Productos cosméticos 2024.pdf — 1.15 MB `Modulo 5`
- 1. FII PRODUCTOS BIOMEDICOS.pdf — 5.35 MB `Modulo 6`
- 2. Productos medicos-Tecnia 2 (1).pdf — 5.35 MB `Modulo 6`
- 3. Radiofarmacos T II.pdf — 0.96 MB `Modulo 6`
- 4. FII ESTERILIZACIÓN RES 209.pdf — 0.08 MB `Modulo 6`

### 42.Biotecnologia — 23 archivos, 14 MB (10 imágenes sueltas)

- TRABAJO FINAL DE BIOTECNOLOGIA - ARACAMA JAVIER.pdf — 1.20 MB
- PRESENTACION FINAL-ARACAMA JAVIER.pptx — 2.39 MB `2017`
- TRABAJO FINAL DE BIOTECNOLOGIA - ARACAMA JAVIER.docx — 0.14 MB `2017`
- 1.jpg — 0.02 MB `2017 / HONGO`
- 12-573-cShwarz-7644154394_2b64b8f9b7_k.jpg — 0.10 MB `2017 / HONGO`
- 2.jpg — 0.02 MB `2017 / HONGO`
- 3.jpg — 0.02 MB `2017 / HONGO`
- CD4E4FE.tmp — 2.39 MB `2017 / HONGO`
- NUMEROS.jpg — 0.10 MB `2017 / HONGO`
- OTRA OPCION PARA EL HONGO.pdf — 1.31 MB `2017 / HONGO`
- PARA QUE MIRES!.docx — 0.01 MB `2017 / HONGO`
- PRESENTACION-ARACAMA JAVIER.pptx — 2.39 MB `2017 / HONGO`
- PRESENTACION.pptx — 2.39 MB `2017 / HONGO`
- PROYECTO DE BIOREMEDIACION DE SUELOS.docx — 0.02 MB `2017 / HONGO`
- TRABAJO FINAL DE BIOTECNOLOGIA - ARACAMA JAVIER.docx — 0.14 MB `2017 / HONGO`
- TRABAJO-FINAL-DE-BIOTECNOLOGIA.docx — 0.13 MB `2017 / HONGO`
- aplausos.jpg — 0.08 MB `2017 / HONGO`
- aplausos}.jpg — 0.04 MB `2017 / HONGO`
- bibliografia.jpg — 0.06 MB `2017 / HONGO`
- enzimas.gif — 1.16 MB `2017 / HONGO`
- hongo-versicolor-de-trametes-54993326.jpg — 0.12 MB `2017 / HONGO`
- plantas.jpg — 0.07 MB `2017 / HONGO`
- ~$Bioremediacion-gus-Julio.ppt — 0.00 MB `2017 / HONGO`

### 24.Quimica Biologica — 21 archivos, 73 MB (3 sobre el límite)

- Bioenergetica resolucion del problema 18.docx — 0.02 MB
- Compuestos de importancia biológica.ppt — 1.25 MB
- Cuestionario  metabolismo terminal y metabolismo de glucidos - 1er cuatrimestre 2022.docx — 0.04 MB
- Cuestionario 6 - Enzimas.docx — 0.02 MB
- Cuestionario 9  2do  - cuatrimestre.docx — 0.02 MB
- Cuestionario Digestion.docx — 0.01 MB
- Cuestionario de Bioenergetica.docx — 0.02 MB
- Enzimas parte 1.ppt — 1.36 MB
- Enzimas parte 2.ppt — 9.39 MB
- Fotosíntesis.ppt — 2.21 MB
- Glúcidos.ppt — 17.34 MB **[+10MB]**
- Materia Química Biológica 2º cuatrimestre.ppt — 3.24 MB
- Materia Química Biológica definiciones y conceptos 2º cuatrimestre 2023 - copia (2) - copia.ppt — 0.76 MB
- Metabolismo de Lípidos-1.ppt — 0.99 MB
- Metabolismo de polisacáridos.ppt — 0.60 MB
- Metabolismo terminal aerobio resumen del ciclo.ppt — 0.63 MB
- UNIDAD IX HORMONAS.pptx — 14.42 MB **[+10MB]**
- UNIDAD X REGULACION DE GLUCEMIA E INTEGRACION METABOLICA.pptx — 11.08 MB **[+10MB]**
- UNIDAD XI FERMENTACIONES Y MECANISMOS DE DETOXIFICACION.pptx — 4.38 MB
- UNIDAD XI METABOLISMO DE BASES PURICAS Y PIRIMIDINICAS.pptx — 4.56 MB
- bioquimica.ppt — 0.77 MB

### 3.Intro Problematica — 19 archivos, 14 MB

- 00-Trabajo de campo verano 2026.pdf — 0.87 MB
- 3- a - LOS SISTEMAS DE DATACIÓN EN ARQUEOLOGÍA.pdf — 0.40 MB
- 3- b- La datación ByN.pdf — 3.85 MB
- 4- a - Dónde Excavar- Recursos.pdf — 0.43 MB
- 4- b- Prospección arqueológica ByN.pdf — 0.40 MB
- Cronograma TP TC Foros Clases 2026 2da v.pdf — 0.43 MB
- Del sur del río Zambeze en África.pdf — 0.61 MB
- El estudio más completo de una familia neandertal muestra que las que migraban eran las mujeres.pdf — 0.23 MB
- HF Indice.pdf — 0.13 MB
- HF pág 1.pdf — 0.12 MB
- HF pág 10 a 13.pdf — 0.75 MB
- HF pág 14 a 24.pdf — 1.42 MB
- HF pág 2 a 5.pdf — 0.87 MB
- HF pág 25 a 37.pdf — 1.11 MB
- HF pág 6 a 9.pdf — 0.73 MB
- Qué fue el Hombre de Neandertal.pdf — 0.71 MB
- TRABAJO PRÁCTICO Nº 1- v2023.pdf — 0.34 MB
- TRABAJO PRÁCTICO Nº 2- v2023.pdf — 0.35 MB
- X neandertal.pdf — 0.71 MB

### Electiva 2 - RRHH — 17 archivos, 5 MB

- División del trabajo .pdf — 0.54 MB `JAVI`
- EVALUACIÓN 360 .pdf — 0.41 MB `JAVI`
- EVALUACIÓN 360_.docx — 0.01 MB `JAVI`
- Organigrama Horizontal.pdf — 0.50 MB `JAVI`
- PUESTO DE TRABAJO .pdf — 0.37 MB `JAVI`
- Plan de Capacitación y Desarrollo  .pdf — 0.39 MB `JAVI`
- CLASE 2 - DIVISIÓN DEL TRABAJO - DI GREGORIO.pdf — 0.25 MB `JAVI / DI GREGORIO`
- CLASE 8 -PERFIL DE PUESTO.pdf — 0.15 MB `JAVI / DI GREGORIO`
- Clase 1 - El trabajo.pdf — 0.24 MB `JAVI / DI GREGORIO`
- Clase 11 - LA EVALUACIÓN DE DESEMPEÑO 360 GRADOS.docx — 0.01 MB `JAVI / DI GREGORIO`
- Clase 11 - LA EVALUACIÓN DE DESEMPEÑO 360 GRADOS.pdf — 0.19 MB `JAVI / DI GREGORIO`
- Clase 13 PRÁCTICA CAPACITACIÓN Y DESARROLLO.pdf — 0.15 MB `JAVI / DI GREGORIO`
- Clase 3 - Organigrama Horizontal - DI GREGORIO.pdf — 0.31 MB `JAVI / DI GREGORIO`
- EL_TRABAJO_Y_LA_FUNCION_DE_RECURSOS_HUMANOS.pdf — 0.92 MB `JAVI / DI GREGORIO`
- Opinión Organigrama Campus.pdf — 0.64 MB `JAVI / DI GREGORIO`
- Organigrama horizontal.pdf — 0.33 MB `JAVI / DI GREGORIO`
- TP 1 RRHH Video.pdf — 0.01 MB `JAVI / DI GREGORIO`

### 19.Quimica Analitica II — 16 archivos, 148 MB (3 sobre el límite, 2 imágenes sueltas)

- Finales_resueltos_Analitica_II.docx — 0.18 MB
- Guia_Problemas_resuelta_Analitica_II.docx — 0.17 MB
- Parciales1_resueltos_Analitica_II.docx — 0.10 MB
- Parciales2_resueltos_Analitica_II.docx — 0.10 MB
- Teoria_Quimica_Analitica_II.docx — 0.24 MB
- Cromatografia.pdf — 3.35 MB `Archivos Canvas`
- Guia_Problemas_resuelta_Analitica_II.docx — 0.33 MB `Claude`
- Resumen_Teorico_Quimica_Analitica_II.docx — 0.27 MB `Claude`
- Compilado - Finales Molina.pdf — 68.62 MB **[+10MB]** `Finales`
- FINALES ANALITICA resueltos.docx — 0.49 MB `Finales`
- FINALES Resueltos.pdf — 17.84 MB **[+10MB]** `Finales`
- FINALES_2.pdf — 5.64 MB `Finales`
- IMG-20261209-WA0062.jpg — 0.14 MB `Finales`
- IMG-20261209-WA0063.jpg — 0.22 MB `Finales`
- Rejunte Finales.pdf — 49.46 MB **[+10MB]** `Finales`
- FINALES ANALITICA resueltos.docx — 0.66 MB `WP`

### 23.Biofarmacia — 15 archivos, 61 MB (1 sobre el límite)

- Clase_Disposicion_ANMAT_7204-2026_Bioequivalencia.pdf — 0.42 MB
- Comparativa_Disposiciones_ANMAT_7204-2026.pdf — 0.09 MB
- Compendio_Biofarmacia_1er_Parcial.docx — 3.78 MB
- Compendio_Biofarmacia_2do_Parcial.docx — 4.83 MB
- Compendio_Biofarmacia_Final.docx — 2.80 MB
- Problemas_resueltos_farmacocinetica.docx — 0.10 MB
- ByF 2026 Clase 10  Utilización de fármacos en distintos estados.pdf — 0.31 MB `Archivos Canvas`
- 2do parcial TN.docx — 0.15 MB `Juli`
- FInal Dodera 30-11-20.pdf — 2.20 MB `Juli`
- PARCIALS.pdf — 1.13 MB `Juli`
- REJUNTE CHOICE .docx — 0.71 MB `Juli`
- Resumen 2do parcial biofarmacia.pdf — 34.15 MB **[+10MB]** `Juli`
- Resumen Biof2P.docx — 1.55 MB `Juli`
- Segundo BF.docx — 0.09 MB `Juli`
- finales Biofarmacia.pdf — 9.17 MB `Juli`

### 35.Farmacotecnia III — 7 archivos, 32 MB (1 sobre el límite)

- Farmacotecnia 3.docx — 3.25 MB
- RESUMEN 1° PARCIAL TECNIA 3.doc — 0.06 MB
- RESUMEN TECNIA III.pdf — 0.81 MB
- TECNIA 3.pdf — 0.23 MB
- carpeta tecnia 3.pdf — 25.25 MB **[+10MB]**
- resumen 2 parcial.doc — 0.05 MB
- tecnia 2p.pdf — 2.14 MB

### 39.Farmacoeconomia — 7 archivos, 1 MB

- TP N° 3-CURTI..docx — 0.02 MB
- RESUMEN DE FARMACOECONOMIA.pdf — 0.50 MB `2017`
- RESUMEN SEGUNDO PARCIAL 2017.pdf — 0.23 MB `2017`
- SEGUNDO PARCIALES.pdf — 0.13 MB `2017`
- parcial todos 4.doc — 0.05 MB `2017`
- ~$GUNDO PARCIALES.doc — 0.00 MB `2017`
- ~$SUMEN SEGUNDO PARCIAL 2017.doc — 0.00 MB `2017`

### 31.Quimica Medicinal — 4 archivos, 36 MB (1 sobre el límite)

- Cuestionario primer parcial.docx — 0.08 MB
- Cuestionarios.docx — 0.02 MB
- Resumen final_251130_231928.pdf — 28.41 MB **[+10MB]**
- apuntes q medicinal FANDIÑO.pdf — 7.07 MB

### Valoracion — 2 archivos, 13 MB (1 sobre el límite, 1 imágenes sueltas)

- Archivo_002 (1).jpeg — 1.02 MB `2017 / MIO`
- resumen 2do P. valoración.pdf — 11.59 MB **[+10MB]** `Segundo Parcial`

### 32.Farmacologia II — 1 archivos, 0 MB

- Libros de Farmacología II en eLibro (Kennedy) — 0.00 MB

### 33.Gestion — 1 archivos, 29 MB (1 sobre el límite)

- 1er parcial gestión 2025_250527_184832 (1).pdf — 28.76 MB **[+10MB]** `Monografias segundo parcial / Examenes / 1`

### 27.Farmacologia I — 1 archivos, 33 MB (1 sobre el límite)

- Farmacologia.Harvey.5a.pdf — 33.11 MB **[+10MB]**

### 21.Microbiologia General — 1 archivos, 5 MB

- Parciales_.docx — 5.47 MB `SEGUNDO PARCIAL`

### 18.Fisiologia — 1 archivos, 30 MB (1 sobre el límite)

- Sistema Nervioso.docx — 30.26 MB **[+10MB]** `1ER PARCIAL / SISTEMA NERVIOSO`

### 12.Histologia — 1 archivos, 38 MB (1 sobre el límite)

- SISTEMA REPRODUCTOR_.docx — 37.97 MB **[+10MB]** `Segundo parcial`

### 8.Anatomia — 1 archivos, 39 MB (1 sobre el límite)

- Sistema Cardiaco.docx — 38.63 MB **[+10MB]**

### Electiva I — 1 archivos, 0 MB

- Segundo Parcial domiciliario 2022 - Tema 2.docx — 0.12 MB

### 36.Calidad — 1 archivos, 0 MB

- PREGUNTAS DE PRIMEROS PARCIALES.pdf — 0.22 MB `Clases`

### 41.Toxicologia — 1 archivos, 0 MB

- COCAINA .doc — 0.04 MB


## Soluciones posibles para cada bloqueo

1. **Las cuatro carpetas compartidas**: «Añadir acceso directo a Mi unidad». Es un clic por carpeta y las deja legibles desde el disco.
2. **Videos de Inmunología**: correr `py -3.12 "$HOME\Downloads\transcribir.py"`. Si va lento, cambiar el modelo a `small` en la línea `MODELO =`.
3. **Audios de Farmacognosia**: mismo script, pasándole la carpeta: `py -3.12 "$HOME\Downloads\transcribir.py" "C:\Users\matia\Mi unidad\Facu\Materias\26.Farmacognocia\Otros"`.
4. **Manuscritos ilegibles**: si existe una versión digital o pasada en limpio de esos apuntes (de otro compañero, o en otro formato), es la única salida. Si no, se dan por perdidos: las materias ya tienen cubiertos esos temas con otras fuentes.
5. **Farmacología II y Biotecnología**: cargarlas de a partes chicas, dejando afuera los temas puntuales que disparen el freno.

## Materias más flacas, por si querés priorizar

| Materia | Preguntas | Temas | Estado |
|---|---|---|---|
| Electiva I | 20 | 4 | Carpeta agotada |
| Electiva II · RRHH | 34 | 7 | Carpeta agotada |
| Farmacotecnia III | 38 | 10 | Lo que falta es manuscrito ilegible |
| Homeopatía | 53 | 9 | Sin revisar desde el disco |
| Introducción a la Problemática Farmacéutica | 66 | 13 | Sin revisar desde el disco |
| Valoración | 67 | 11 | Manuscrito ilegible pendiente |
| Farmacoeconomía | 70 | 9 | Carpeta agotada |
| Fisicoquímica | 73 | 7 | La carpeta grande es manuscrito ilegible |
| Farmacotecnia II | 79 | 10 | Apuntes y resumen grandes, manuscritos ilegibles |
| Atención Primaria de la Salud | 86 | 8 | Sin revisar desde el disco |
| Química Medicinal | 98 | 14 | Ampliada en v36 |
| Inmunología | 155 | 13 | Ampliada en v36; faltan los videos |
