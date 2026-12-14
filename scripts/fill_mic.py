import json,sys
sys.path.insert(0,'/home/claude/ans'); import mic_a
A=dict(mic_a.A)
fn='site/data/micro.json'; D=json.load(open(fn)); n=0
for i in D['items']:
    if i['id'] in A and not i.get('a'):
        i['a']=A[i['id']]; i['src']=i.get('src','').split(' · sin respuesta')[0]+' · respuesta redactada por Claude'; n+=1
json.dump(D,open(fn,'w'),ensure_ascii=False)
print('respondidas',n,'quedan',sum(1 for i in D['items'] if not i.get('a')))
