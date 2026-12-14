"""Genera un compendio .docx de una materia a partir de su JSON de Prácticas Facu."""
import json, sys, re, collections
from docx import Document
from docx.shared import Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH

src, out, titulo = sys.argv[1], sys.argv[2], sys.argv[3]
D = json.load(open(src))
LET = 'abcdefghijklmnopqrstuvwxyz'
EXN = {'P1': '1.er parcial', 'P2': '2.º parcial', 'F': 'Final'}

doc = Document()
st = doc.styles['Normal']
st.font.name = 'Calibri'
st.font.size = Pt(11)
for s in doc.sections:
    s.left_margin = s.right_margin = Cm(2)
    s.top_margin = s.bottom_margin = Cm(2)

def md_runs(p, text, bold=False, italic=False, color=None):
    parts = re.split(r'(\*\*.+?\*\*)', text or '')
    for part in parts:
        if not part:
            continue
        b = part.startswith('**') and part.endswith('**')
        r = p.add_run(part[2:-2] if b else part)
        r.bold = bold or b
        r.italic = italic
        if color:
            r.font.color.rgb = RGBColor.from_string(color)
    return p

def para(text, bold=False, italic=False, color=None, size=None, space=4):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(space)
    md_runs(p, text, bold, italic, color)
    if size:
        for r in p.runs:
            r.font.size = Pt(size)
    return p

def labeled(label, text, color='1F5F8B'):
    if not text:
        return
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(4)
    r = p.add_run(label + ': ')
    r.bold = True
    r.font.color.rgb = RGBColor.from_string(color)
    md_runs(p, text)

h = doc.add_heading(titulo, 0)
items = [q for q in D['items'] if not q.get('hide')]
hidden = {q['id']: q for q in D['items']}
cnt = collections.Counter(q['k'] for q in items)
para(f"Compendio generado desde Prácticas Facu: {len(items)} preguntas con su respuesta y explicación"
     + (f", {len(D.get('exams', []))} exámenes modelo" if D.get('exams') else '')
     + (f" y {len(D.get('teoria', []))} bloques de teoría." if D.get('teoria') else '.'), italic=True, color='555555')

def write_item(n, q):
    tags = ' · '.join([q['t']] + [EXN.get(e, e) for e in q.get('ex', [])] + ([f"★ en {q['rep']} exámenes"] if q.get('rep', 0) >= 2 else []))
    para(tags, color='777777', size=9, space=0)
    para(f"{n}. {q.get('tit') + ' — ' if q.get('tit') else ''}{q['q']}", bold=True)
    if q.get('d'):
        for x in q['d']:
            doc.add_paragraph(str(x), style='List Bullet')
    if q.get('pi'):
        labeled('Te piden', q['pi'], '555555')
    if q.get('o'):
        corr = q['c'] if isinstance(q.get('c'), list) else [q.get('c')]
        for i, o in enumerate(q['o']):
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Cm(0.6)
            p.paragraph_format.space_after = Pt(1)
            ok = i in corr
            r = p.add_run(f"{LET[i]}) {o}" + ('  ✓' if ok else ''))
            r.bold = ok
            if ok:
                r.font.color.rgb = RGBColor.from_string('1F7A45')
            if q.get('ow') and q['ow'][i]:
                r2 = p.add_run('  — ' + q['ow'][i])
                r2.italic = True
                r2.font.size = Pt(9.5)
                r2.font.color.rgb = RGBColor.from_string('555555')
    if q['k'] == 'vf':
        labeled('Respuesta', 'Verdadero' if q.get('c') else 'Falso', '1F7A45')
    for i, s in enumerate(q.get('s') or []):
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Cm(0.6)
        p.paragraph_format.space_after = Pt(2)
        r = p.add_run(f"Paso {i+1} · {s.get('t','')}. ")
        r.bold = True
        md_runs(p, ' '.join(x for x in [s.get('e'), s.get('f') and 'Fórmula: ' + s['f'], s.get('c') and 'Cuenta: ' + s['c'], s.get('r') and '→ ' + s['r']] if x))
    if q.get('kp'):
        para('Puntos clave:', bold=True, color='1F5F8B', space=0)
        for k in q['kp']:
            doc.add_paragraph(k, style='List Bullet')
    if q['k'] != 'vf' or q.get('a') not in ('Verdadero', 'Falso'):
        labeled('Respuesta' if q['k'] != 'prob' else 'Respuesta final', q.get('a'), '1F7A45')
    labeled('Por qué', q.get('w'))
    labeled('Por qué no las otras', q.get('wn'))
    labeled('Dicho fácil', q.get('x'))
    labeled('Chequeo', q.get('chk'))
    labeled('Ojo', q.get('ojo'), 'B8322A')
    if q.get('ls') and D.get('lessons', {}).get(q['ls']):
        L = D['lessons'][q['ls']]
        labeled('Mini clase', (L.get('title') or '') + '. ' + (L.get('explain') or '') + (' ' + ' '.join(L.get('steps') or [])), '7A4FB8')
    if q.get('src'):
        para('Fuente: ' + q['src'], italic=True, color='777777', size=9)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)

