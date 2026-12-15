"""3 yillik hisobot (namuna tartibida): Times New Roman 14, 1,5 interval.
Foydalanish: python3 scripts/69_hisobot_docx.py [sahifalar.json]"""
import sys, json, re
from docx import Document
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

import os
SRC = os.environ.get('HISOBOT_SRC', 'out/hisobot/Hisobot_3_yil_matn.txt')
OUT = os.environ.get('HISOBOT_OUT', 'out/hisobot/Hisobot_3_yil_Sirochov_A.docx')
PAGES = json.load(open(sys.argv[1])) if len(sys.argv) > 1 else {}
FONT = 'Times New Roman'

def uz(s):  # o' g' -> o‘ g‘, qolgan apostrof -> ’
    s = re.sub(r"([oOgG])'", lambda m: m.group(1) + '‘', s)
    return s.replace("'", '’')

d = Document()
sec = d.sections[0]
sec.page_width, sec.page_height = Cm(21), Cm(29.7)
sec.left_margin, sec.right_margin, sec.top_margin, sec.bottom_margin = Cm(3), Cm(1.5), Cm(2), Cm(2)
st = d.styles['Normal']; st.font.name = FONT; st.font.size = Pt(14)
st.element.rPr.rFonts.set(qn('w:eastAsia'), FONT); st.element.rPr.rFonts.set(qn('w:cs'), FONT)
pf = st.paragraph_format; pf.line_spacing = 1.5; pf.space_after = Pt(0); pf.space_before = Pt(0)

# sahifa raqami (pastda, o'rtada), titul sahifasida ko'rsatilmaydi
sec.different_first_page_header_footer = True
fp = sec.footer.paragraphs[0]; fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = fp.add_run()
for t, v in (('begin', None), (None, 'PAGE'), ('end', None)):
    if t: e = OxmlElement('w:fldChar'); e.set(qn('w:fldCharType'), t)
    else: e = OxmlElement('w:instrText'); e.set(qn('xml:space'), 'preserve'); e.text = v
    r._r.append(e)
r.font.size = Pt(12)

def para(text='', bold=False, align=WD_ALIGN_PARAGRAPH.JUSTIFY, indent=1.25, size=14, italic=False, spacing=None, after=0, keep=False):
    p = d.add_paragraph(); p.alignment = align
    p.paragraph_format.first_line_indent = Cm(indent)
    if spacing: p.paragraph_format.line_spacing = spacing
    if after: p.paragraph_format.space_after = Pt(after)
    if keep: p.paragraph_format.keep_with_next = True
    if text:
        m = re.match(r'^(– )?\*\*(.+?)\*\*(.*)$', text)
        if m:
            if m.group(1): r = p.add_run(m.group(1)); r.font.size = Pt(size)
            r = p.add_run(uz(m.group(2))); r.bold = True; r.font.size = Pt(size)
            r = p.add_run(uz(m.group(3))); r.bold = bold; r.italic = italic; r.font.size = Pt(size)
        else:
            r = p.add_run(uz(text)); r.bold = bold; r.italic = italic; r.font.size = Pt(size)
    return p

def page_break():
    d.add_paragraph().add_run().add_break(WD_BREAK.PAGE)

def no_borders(t):
    tblPr = t._tbl.tblPr; b = OxmlElement('w:tblBorders')
    for e in ('top', 'left', 'bottom', 'right', 'insideH', 'insideV'):
        x = OxmlElement(f'w:{e}'); x.set(qn('w:val'), 'nil'); b.append(x)
    tblPr.append(b)

def borders(t):
    tblPr = t._tbl.tblPr; b = OxmlElement('w:tblBorders')
    for e in ('top', 'left', 'bottom', 'right', 'insideH', 'insideV'):
        x = OxmlElement(f'w:{e}'); x.set(qn('w:val'), 'single'); x.set(qn('w:sz'), '4'); x.set(qn('w:color'), '000000'); b.append(x)
    tblPr.append(b)

