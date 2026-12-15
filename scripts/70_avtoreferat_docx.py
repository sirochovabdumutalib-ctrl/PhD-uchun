"""PhD dissertatsiya avtoreferati (A5, Times New Roman 11).
Manba: out/avtoreferat/Avtoreferat_matn.txt
Natija: out/avtoreferat/Avtoreferat_Sirochov_A.docx va .pdf
Mundarija sahifalari ikki o'tishda (LibreOffice PDF orqali) aniqlanadi.
Foydalanish: python3 scripts/70_avtoreferat_docx.py"""
import re, os, subprocess
from docx import Document
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

SRC = 'out/avtoreferat/Avtoreferat_matn.txt'
OUT = 'out/avtoreferat/Avtoreferat_Sirochov_A.docx'
FONT, SIZE = 'Times New Roman', 11
J, C, L, R = (WD_ALIGN_PARAGRAPH.JUSTIFY, WD_ALIGN_PARAGRAPH.CENTER,
              WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.RIGHT)


def uz(s):
    s = re.sub(r"([oOgG])'", lambda m: m.group(1) + '‘', s)
    return s.replace("'", '’')


def build(pages):
    d = Document()
    sec = d.sections[0]
    sec.page_width, sec.page_height = Cm(14.8), Cm(21)
    sec.left_margin, sec.right_margin = Cm(2.0), Cm(1.5)
    sec.top_margin, sec.bottom_margin = Cm(1.5), Cm(1.6)
    sec.footer_distance = Cm(0.8)
    st = d.styles['Normal']; st.font.name = FONT; st.font.size = Pt(SIZE)
    st.element.rPr.rFonts.set(qn('w:eastAsia'), FONT); st.element.rPr.rFonts.set(qn('w:cs'), FONT)
    pf = st.paragraph_format; pf.line_spacing = 1.0; pf.space_after = Pt(0); pf.space_before = Pt(0)

    sec.different_first_page_header_footer = True
    fp = sec.footer.paragraphs[0]; fp.alignment = C
    r = fp.add_run()
    for t, v in (('begin', None), (None, 'PAGE'), ('end', None)):
        if t: e = OxmlElement('w:fldChar'); e.set(qn('w:fldCharType'), t)
        else: e = OxmlElement('w:instrText'); e.set(qn('xml:space'), 'preserve'); e.text = v
        r._r.append(e)
    r.font.size = Pt(10)

    def para(text='', bold=False, align=J, indent=0.75, size=SIZE, after=0, keep=False, italic=False):
        p = d.add_paragraph(); p.alignment = align
        p.paragraph_format.first_line_indent = Cm(indent)
        if after: p.paragraph_format.space_after = Pt(after)
        if keep: p.paragraph_format.keep_with_next = True
        if text:
            parts = re.split(r'(\*\*.+?\*\*)', text)
            for part in parts:
                if not part: continue
                b = part.startswith('**')
                rr = p.add_run(uz(part[2:-2] if b else part))
                rr.bold = bold or b; rr.italic = italic; rr.font.size = Pt(size)
        return p

    def tbl_borders(t, val):
        tblPr = t._tbl.tblPr; b = OxmlElement('w:tblBorders')
        for e in ('top', 'left', 'bottom', 'right', 'insideH', 'insideV'):
            x = OxmlElement(f'w:{e}'); x.set(qn('w:val'), val)
            if val != 'nil': x.set(qn('w:sz'), '4'); x.set(qn('w:color'), '000000')
            b.append(x)
        tblPr.append(b)

    def widths(t, ws):
        t.autofit = False
        tblPr = t._tbl.tblPr
        lay = OxmlElement('w:tblLayout'); lay.set(qn('w:type'), 'fixed'); tblPr.append(lay)
        for e in tblPr.findall(qn('w:tblW')): tblPr.remove(e)
        tw = OxmlElement('w:tblW'); tw.set(qn('w:w'), str(int(sum(ws) * 567))); tw.set(qn('w:type'), 'dxa'); tblPr.append(tw)
        for k, gc in enumerate(t._tbl.tblGrid.findall(qn('w:gridCol'))): gc.set(qn('w:w'), str(int(ws[k] * 567)))
        for row in t.rows:
            for i, c in enumerate(row.cells): c.width = Cm(ws[i])

    def cell(c, text, bold=False, align=L, size=SIZE):
        p = c.paragraphs[0]; p.alignment = align; p.paragraph_format.first_line_indent = Cm(0)
        p.paragraph_format.space_after = Pt(4)
        rr = p.add_run(uz(text)); rr.bold = bold; rr.font.size = Pt(size)

    src = open(SRC, encoding='utf-8').read().split('\n')
    heads = [l[2:].strip() for l in src if l.startswith('# ')]
    i = 0
    while i < len(src):
        l = src[i].rstrip()
        if l == 'SP':
            para()
        elif l == 'PB':
            d.add_paragraph().add_run().add_break(WD_BREAK.PAGE)
        elif l.startswith('CB: '):
            para(l[4:], True, C, 0)
        elif l.startswith('C: '):
            para(l[3:], False, C, 0)
        elif l.startswith('L: '):
            para(l[3:], False, J, 0.75)
        elif l.startswith('REF '):
            para(l[4:], False, J, 0.75, size=10, after=3)
        elif l == 'TOC':
            t = d.add_table(rows=len(heads), cols=2); tbl_borders(t, 'nil')
            for k, h in enumerate(heads):
                cell(t.cell(k, 0), h[0] + h[1:].lower() if h.isupper() else h)
                cell(t.cell(k, 1), str(pages.get(h, '')), align=R)
            widths(t, [10.0, 1.2])
        elif l.startswith('TABLE '):
            rows = []; i += 1
            while src[i].strip() != 'END': rows.append(src[i].split('|')); i += 1
            ws = [float(x) for x in l.split('@')[1].split(',')]
            t = d.add_table(rows=len(rows), cols=len(ws)); tbl_borders(t, 'nil')
            t.alignment = WD_TABLE_ALIGNMENT.CENTER
            for a, row in enumerate(rows):
                for b, v in enumerate(row):
                    cell(t.cell(a, b), v, bold=(b == 0 and ws[0] < ws[1]))
            widths(t, ws)
        elif l.startswith('# '):
            p = para(l[2:], True, C, 0, after=6, keep=True)
            p.paragraph_format.page_break_before = True
        elif l.startswith('IMG '):
            f, w, cap = l[4:].split('|')
            p = para(align=C, indent=0); p.paragraph_format.keep_with_next = True
            p.paragraph_format.space_before = Pt(4)
            p.add_run().add_picture(f'figures/{f}', width=Cm(float(w)))
            para(cap, False, C, 0, size=10, after=6)
        elif l.startswith('- '):
            para('– ' + l[2:])
        elif l.strip():
            para(l)
        i += 1
    d.save(OUT)
    return heads


