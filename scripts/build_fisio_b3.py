import json,re,sys
sys.path.insert(0,'/home/claude/build'); import blockchoice as b, qmark
exec(open('build_batch2.py').read().split('# APS')[0].replace("from build_qb_res import parse_lines, docx_lines",""))
its=[]
for f,src in [('rej2p','SEGUNDO PARCIAL REJUNTE'),('seg2p','fisio segundo parcial'),('rej1p','Rejunte de fisiología 1.er parcial'),('p1_2021','Primer parcial fisiología 2021')]:
    bl=b.parse_docx('/home/claude/fz/'+f+'.docx','hl',qstart=lambda t: t.endswith(':') or t.endswith('?') or t.upper().startswith('MARQUE'))
    for i in choice_items(bl,'Rejuntes de parciales (choice)',f'«{src}» de Fisiología (respuestas resaltadas por alumnos)'):
        if any(len(o)>250 for o in i['o']) or len(i['o'])>7: continue
        i['ojo']='Respuesta resaltada por alumnos; verificala si te parece rara.'; its.append(i)
addto('fisiologia','fisioH',its)
qa=qmark.parse('/home/claude/fz/cuest2p.docx')
its=[{'k':'open','t':'Cuestionario 2.º parcial (respiratorio, renal, digestivo)','q':x['q'],'a':'\n'.join(x['a']),'src':'«CUESTIONARIO FISIOLOGÍA 2do parcial» respondido por alumnos'} for x in qa if len(x['a'])>=1 and len('\n'.join(x['a']))>15]
addto('fisiologia','fisioQ',its)
json.dump(B,open('site/bank.json','w'),ensure_ascii=False)