def cell(c, text, bold=False, size=12, align=WD_ALIGN_PARAGRAPH.LEFT):
    p = c.paragraphs[0]; p.alignment = align; p.paragraph_format.first_line_indent = Cm(0); p.paragraph_format.line_spacing = 1.0
    r = p.add_run(uz(text)); r.bold = bold; r.font.size = Pt(size)

def widths(t, ws):
    t.autofit = False
    tblPr = t._tbl.tblPr
    lay = OxmlElement('w:tblLayout'); lay.set(qn('w:type'), 'fixed'); tblPr.append(lay)
    for e in tblPr.findall(qn('w:tblW')): tblPr.remove(e)
    tw = OxmlElement('w:tblW'); tw.set(qn('w:w'), str(int(sum(ws) * 567))); tw.set(qn('w:type'), 'dxa'); tblPr.append(tw)
    for k, gc in enumerate(t._tbl.tblGrid.findall(qn('w:gridCol'))): gc.set(qn('w:w'), str(int(ws[k] * 567)))
    for row in t.rows:
        for i, c in enumerate(row.cells): c.width = Cm(ws[i])

# ---------------- TITUL ----------------
C = WD_ALIGN_PARAGRAPH.CENTER
para("O'ZBEKISTON RESPUBLIKASI OLIY TA'LIM, FAN VA INNOVATSIYALAR VAZIRLIGI", True, C, 0, spacing=1.15)
para("ANDIJON QISHLOQ XO'JALIGI VA AGROTEXNOLOGIYALAR INSTITUTI", True, C, 0, spacing=1.15, after=18)
t = d.add_table(rows=1, cols=2); no_borders(t); widths(t, [8.5, 8])
c = t.cell(0, 1); c.paragraphs[0].paragraph_format.first_line_indent = Cm(0)
lines = ['«TASDIQLAYMAN»', 'Ilmiy ishlar va innovatsiyalar', "bo'yicha prorektor", '___________ S.T.Iskandarov', '«_____» _____________ 2026 y.']
for i, l in enumerate(lines):
    p = c.paragraphs[0] if i == 0 else c.add_paragraph()
    p.alignment = C; p.paragraph_format.first_line_indent = Cm(0); p.paragraph_format.line_spacing = 1.15
    r = p.add_run(uz(l)); r.bold = (i == 0)
for _ in range(2): para()
para("05.09.06 – «Gidrotexnika va melioratsiya qurilishi» ixtisosligi bo'yicha tayanch doktorant", False, C, 0, spacing=1.15)
para("SIROCHOV ABDUMUTALIB MUQUMJON O'G'LINING", True, C, 0, spacing=1.15, after=12)
para("«GAT TEXNOLOGIYALARI ASOSIDA MELIORATIV TIZIMLAR SAMARADORLIGI VA ISHONCHLILIGINI TA'MINLASH (ANDIJON VILOYATI MARHAMAT TUMANI MISOLIDA)»", True, C, 0, spacing=1.15, after=12)
para("mavzusi bo'yicha tayanch doktoranturada o'qish davrida (uch yil)", False, C, 0, spacing=1.15)
para("amalga oshirilgan", False, C, 0, spacing=1.15, after=12)
para("TEXNIKA FANLARI BO'YICHA FALSAFA DOKTORI (PhD)", True, C, 0, spacing=1.15)
para("DISSERTATSIYASI", True, C, 0, spacing=1.15)
para("HISOBOTI", True, C, 0, spacing=1.15)
for _ in range(3): para()
t = d.add_table(rows=2, cols=2); no_borders(t); widths(t, [9, 7.5])
cell(t.cell(0, 0), "Ilmiy rahbar:\nt.f.n., dotsent", size=14); cell(t.cell(0, 1), 'A.Xakimov', size=14, align=WD_ALIGN_PARAGRAPH.RIGHT)
cell(t.cell(1, 0), "\nTayanch doktorant:", size=14); cell(t.cell(1, 1), '\nA.Sirochov', size=14, align=WD_ALIGN_PARAGRAPH.RIGHT)
for _ in range(4): para()
para('Andijon – 2026', True, C, 0)

