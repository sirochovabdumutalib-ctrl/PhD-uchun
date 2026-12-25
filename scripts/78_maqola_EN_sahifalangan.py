"""Xorijiy maqolaning chop etilgandagi taxminiy ko'rinishi (ikki ustunli, rasmlar joyida).
Jurnalning rasmiy maketi emas: nashriyot logotipi, DOI, sahifa raqamlari va sanalar qo'yilmaydi.
  out/nashrlar/01_Maqola_xorijiy_EN.md -> out/nashrlar/01_Maqola_xorijiy_EN_sahifalangan_korinish.pdf
Ishlatish: python3 scripts/78_maqola_EN_sahifalangan.py   (Chromium + Playwright kerak)"""
import os, re, subprocess, tempfile, glob
from PIL import Image

os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'out', 'nashrlar'))
md = open('01_Maqola_xorijiy_EN.md').read()
title = re.search(r'title: "([^"]*)"', md).group(1)
body = md.split('---', 2)[2]
# sarlavha bloki (mualliflar ... Correspondence) alohida beriladi
head, rest = body.split('# Abstract', 1)
abstract, rest = rest.split('# Résumé', 1)
resume, main = rest.split('# 1 | INTRODUCTION', 1)
main = '# 1 | INTRODUCTION' + main
resume = re.sub(r'\\\[Draft French abstract[^\n]*\n', '', resume)

tmp = tempfile.mkdtemp()
for f in glob.glob('maqola_EN/figures/Figure[1-5]*.png'):
    im = Image.open(f).convert('RGB'); im.thumbnail((2600, 2600))
    im.save(f'{tmp}/{os.path.basename(f)[:-4]}.jpg', quality=90)
main = re.sub(r'maqola_EN/figures/(\w+)\.png', lambda m: f'file://{tmp}/{m.group(1)}.jpg', main)


def html(s):
    return subprocess.run(['pandoc', '-f', 'markdown', '-t', 'html', '--mathml'], input=s,
                          capture_output=True, text=True, check=True).stdout


h_head, h_abs, h_res, h_main = map(html, (head, abstract, resume, main))
h_head = re.sub(r'<p><strong>Running title:</strong>[^<]*</p>', '', h_head)
# rasm va keng jadvallar ikki ustunni egallaydi
h_main = re.sub(r'<p>(TABLE \d+)([^<]*)</p>\s*<table', r'<div class="tbl"><p class="cap"><b>\1</b>\2</p><table', h_main)
h_main = re.sub(r'</table>\s*<p><em>Note</em>(.*?)</p>', r'</table><p class="note"><em>Note</em>\1</p></div>', h_main, flags=re.S)
h_main = re.sub(r'</table>(?!<p class="note">)(?!</div>)', '</table></div>', h_main)
h_main = re.sub(r'<p>(<img\s[^>]*>)</p>\s*<p><em>(FIGURE \d+)(.*?)</em></p>',
                r'<div class="figwrap">\1<p class="cap"><b>\2</b>\3</p></div>', h_main, flags=re.S)
