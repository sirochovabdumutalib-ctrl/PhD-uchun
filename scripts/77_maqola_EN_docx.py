"""Xorijiy maqola (Irrigation and Drainage, Wiley/ICID) uchun yuborish fayllari.
  out/nashrlar/01_Maqola_xorijiy_EN.md  ->  01_Maqola_xorijiy_EN.docx (rasmlar ichida, ko'rib chiqish nusxasi)
                                            maqola_EN/submission/Manuscript.docx (rasmsiz, qator raqamli)
                                            maqola_EN/submission/Figure*.tif (600 dpi, LZW)
Times New Roman 12, 1,5 interval, uzluksiz qator raqamlari, sahifa raqami.
Ishlatish: python3 scripts/77_maqola_EN_docx.py"""
import os, re, glob, shutil, subprocess, tempfile
from PIL import Image
from docx import Document
from docx.shared import Pt, RGBColor
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'out', 'nashrlar'))
SRC = '01_Maqola_xorijiy_EN.md'
SUB = 'maqola_EN/submission'
os.makedirs(SUB, exist_ok=True)


def style(path):
    d = Document(path)
    ids = {'Normal', 'BodyText', 'FirstParagraph', 'Compact', 'Title', 'Subtitle',
           'Heading1', 'Heading2', 'Heading3', 'ImageCaption', 'TableCaption', 'Bibliography'}
    for s in d.styles:
        if s.style_id not in ids:
            continue
        name = s.style_id.replace('Heading', 'Heading ')
        s.font.name = 'Times New Roman'
        rf = s.element.get_or_add_rPr().get_or_add_rFonts()
        for k in ('asciiTheme', 'hAnsiTheme', 'eastAsiaTheme', 'cstheme'):
            rf.attrib.pop(qn('w:' + k), None)
        for k in ('ascii', 'hAnsi', 'eastAsia', 'cs'):
            rf.set(qn('w:' + k), 'Times New Roman')
        if name.startswith('Heading') or name in ('Title', 'Subtitle'):
            s.font.color.rgb = RGBColor(0, 0, 0)
            c = s.element.rPr.find(qn('w:color'))
            for k in ('themeColor', 'themeShade', 'themeTint'):
                c.attrib.pop(qn('w:' + k), None)
            s.font.size = Pt({'Title': 14, 'Subtitle': 11}.get(name, 12))
            s.font.bold = name != 'Subtitle'
        else:
            s.font.size = Pt(12)
            s.paragraph_format.line_spacing = 1.5
    sect = d.sections[0]
    ln = OxmlElement('w:lnNumType')
    ln.set(qn('w:countBy'), '1'); ln.set(qn('w:restart'), 'continuous'); ln.set(qn('w:distance'), '284')
    sect._sectPr.append(ln)
    p = sect.footer.paragraphs[0]; p.alignment = 1
    r = p.add_run()
    for tag, txt in (('begin', None), (None, 'PAGE'), ('end', None)):
        if tag:
            e = OxmlElement('w:fldChar'); e.set(qn('w:fldCharType'), tag)
        else:
            e = OxmlElement('w:instrText'); e.set(qn('xml:space'), 'preserve'); e.text = txt
        r._r.append(e)
    d.save(path)


tmp = tempfile.mkdtemp(); os.makedirs(f'{tmp}/maqola_EN/figures')
for f in glob.glob('maqola_EN/figures/*.png'):
    im = Image.open(f).convert('RGB')
    im.save(f'{SUB}/{os.path.basename(f)[:-4]}.tif', dpi=(600, 600), compression='tiff_lzw')
    im.thumbnail((2400, 2400)); im.save(f'{tmp}/{f[:-4]}.jpg', dpi=(300, 300), quality=92)
md = open(SRC).read()
open(f'{tmp}/review.md', 'w').write(re.sub(r'(maqola_EN/figures/\w+)\.png', r'\1.jpg', md))
# Yuborish nusxasi: rasmlar o'rnida faqat izoh qoladi; rasm izohlari oxirida ro'yxat bo'lib keladi
caps = re.findall(r'!\[\]\([^)]*\)\n\n(\*FIGURE [^\n]*\*)', md)
sub = re.sub(r'!\[\]\([^)]*\)\n\n\*FIGURE [^\n]*\*\n', '', md)
sub = re.sub(r'subtitle: "[^"]*"', 'subtitle: "Research Article"', sub)
sub = sub.rstrip() + '\n\n# FIGURE LEGENDS\n\n' + '\n\n'.join(c.strip('*') for c in caps) + '\n'
open(f'{tmp}/sub.md', 'w').write(sub)
for src, out in (('review.md', '01_Maqola_xorijiy_EN.docx'), ('sub.md', f'{SUB}/Manuscript.docx')):
    subprocess.run(['pandoc', src, '-o', os.path.abspath(out), '--resource-path=.'], cwd=tmp, check=True)
    style(out)
shutil.rmtree(tmp)
print('docx:', round(os.path.getsize('01_Maqola_xorijiy_EN.docx') / 1e6, 1), 'MB;',
      'Manuscript:', round(os.path.getsize(f'{SUB}/Manuscript.docx') / 1e3), 'kB;',
      'TIFF:', len(glob.glob(f'{SUB}/*.tif')))