def to_pdf():
    subprocess.run(['soffice', '--headless', '--convert-to', 'pdf', '--outdir',
                    os.path.dirname(OUT), OUT], check=True, capture_output=True)
    return OUT[:-5] + '.pdf'


def find_pages(pdf, heads):
    n = int(re.search(r'Pages:\s+(\d+)', subprocess.run(['pdfinfo', pdf], capture_output=True, text=True).stdout).group(1))
    norm = lambda s: re.sub(r'[\W_]', '', uz(s).lower())
    txt = [norm(subprocess.run(['pdftotext', '-f', str(k), '-l', str(k), pdf, '-'], capture_output=True, text=True).stdout)
           for k in range(1, n + 1)]
    res = {}; start = 3  # titul va mundarija sahifalaridan keyin
    for h in heads:  # sarlavhalar ketma-ket: qidiruv oldingisidan boshlanadi
        key = norm(h)[:30]
        for k in range(start, n):
            if txt[k].startswith(key) or key in txt[k][:200]: res[h] = k + 1; start = k; break
    return res, n


if __name__ == '__main__':
    heads = build({})
    pages, _ = find_pages(to_pdf(), heads)
    build(pages)
    pages2, n = find_pages(to_pdf(), heads)
    print(n, 'bet;', pages2)
    if pages2 != pages: print('OGOHLANTIRISH: sahifalar siljidi')