css = """
@page { size: A4; margin: 18mm 15mm 18mm 15mm; }
body { font-family: 'Times New Roman', 'Liberation Serif', serif; font-size: 9.6pt; line-height: 1.32; color: #111; margin: 0; }
.band { border-top: 3px solid #1f4e79; padding-top: 6px; font: 8.5pt 'Liberation Sans', Arial, sans-serif; color: #1f4e79;
        letter-spacing: .08em; text-transform: uppercase; display: flex; justify-content: space-between; }
h1.t { font: bold 18pt/1.2 'Liberation Sans', Arial, sans-serif; margin: 10px 0 10px; color: #111; }
.head p { margin: 2px 0; font-size: 9.5pt; } .head p:first-child { font-size: 11pt; }
.abs { display: grid; grid-template-columns: 1fr 1fr; gap: 14px; background: #f1f5f9; padding: 9px 12px; margin: 12px 0 14px; font-size: 8.8pt; }
.abs h3 { font: bold 9pt 'Liberation Sans', Arial, sans-serif; text-transform: uppercase; letter-spacing: .06em; color: #1f4e79; margin: 0 0 4px; }
.abs p { margin: 0 0 5px; text-align: justify; hyphens: auto; }
.cols { column-count: 2; column-gap: 7mm; text-align: justify; hyphens: auto; }
.cols p { margin: 0; text-indent: 1.2em; } .cols h1 + p, .cols h2 + p, .cols ol + p { text-indent: 0; }
.cols h1 { font: bold 10pt 'Liberation Sans', Arial, sans-serif; color: #1f4e79; margin: 12px 0 4px; break-after: avoid; }
.cols h2 { font: italic bold 9.6pt 'Liberation Sans', Arial, sans-serif; margin: 8px 0 3px; break-after: avoid; }
.figwrap, .tbl.wide { column-span: all; margin: 8px 0 10px; break-inside: avoid; }
.figwrap img { width: 100%; display: block; }
.cap { text-indent: 0 !important; font-size: 8.5pt; margin: 4px 0 0 !important; text-align: left; }
.tbl { break-inside: avoid; margin: 8px 0 10px; font-size: 8pt; }
.tbl table { border-collapse: collapse; width: 100%; } .tbl .cap { margin: 0 0 3px !important; }
.tbl th { border-top: 1px solid #000; border-bottom: .6px solid #000; text-align: left; font-weight: bold; padding: 2px 3px; vertical-align: bottom; }
.tbl td { padding: 1.5px 3px; } .tbl tr:last-child td { border-bottom: 1px solid #000; }
.note { text-indent: 0 !important; font-size: 7.6pt; margin-top: 2px !important; }
ol { margin: 3px 0 3px 1.2em; padding: 0; } li { margin: 0 0 2px; }
.refs p { text-indent: -1.2em; padding-left: 1.2em; font-size: 8pt; text-align: left; margin: 0 0 2px; }
.cols a { color: inherit; text-decoration: none; }
"""
# keng jadvallar (5+ ustun) ham ikki ustunni egallaydi
h_main = re.sub(r'<div class="tbl">(?=(?:(?!</div>).)*?<th[^>]*>(?:(?!</tr>).)*?(?:<th[^>]*>(?:(?!</tr>).)*?){4})',
                '<div class="tbl wide">', h_main, flags=re.S)
h_main = h_main.replace('<h1 id="references">REFERENCES</h1>', '<h1 id="references">REFERENCES</h1><div class="refs">') + '</div>'
doc = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>{css}</style></head><body>
<div class="band"><span>Research Article</span><span>Taxminiy ko'rinish — jurnal maketi emas</span></div>
<h1 class="t">{title}</h1><div class="head">{h_head}</div>
<div class="abs"><div><h3>Abstract</h3>{h_abs}</div><div><h3>Résumé</h3>{h_res}</div></div>
<div class="cols">{h_main}</div></body></html>"""
open(f'{tmp}/a.html', 'w').write(doc)
out = os.path.abspath('01_Maqola_xorijiy_EN_sahifalangan_korinish.pdf')
js = f"""const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage();
await p.goto('file://{tmp}/a.html');await p.waitForLoadState('networkidle');
await p.pdf({{path:'{out}',format:'A4',printBackground:true,displayHeaderFooter:true,
headerTemplate:'<div style="font-size:7pt;width:100%;padding:0 15mm;color:#666;font-family:Arial">SIROCHOV ET AL.</div>',
footerTemplate:'<div style="font-size:7.5pt;width:100%;text-align:center;color:#666;font-family:Arial"><span class=pageNumber></span></div>',
margin:{{top:'18mm',bottom:'16mm',left:'15mm',right:'15mm'}}}});await b.close();}})();"""
open(f'{tmp}/r.js', 'w').write(js)
subprocess.run(['node', f'{tmp}/r.js'], check=True)
print(out, round(os.path.getsize(out) / 1e6, 1), 'MB')
