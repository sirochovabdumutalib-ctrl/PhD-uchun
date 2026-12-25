"""Xorijiy maqola Word fayli: out/nashrlar/01_Maqola_xorijiy_EN.md -> .docx.
Word ichiga rasmlarning yengil (2400 px) nusxalari qo'yiladi; jurnalga yuborish uchun 600 dpi PNG va PDF
out/nashrlar/maqola_EN/figures/ da qoladi.  Ishlatish: python3 scripts/77_maqola_EN_docx.py"""
import os, re, glob, shutil, subprocess, tempfile
from PIL import Image
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'out', 'nashrlar'))
tmp = tempfile.mkdtemp(); os.makedirs(f'{tmp}/maqola_EN/figures')
for f in glob.glob('maqola_EN/figures/*.png'):
    im = Image.open(f).convert('RGB'); im.thumbnail((2400, 2400)); im.save(f'{tmp}/{f[:-4]}.jpg', dpi=(300, 300), quality=92)
open(f'{tmp}/01_Maqola_xorijiy_EN.md', 'w').write(re.sub(r'(maqola_EN/figures/\w+)\.png', r'\1.jpg', open('01_Maqola_xorijiy_EN.md').read()))
subprocess.run(['pandoc', '01_Maqola_xorijiy_EN.md', '-o', os.path.abspath('01_Maqola_xorijiy_EN.docx'), '--resource-path=.'], cwd=tmp, check=True)
shutil.rmtree(tmp)
print('docx:', round(os.path.getsize('01_Maqola_xorijiy_EN.docx') / 1e6, 1), 'MB')
