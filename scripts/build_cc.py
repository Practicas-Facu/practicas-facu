import json,re
t=open('/home/claude/fq/cc_preg.txt').read().replace('\r','')
t=re.sub(r'(?m)^\s*PREGUNTAS DE PRIMEROS PARCIALES[^\n]*$','',t)
# unir lineas cortadas
t=re.sub(r'(?<=[a-záéíóúñ])-\n\s*','',t)
t=re.sub(r'\n(?!\s*(?:\d{1,3}[\.\)]\s|[a-h]-\s|Parcial|PARCIAL))(?=\s*\S)',' ',t)
secs=re.split(r'(?m)^\s*(Parcial\s*\d{4}[^\n]*|PARCIAL\s*\d{4}[^\n]*)\s*$',t)
blocks=[('General',secs[0])]+[(secs[i].strip(),secs[i+1]) for i in range(1,len(secs)-1,2)]
VF=re.compile(r'\b(VERDADERO|Verdadero|verdadero|Veradero|VERDADERA|Verdadera|FALSO|Falso|falso|FALSA|Falsa)\b')
items=[]
for tema,body in blocks:
    units=[]
    for m in re.finditer(r'(?m)^\s*(?:\d{1,3}[\.\)]|[a-h]-)\s*(.+?)(?=\n\s*(?:\d{1,3}[\.\)]|[a-h]-)\s|\Z)',body,re.S):
        units.append(m.group(1))
    for u in units:
        txt=re.sub(r'\s+',' ',u).strip()
        txt=re.sub(r'^A\.\s*','',txt)
        mv=VF.search(txt)
        if not mv: continue
        q=txt[:mv.start()].strip(' .;,')
        ok=mv.group(1).lower().startswith('v')
        exp=txt[mv.end():].strip(' .:,)')
        # a veces hay una corrección previa ("Esta corregido como verdadero")
        if len(q)<15 or len(q)>700: continue
        low=txt.lower()
        T='Generalidades y normativa'
        for kw,nm in [('vidrio','Material de empaque y envases'),('envase','Material de empaque y envases'),('blister','Material de empaque y envases'),('tapon','Material de empaque y envases'),('pomo','Material de empaque y envases'),('ampolla','Material de empaque y envases'),
            ('disolucion','Controles de producto terminado'),('disolución','Controles de producto terminado'),('disgregac','Controles de producto terminado'),('friabilidad','Controles de producto terminado'),('dureza','Controles de producto terminado'),('uniformidad','Controles de producto terminado'),
            ('validac','Validación de métodos analíticos'),('exactitud','Validación de métodos analíticos'),('precision','Validación de métodos analíticos'),('precisión','Validación de métodos analíticos'),('especificidad','Validación de métodos analíticos'),('linealidad','Validación de métodos analíticos'),('robustez','Validación de métodos analíticos'),
            ('estandar','Estándares y reactivos'),('estándar','Estándares y reactivos'),('std','Estándares y reactivos'),('karl','Técnicas instrumentales'),('hplc','Técnicas instrumentales'),('cromatograf','Técnicas instrumentales'),('espectrofotom','Técnicas instrumentales'),('infrarrojo','Técnicas instrumentales'),
            ('estabilidad','Estudios de estabilidad'),('almacenamiento','Estudios de estabilidad'),('zona climat','Estudios de estabilidad'),('vida util','Estudios de estabilidad'),('vida útil','Estudios de estabilidad'),
            ('muestreo','Muestreo y materias primas'),('materia prima','Muestreo y materias primas'),('contenedor','Muestreo y materias primas'),('cuarentena','Muestreo y materias primas'),
            ('reclamo','Reclamos, retiros y devoluciones'),('retiro','Reclamos, retiros y devoluciones'),('devoluci','Reclamos, retiros y devoluciones'),('rechazad','Reclamos, retiros y devoluciones'),
            ('agua','Agua y servicios'),('aire','Agua y servicios'),('limpieza','Validación de limpieza'),('capacitac','Personal y documentación'),('documentac','Personal y documentación'),('disposicion','Generalidades y normativa'),('disposición','Generalidades y normativa'),('bpf','Generalidades y normativa'),('auditor','Generalidades y normativa')]:
            if kw in low: T=nm; break
        it={'k':'vf','t':T,'q':q,'c':ok,'a':'Verdadero' if ok else 'Falso',
            'w':exp if len(exp)>3 else '','src':'«PREGUNTAS DE PRIMEROS PARCIALES» de Control/Aseguramiento de la Calidad (resuelto por alumnos)',
            'ojo':'Respuesta y justificación escritas por un alumno; en el original había alguna marcada mal, así que verificá las que te suenen raras.'}
        it['id']='cc-%03d'%(len(items)+1); it['m']='calidad'; items.append(it)
json.dump({'key':'calidad','items':items,'teoria':[],'exams':[],'lessons':[]},open('site/data/calidad.json','w'),ensure_ascii=False)
B=json.load(open('site/bank.json'))
B['materias']=[m for m in B['materias'] if m['key']!='calidad']+[{'key':'calidad','nombre':'Aseguramiento de la Calidad','corto':'Calidad','color':'#00695c','n':len(items),'anio':5,'nplan':36,'nt':0}]
for p in B['plan']:
    if p['n']==36: p['key']='calidad'
json.dump(B,open('site/bank.json','w'),ensure_ascii=False)
import collections; print(len(items),collections.Counter(i['t'] for i in items))
for i in items[::12]: print('-',i['q'][:110],'=>',i['a'],'|',i['w'][:70])
