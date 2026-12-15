"""Taqdimot izohlaridan ma'ruza matni (Word).
Foydalanish: python3 scripts/72_maruza_matni_docx.py [taqdimot.pptx] [chiqish.docx]"""
from pptx import Presentation
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn

import sys
SRC = sys.argv[1] if len(sys.argv) > 1 else 'out/hisobot/Hisobot_taqdimoti_batafsil_Sirochov_A.pptx'
OUT = sys.argv[2] if len(sys.argv) > 2 else 'out/hisobot/Maruza_matni_hisobot_Sirochov_A.docx'
WPM = 120  # daqiqasiga so'z (sekin, aniq nutq)

prs = Presentation(SRC)
d = Document()
s = d.sections[0]
s.left_margin, s.right_margin, s.top_margin, s.bottom_margin = Cm(2.5), Cm(1.5), Cm(2), Cm(2)
st = d.styles['Normal']; st.font.name = 'Times New Roman'; st.font.size = Pt(14)
st.element.rPr.rFonts.set(qn('w:eastAsia'), 'Times New Roman')
st.paragraph_format.space_after = Pt(6); st.paragraph_format.line_spacing = 1.15

def para(t, bold=False, size=14, align=WD_ALIGN_PARAGRAPH.JUSTIFY, color=None, italic=False):
    p = d.add_paragraph(); p.alignment = align
    r = p.add_run(t); r.bold = bold; r.italic = italic; r.font.size = Pt(size)
    if color: r.font.color.rgb = RGBColor.from_string(color)
    return p

def texts(sl):
    out = []
    for sh in sl.shapes:
        if sh.has_text_frame and sh.text_frame.text.strip(): out.append(sh.text_frame.text.strip())
    return out

para("MA'RUZA MATNI", True, 16, WD_ALIGN_PARAGRAPH.CENTER)
para("«GAT texnologiyalari asosida meliorativ tizimlar samaradorligi va ishonchliligini ta'minlash "
     "(Andijon viloyati Marhamat tumani misolida)» mavzusidagi uch yillik hisobot", False, 14, WD_ALIGN_PARAGRAPH.CENTER)
para("Tayanch doktorant: Sirochov A.M.  ·  Ilmiy rahbar: t.f.n., dotsent A.Xakimov", False, 12, WD_ALIGN_PARAGRAPH.CENTER, italic=True)

main, qa, total = [], [], 0
for i, sl in enumerate(prs.slides, 1):
    notes = sl.notes_slide.notes_text_frame.text.strip() if sl.has_notes_slide else ''
    t = texts(sl)
    if notes.startswith('Zaxira'): qa.append(t); continue
    title = t[1] if len(t) > 1 and i > 1 else ''
    eyebrow = t[0] if i > 1 else 'TITUL'
    words = len(notes.split()); total += words
    main.append((i, eyebrow, title, notes, words))

para(f"Taxminiy davomiyligi: {round(total / WPM)} daqiqa ({total} so'z, daqiqasiga ~{WPM} so'z). "
     "Har bir slayd yonida taxminiy vaqt ko'rsatilgan.", False, 12, color='46566A', italic=True)

for i, eb, title, notes, words in main:
    sec = round(words / WPM * 60 / 5) * 5
    p = para(f"{i}-slayd · {eb.replace(chr(10), ' ')}", True, 13, WD_ALIGN_PARAGRAPH.LEFT, '17706B')
    p.paragraph_format.space_before = Pt(10); p.paragraph_format.keep_with_next = True
    r = p.add_run(f"   (~{sec} s)"); r.font.size = Pt(11); r.font.color.rgb = RGBColor.from_string('46566A')
    if title:
        q = para(title.replace('\n', ' '), True, 14, WD_ALIGN_PARAGRAPH.LEFT); q.paragraph_format.keep_with_next = True
    para(notes)

# savol-javoblar: batafsil hisobotning 2-ilovasidan (to'liq javoblar)
import re
def uz(x):
    x = re.sub(r"([oOgG])'", lambda m: m.group(1) + 'ʻ', x)
    return x.replace("'", 'ʼ')
src = open('out/hisobot/Hisobot_3_yil_batafsil_matn.txt', encoding='utf-8').read().split('@@ILOVA')[1].split('\n')
p = para("KUTILAYOTGAN SAVOLLAR VA JAVOBLAR", True, 15, WD_ALIGN_PARAGRAPH.CENTER)
p.paragraph_format.page_break_before = True
for l in src:
    l = l.strip()
    if l.startswith('Q: '):
        q = para(uz(l[3:]), True); q.paragraph_format.keep_with_next = True; q.paragraph_format.space_before = Pt(8)
    elif l and not l.startswith(('ILOVA', '#')):
        para(uz(l))
d.save(OUT); print(OUT, total, 'soz')