# ---------------- matnni o'qish ----------------
src = open(SRC, encoding='utf-8').read().split('\n')
tail = []
if '@@ILOVA' in src:
    k = src.index('@@ILOVA'); tail = src[k + 1:]; src = src[:k]
heads = []  # (daraja, matn)
for l in src:
    if l.startswith('## '): heads.append((2, l[3:].strip()))
    elif l.startswith('# '): heads.append((1, l[2:].strip()))
extra = [(1, "FOYDALANILGAN ADABIYOTLAR RO'YXATI"), (1, 'ILOVALAR')]

# ---------------- MUNDARIJA ----------------
para('MUNDARIJA', True, C, 0, after=6).paragraph_format.page_break_before = True
allh = heads + extra
t = d.add_table(rows=len(allh) + 1, cols=3); borders(t)
cell(t.cell(0, 0), '№', True, 13, C); cell(t.cell(0, 1), 'Bo\'limlar', True, 13, C); cell(t.cell(0, 2), 'Sahifa', True, 13, C)
for i, (lv, h) in enumerate(allh, 1):
    m = re.match(r'^((?:[IV]+-BOB)|(?:\d\.\d-§))\.?\s*(.*)$', h)
    num, name = (m.group(1), m.group(2)) if m else ('', h)
    cell(t.cell(i, 0), num, lv == 1, 13); cell(t.cell(i, 1), name if lv == 2 else name.upper(), lv == 1, 13)
    cell(t.cell(i, 2), str(PAGES.get(h, '')), False, 13, C)
widths(t, [2.3, 12.2, 2.0])
for row in t.rows:
    for c in row.cells:
        c.paragraphs[0].paragraph_format.space_before = Pt(2); c.paragraphs[0].paragraph_format.space_after = Pt(2)

# ---------------- asosiy matn ----------------
def render(src):
  i = 0
  while i < len(src):
    l = src[i].rstrip()
    if l.startswith('ILOVA '):
        para(l[6:], True, WD_ALIGN_PARAGRAPH.RIGHT, 0, keep=True).paragraph_format.page_break_before = True
        i += 1; continue
    if l.startswith('Q: '):
        para(l[3:], True, WD_ALIGN_PARAGRAPH.JUSTIFY, 1.25, keep=True).paragraph_format.space_before = Pt(6)
        i += 1; continue
    if l.startswith('# '):
        para(l[2:], True, C, 0, after=6, keep=True).paragraph_format.page_break_before = True
    elif l.startswith('## '):
        para(l[3:], True, C, 0, after=6, keep=True)
    elif l.startswith('IMG '):
        f, w, cap = l[4:].split('|')
        p = para(align=C, indent=0); p.paragraph_format.keep_with_next = True; p.paragraph_format.space_before = Pt(6)
        p.add_run().add_picture(f'figures/{f}', width=Cm(float(w)))
        para(cap, False, C, 0, size=13, spacing=1.0, after=8)
    elif l.startswith('TABLE '):
        rows = []; i += 1
        while src[i].strip() != 'END': rows.append(src[i].split('|')); i += 1
        cap, _, ws = l[6:].partition('@')
        ws = [float(x) for x in ws.split(',')] if ws else [6.0, 2.0, 3.0, 5.5]
        para(cap, False, C, 0, size=13, spacing=1.0, after=4, keep=True)
        t = d.add_table(rows=len(rows), cols=len(rows[0])); borders(t); t.alignment = WD_TABLE_ALIGNMENT.CENTER
        for a, row in enumerate(rows):
            for b, v in enumerate(row):
                cell(t.cell(a, b), v, a == 0 or 'jami' in row[0], 12 if len(ws) < 5 else 11, WD_ALIGN_PARAGRAPH.LEFT if (b in (0, 3) or len(ws) != 4 or len(v) > 12) else C)
        widths(t, ws)
        for row in t.rows:
            for c in row.cells:
                for pp in c.paragraphs: pp.paragraph_format.space_after = Pt(2)
        para(spacing=1.0)
    elif l.startswith('- '):
        para('– ' + l[2:])
    elif l.strip():
        para(l)
    i += 1