doc.add_heading('Preguntas por tema', 1)
by_t = collections.OrderedDict()
for q in items:
    by_t.setdefault(q['t'], []).append(q)
n = 0
for t, qs in by_t.items():
    doc.add_heading(f"{t} ({len(qs)})", 2)
    order = {'mc': 0, 'ms': 1, 'vf': 2, 'open': 3, 'prob': 4}
    for q in sorted(qs, key=lambda q: order.get(q['k'], 9)):
        n += 1
        write_item(n, q)

if D.get('exams'):
    doc.add_page_break()
    doc.add_heading('Exámenes modelo', 1)
    for e in D['exams']:
        doc.add_heading(e['title'], 2)
        if e.get('src'):
            para(e['src'], italic=True, color='777777', size=9)
        for i, qid in enumerate(e['items']):
            q = hidden.get(qid)
            if q:
                write_item(i + 1, q)

if D.get('teoria'):
    doc.add_page_break()
    doc.add_heading('Teoría', 1)
    for t in D['teoria']:
        doc.add_heading(re.sub(r'^PARA ENTENDER DESDE CERO\s*—\s*|^Para entender desde cero:\s*', '', t.get('tit') or t['t']), 2)
        for p in t.get('p') or []:
            para(p)
        labeled('Analogía', t.get('an'))
        labeled('Ejemplo', t.get('ej'))
        for f in t.get('fk') or []:
            doc.add_paragraph(f if isinstance(f, str) else json.dumps(f, ensure_ascii=False), style='List Bullet')
        for f in t.get('et') or []:
            doc.add_paragraph('Error típico: ' + (f if isinstance(f, str) else json.dumps(f, ensure_ascii=False)), style='List Bullet')
        for g in t.get('gl') or []:
            if isinstance(g, list):
                labeled(g[0], g[1], '333333')
            else:
                labeled(g.get('termino', ''), g.get('definicion', ''), '333333')
        for f in t.get('fichas') or []:
            doc.add_heading(f['n'] + (' (frecuente)' if f.get('hot') else ''), 3)
            if f.get('p'):
                para(f['p'], italic=True, color='555555')
            labeled('Etiología', f.get('E'))
            if f.get('F'):
                para('Mecanismo paso a paso:', bold=True, color='1F5F8B', space=0)
                for a, b in f['F']:
                    p = doc.add_paragraph(style='List Number')
                    md_runs(p, f'**{a}.** {b}')
            else:
                labeled('Mecanismo', f.get('M'))
            labeled('Clínica', f.get('C'))
            labeled('Laboratorio y diagnóstico', f.get('L'))
        for tb in t.get('tb') or []:
            doc.add_heading(tb['t'], 3)
            table = doc.add_table(rows=1, cols=len(tb['h']))
            table.style = 'Light Grid Accent 1'
            for i, hh in enumerate(tb['h']):
                table.rows[0].cells[i].text = str(hh)
            for row in tb['rows']:
                cells = table.add_row().cells
                for i, c in enumerate(row[:len(tb['h'])]):
                    cells[i].text = str(c)
            doc.add_paragraph()

doc.save(out)
print(out, n)
