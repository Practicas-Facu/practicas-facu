import json,re
F=[('f_duarte','Corticoides','Desarrolle corticoides: definición, función, grupos, requisitos estructurales y mejoras de actividad, con ejemplos.','Final 06/12/2021 (desarrollo de alumno)'),
   ('f_tm2021','Antihistamínicos H1 y simplificación molecular','Desarrolle los antihistamínicos H1: mecanismo, conformación requerida, usos y ejemplos. Explique además la simplificación molecular.','Final 2021 (desarrollo de alumno)'),
   ('f_parentini','Antihistamínicos H1 y lipofilicidad','Desarrolle los antihistamínicos H1 (mecanismo, requisitos estructurales, ejemplos) y el concepto de lipofilicidad.','Final 30/11/2020 (desarrollo de alumno)'),
   ('f_anest','Anestésicos locales','Desarrolle los anestésicos locales: origen, requisitos estructurales, clasificación y ejemplos.','Final (desarrollo de alumno)'),
   ('f_qm','Corticoides','Desarrolle corticoides: estructura general, requisitos y modificaciones estructurales, con ejemplos.','Final (desarrollo de alumno)')]
fn='site/data/qmed.json'; D=json.load(open(fn))
keep=[i for i in D['items'] if not i['id'].startswith('qmF-')]
out=[]
for f,tema,q,src in F:
    t=open('/home/claude/qm/'+f+'.txt').read()
    t=re.sub(r'(?m)^\s*(Alumn[ao]|DNI|Legajo|Profesor|Carrera|Fecha|CARRERA|PROFESOR)\b.*$','',t)
    t=re.sub(r'(?m)^\s*(EXAMEN FINAL|Final |Examen Final)[^\n]*$','',t)
    t=re.sub(r'[]',' ',t); t=re.sub(r'\n{3,}','\n\n',t).strip()
    if len(t)<300: continue
    out.append({'id':'qmF-%03d'%(len(out)+1),'m':'qmed','k':'open','t':tema,'q':q,'a':t,
      'src':'Química Medicinal · '+src,'ojo':'Respuesta tal como la escribió un alumno en el final; sirve como modelo de extensión y enfoque, pero puede tener errores.'})
D['items']=keep+out; json.dump(D,open(fn,'w'),ensure_ascii=False)
B=json.load(open('site/bank.json'))
for m in B['materias']:
    if m['key']=='qmed': m['n']=len(D['items'])
json.dump(B,open('site/bank.json','w'),ensure_ascii=False)
print(len(out),len(D['items']))