render(src)

# imzolar
para(); para()
for l in ('Tayanch doktorant: ____________________ A.M.Sirochov', '', 'Ilmiy rahbar: ____________________ A.Xakimov'):
    para(l, False, WD_ALIGN_PARAGRAPH.LEFT, 0)

# ---------------- ADABIYOTLAR ----------------
refs = [
 "O'zbekiston Respublikasi Prezidentining «O'zbekiston Respublikasi suv xo'jaligini rivojlantirishning 2020–2030-yillarga mo'ljallangan konsepsiyasini tasdiqlash to'g'risida»gi PF-6024-son Farmoni. – Toshkent, 2020-yil 10-iyul. – https://lex.uz/docs/4892953",
 "O'zbekiston Respublikasi Prezidentining «2018–2019-yillarda irrigatsiyani rivojlantirish va sug'oriladigan yerlarning meliorativ holatini yaxshilash Davlat dasturi to'g'risida»gi PQ-3405-son qarori. – Toshkent, 2017-yil 27-noyabr. – https://lex.uz/docs/3426211",
 "O'zbekiston Respublikasi Prezidentining «2020–2030-yillarga mo'ljallangan O'zbekiston Respublikasi qishloq xo'jaligini rivojlantirish strategiyasini tasdiqlash to'g'risida»gi PF-5853-son Farmoni. – Toshkent, 2019-yil 23-oktabr.",
 "O'zbekiston Respublikasi Prezidentining «“O'zbekiston — 2030” strategiyasi to'g'risida»gi PF-158-son Farmoni. – Toshkent, 2023-yil 11-sentabr.",
 "Аҳмедов Х.А. Зах қочириш мелиорацияси: дарслик. – Тошкент: Ўқитувчи, 1975. – 224 б.",
 "Аверьянов С.Ф. Борьба с засолением орошаемых земель. – М.: Колос, 1978. – 288 с.",
 "Костяков А.Н. Основы мелиораций. – 6-е изд. – М.: Сельхозиздат, 1960. – 622 с.",
 "Amanov B.T., Sherov A.G., G'ulomov D., Karabayev A., Sirochov A. Marhamat tumanidagi sug'oriladigan yerlarning meliorativ holatini o'rganish va rejimini maqbullashtirish: tavsiyanoma. – Toshkent: TIQXMMI MTU, Andijon qishloq xo'jaligi va agrotexnologiyalar instituti, 2026.",
 "Allen R.G., Pereira L.S., Raes D., Smith M. Crop Evapotranspiration: Guidelines for Computing Crop Water Requirements. FAO Irrigation and Drainage Paper 56. – Rome: FAO, 1998. – 300 p.",
 "Burrough P.A., McDonnell R.A., Lloyd C.D. Principles of Geographical Information Systems. – 3rd ed. – Oxford: Oxford University Press, 2015. – 352 p.",
 "Callaway B., Sant'Anna P.H.C. Difference-in-differences with multiple time periods // Journal of Econometrics. – 2021. – Vol. 225, No. 2. – P. 200–230.",
 "Dukhovny V., Umarov P., Yakubov H., Madramootoo C.A. Drainage in the Aral Sea Basin // Irrigation and Drainage. – 2007. – Vol. 56, No. S1. – P. S91–S100.",
 "FAO. Global status of salt-affected soils – Main report. – Rome: FAO, 2024. – https://doi.org/10.4060/cd3044en",
 "Goovaerts P. Geostatistics for Natural Resources Evaluation. – New York: Oxford University Press, 1997. – 483 p.",
 "Hamed K.H., Rao A.R. A modified Mann-Kendall trend test for autocorrelated data // Journal of Hydrology. – 1998. – Vol. 204. – P. 182–196.",
 "Helsel D.R., Hirsch R.M. Statistical Methods in Water Resources. – Amsterdam: Elsevier, 1992. – 522 p.",
 "Hooghoudt S.B. Bijdragen tot de kennis van eenige natuurkundige grootheden van den grond. – Verslagen van Landbouwkundige Onderzoekingen, 1940. – No. 46. – P. 515–707.",
 "Ibrakhimov M., Khamzina A., Forkutsa I. et al. Groundwater table and salinity: Spatial and temporal distribution and influence on soil salinization in Khorezm region (Uzbekistan, Aral Sea Basin) // Irrigation and Drainage Systems. – 2007. – Vol. 21. – P. 219–236.",
 "Isaaks E.H., Srivastava R.M. An Introduction to Applied Geostatistics. – New York: Oxford University Press, 1989. – 561 p.",
 "Kenjabaev Sh., Sultanov M., Bauer Ch. et al. Assessment of the land reclamation condition using GIS techniques and environmental variables: case study in Kulavat canal irrigation system, Khorezm // InterCarto. InterGIS. – 2020. – Vol. 26, Part 3. – P. 264–270.",
 "Mann H.B. Nonparametric tests against trend // Econometrica. – 1945. – Vol. 13, No. 3. – P. 245–259.",
 "Okuda Y., Onishi J., Omori K. et al. Current status and problems of the drainage system in Uzbekistan // Journal of Arid Land Studies. – 2015. – Vol. 25, No. 3. – P. 81–84.",
 "Pettitt A.N. A non-parametric approach to the change-point problem // Journal of the Royal Statistical Society. Series C. – 1979. – Vol. 28, No. 2. – P. 126–135.",
 "Richards L.A. (ed.). Diagnosis and Improvement of Saline and Alkali Soils. USDA Agriculture Handbook No. 60. – Washington, 1954. – 160 p.",
 "Ritzema H.P. (ed.). Drainage Principles and Applications. ILRI Publication 16. – Wageningen: ILRI, 2006. – 1125 p.",
 "Sen P.K. Estimates of the regression coefficient based on Kendall's tau // Journal of the American Statistical Association. – 1968. – Vol. 63. – P. 1379–1389.",
 "Smedema L.K., Vlotman W.F., Rycroft D.W. Modern Land Drainage: Planning, Design and Management of Agricultural Drainage Systems. – Leiden: A.A. Balkema, 2004. – 446 p.",
 "Webster R., Oliver M.A. Geostatistics for Environmental Scientists. – 2nd ed. – Chichester: John Wiley & Sons, 2007. – 315 p.",
]
para(extra[0][1], True, C, 0, after=6).paragraph_format.page_break_before = True
for k, ref in enumerate(refs, 1):
    p = para(f'{k}. {ref}', indent=0); p.paragraph_format.left_indent = Cm(0.75); p.paragraph_format.first_line_indent = Cm(-0.75)
    p.paragraph_format.line_spacing = 1.15; p.paragraph_format.space_after = Pt(3)

