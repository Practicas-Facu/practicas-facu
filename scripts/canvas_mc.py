from pdfminer.high_level import extract_pages
from pdfminer.layout import LTTextContainer, LTChar, LTTextLine
import re
def lines(path):
    out=[]
    for pi,page in enumerate(extract_pages(path)):
        for el in page:
            if not isinstance(el,LTTextContainer): continue
            for line in el:
                if not isinstance(line,LTTextLine): continue
                cs=[x for x in line if isinstance(x,LTChar)]
                if not cs: continue
                col=cs[0].graphicstate.ncolor
                g = col if isinstance(col,(int,float)) else (sum(col)/len(col) if col else 0)
                out.append((pi, round(float(g),3), round(cs[0].size,1), ''.join(x.get_text() for x in cs).rstrip()))
    return out
