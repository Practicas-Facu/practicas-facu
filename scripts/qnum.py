import docx,re,sys
def parse(path):
    ps=[]
    for p in docx.Document(path).paragraphs:
        ps+= [x.rstrip() for x in p.text.split('\n') if x.strip()]
    qs=[];cur=None
    for x in ps:
        m=re.match(r'^\s*(\d+)\s*[\.\)-]\s*(.*)',x)
        if m: cur=m.group(2).strip(); qs.append(cur); continue
        if cur is not None: qs[-1]+=' '+re.sub(r'\s+',' ',x.strip())
    return [re.sub(r'\s+',' ',q).strip() for q in qs]
if __name__=='__main__':
    for f in sys.argv[1:]:
        r=parse(f); print('#####',f.split('/')[-1],len(r))
        for i,q in enumerate(r,1): print(i,q[:400])