# ---------------- ILOVALAR ----------------
para('ILOVALAR', True, C, 0, after=6).paragraph_format.page_break_before = True
para('1-ilova', True, WD_ALIGN_PARAGRAPH.RIGHT, 0)
para("Dissertatsiya mavzusi bo'yicha ilmiy ishlar ro'yxati", True, C, 0, after=6)
pubs = [
 ('№', 'Ishning nomi', 'Nashr joyi', 'Holati'),
 ('1', "Karabayev A., Sirochov A. Meliorativ monitoring ma'lumotlarining ishonchliligini avtomatik nazorat qilish algoritmi", "Mashinasozlik ilmiy-texnika jurnali. – Andijon, 2026. – №2. – B. 105–111 (OAK ro'yxatidagi jurnal)", 'Chop etilgan'),
 ('2', 'Karabayev A., Sirochov A. Грунт сувлари оптимал сатҳини аниқлаш', "«Ilm-fan va innovatsiya» ilmiy-amaliy konferensiyasi materiallari. – B. 4–7", 'Chop etilgan'),
 ('3', "Karabayev A., Sirochov A. Nomonoton ko'rsatkichlarni integral bahoga kiritish va sug'oriladigan yerlarni meliorativ holat bo'yicha rayonlashtirish", 'Konferensiya materiallari', 'Chop etilgan'),
 ('4', "Karabayev A., Sirochov A. Meliorativ tizimlar samaradorligi va ishonchliligini ta'minlashning mavjud yondashuvlari", "«Barqaror qishloq xo'jaligi va oziq-ovqat xavfsizligi» konferensiyasi materiallari", 'Chop etilgan'),
 ('5', 'Sirochov A. Zamonaviy texnologiyalar (GIS) asosida kollektor-drenaj tizimlarining samaradorligini optimallashtirish', 'Konferensiya materiallari', 'Chop etilgan'),
 ('6', "Monitoring ma'lumotlaridagi nuqsonlar va ularning sizot suvi sathi o'zgarishini baholashga ta'siri (ingliz tilida)", 'Xorijiy jurnal', 'Topshirishga tayyor'),
 ('7', "Qog'oz xaritadan drenaj tarmog'ining GAT bazasini tiklash: kuzatuv quduqlari tayanch nuqta sifatida", "OAK ro'yxatidagi jurnal", 'Topshirishga tayyor'),
 ('8', "Kollektor ta'mirining sizot suvi sathiga ta'sirini monitoring ma'lumotlari asosida baholash (ingliz tilida)", 'Xalqaro konferensiya', 'Topshirishga tayyor'),
 ('9', 'Sayoz sath ehtimoli xaritasi: kriging xaritasiga muqobil (ingliz tilida)', 'Xalqaro konferensiya', 'Topshirishga tayyor'),
]
t = d.add_table(rows=len(pubs), cols=4); borders(t)
for a, row in enumerate(pubs):
    for b, v in enumerate(row): cell(t.cell(a, b), v, a == 0, 11, C if b in (0, 3) else WD_ALIGN_PARAGRAPH.LEFT)
widths(t, [0.9, 7.6, 5.4, 2.6])
ILOVA2 = [] if os.environ.get('HISOBOT_NO_ILOVA2') else [('map3_collector_zones.png', "Kuzatuv quduqlarining kollektorlardan masofa zonalari"),
               ('map7_repair_cost.png', "Massivlar bo'yicha 1 ga maydonga to'g'ri kelgan ta'mir xarajati")]
if ILOVA2: para('2-ilova', True, WD_ALIGN_PARAGRAPH.RIGHT, 0).paragraph_format.page_break_before = True
for f, cap in ILOVA2 if False else (('map3_collector_zones.png', "Kuzatuv quduqlarining kollektorlardan masofa zonalari"),
               ('map7_repair_cost.png', "Massivlar bo'yicha 1 ga maydonga to'g'ri kelgan ta'mir xarajati")) if ILOVA2 else ():
    p = para(align=C, indent=0); p.paragraph_format.keep_with_next = True
    p.add_run().add_picture(f'figures/{f}', width=Cm(14.5))
    para(cap, False, C, 0, size=13, spacing=1.0, after=10)
render(tail)

d.save(OUT); print('saqlandi:', OUT, '| sarlavhalar:', len(allh))
json.dump([h for _, h in allh], open('/tmp/claude-0/-home-user-PhD-uchun/95881002-1459-54a5-9516-b0661413a038/scratchpad/heads.json', 'w'), ensure_ascii=False)
