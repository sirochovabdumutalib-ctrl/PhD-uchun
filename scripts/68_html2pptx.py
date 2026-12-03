"""Slides deck (HTML bo'limlar) -> tahrirlanadigan PPTX: matn qutilari, jadvallar, rasmlar, ma'ruzachi izohlari.
Foydalanish: python3 html2pptx.py <deck_root> <render.js> <scratchpad> <chiqish.pptx>"""
import sys, os, re, json, math
from bs4 import BeautifulSoup
from PIL import Image
from pptx import Presentation
from pptx.util import Emu, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

root, renderjs, sp, out = sys.argv[1:5]
C = dict(dark='13293D', light='F6F4EE', panel='EAE6DA', ink='1F2D3A', soft='46566A', teal='17706B', orange='B85F12', pale='C9D6DF', gold='E9A35E', white='FFFFFF')
SERIF, SANS = 'Cambria', 'Calibri'
B = dict(re.findall(r"'([0-9a-f]{32})':\s*'([^']+)'", open(renderjs).read()))
px = lambda v: Emu(int(v * 6350))
rgb = lambda k: RGBColor.from_string(C.get(k, k))

prs = Presentation(); prs.slide_width = px(1920); prs.slide_height = px(1080)
BL = prs.slide_layouts[6]

def lines(text, w, size, serif=False):
    cw = size * (0.52 if serif else 0.48)
    per = max(1, int(w / cw)); n = 0
    for part in text.split('\n'): n += max(1, math.ceil(len(part) / per))
    return n

def tbox(sl, x, y, w, h, runs, size, color, serif=False, bold=False, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, spacing=1.15):
    tb = sl.shapes.add_textbox(px(x), px(y), px(w), px(h)); tf = tb.text_frame; tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0; tf.vertical_anchor = anchor
    p = tf.paragraphs[0]; p.alignment = align; p.line_spacing = spacing
    r = p.add_run(); r.text = runs; f = r.font; f.size = Pt(size * 0.5); f.bold = bold; f.color.rgb = rgb(color); f.name = SERIF if serif else SANS
    return tb

def rect(sl, x, y, w, h, fill, rounded=True):
    s = sl.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE if rounded else MSO_SHAPE.RECTANGLE, px(x), px(y), px(w), px(h))
    s.fill.solid(); s.fill.fore_color.rgb = rgb(fill); s.line.fill.background(); s.shadow.inherit = False
    if rounded: s.adjustments[0] = 0.04
    return s

def picture(sl, src, x, y, w, h):
    m = re.search(r'([0-9a-f]{32})', src); f = os.path.join(sp, B[m.group(1)])
    rect(sl, x, y, w, h, 'white')
    iw, ih = Image.open(f).size; s = min(w / iw, h / ih); dw, dh = iw * s, ih * s
    sl.shapes.add_picture(f, px(x + (w - dw) / 2), px(y + (h - dh) / 2), px(dw), px(dh))

def txt(el): return re.sub(r'\s+', ' ', el.get_text(' ', strip=True)) if el else ''

order = json.load(open(os.path.join(root, 'project/deck.json'), encoding='utf-8'))['order']
for name in order:
    sec = BeautifulSoup(open(os.path.join(root, f'project/slides/{name}.html'), encoding='utf-8').read(), 'html.parser').section
    cls = sec.get('class', []); dark = 'dark' in cls
    sl = prs.slides.add_slide(BL)
    bg = sl.background.fill; bg.solid(); bg.fore_color.rgb = rgb('dark' if dark else 'light')
    aside = sec.find('aside')
    if aside: sl.notes_slide.notes_text_frame.text = txt(aside)
    eb = sec.find('p', class_='eyebrow')
    if 'cover' in cls:
        tbox(sl, 128, 128, 1664, 40, txt(eb).upper(), 24, 'gold', bold=True)
        h1 = sec.find('h1') or sec.find('h2'); sub = sec.find('p', class_='sub')
        tbox(sl, 128, 330, 1600, 280, txt(h1), 72, 'light', serif=True, bold=True, anchor=MSO_ANCHOR.BOTTOM)
        if sub: tbox(sl, 128, 625, 1600, 50, txt(sub), 36, 'pale')
        meta = sec.find('div', class_='meta')
        if meta:
            who = meta.find('p', class_='who'); ps = [p for p in meta.find_all('p') if p is not who]
            if who: tbox(sl, 128, 890, 900, 46, txt(who), 36, 'light', bold=True)
            left = [p for p in ps if p.find_parent('div') is not meta]; right = [p for p in ps if p.find_parent('div') is meta]
            if left: tbox(sl, 128, 940, 900, 40, ' '.join(txt(p) for p in left), 28, 'pale')
            if right: tbox(sl, 1000, 940, 792, 40, ' '.join(txt(p) for p in right), 28, 'pale', align=PP_ALIGN.RIGHT)
        continue
    y = 128
    if eb: tbox(sl, 128, y, 1664, 34, txt(eb).upper(), 24, 'gold' if dark else 'teal', bold=True); y += 52
    h2 = sec.find('h2')
    split = sec.find('div', class_='split') or sec.find('div', class_='chart')
    tw = 760 if (split and split.find('h2')) else 1664
    if h2 and not (split and split.find('h2')):
        n = lines(txt(h2), 1664, 60, True); tbox(sl, 128, y, 1664, n * 68, txt(h2), 60, 'light' if dark else 'dark', serif=True, bold=True); y += n * 68 + 36
    pn = sec.find('p', class_='pageno')
    if pn: tbox(sl, 1592, 1000, 200, 30, txt(pn), 24, 'pale' if dark else 'soft', align=PP_ALIGN.RIGHT)
    src = sec.find('p', class_='src')
    if src: tbox(sl, 128, 1000, 1300, 40, txt(src), 24, 'pale' if dark else 'soft')

    def facts_block(fx, fy, fw, facts, extra_title=None):
        if extra_title is not None:
            n = lines(txt(extra_title), fw, 60, True); tbox(sl, fx, fy, fw, n * 68, txt(extra_title), 60, 'dark', serif=True, bold=True); fy += n * 68 + 30
        for f in facts:
            num, lbl = f.find('p', class_='num'), f.find('p', class_='lbl')
            nl = lines(txt(lbl), fw - 30, 26); h = 52 + nl * 36
            bar = sl.shapes.add_shape(MSO_SHAPE.RECTANGLE, px(fx), px(fy), px(6), px(h)); bar.fill.solid()
            bar.fill.fore_color.rgb = rgb('orange' if 'warn' in f.get('class', []) else 'teal'); bar.line.fill.background()
            tbox(sl, fx + 30, fy, fw - 30, 50, txt(num), 44, 'dark', serif=True, bold=True)
            tbox(sl, fx + 30, fy + 52, fw - 30, nl * 36, txt(lbl), 26, 'soft', spacing=1.1)
            fy += h + 24
        return fy

    if split is not None:
        img = split.find('img'); short = 'short' in split.get('class', [])
        if 'chart' in split.get('class', []):
            picture(sl, img['src'], 128, y, 1180, 590)
            facts_block(1356, y, 436, split.find_all('div', class_='fact'))
        else:
            h = 540 if short else 690
            picture(sl, img['src'], 944, y if not split.find('h2') else 180, 848, h)
            con = split.find('div', class_='contrast')
            if con:
                cy = y
                for d in con.find_all('div', recursive=False):
                    cn = d.find('p', class_='cnum'); ds = [p for p in d.find_all('p') if p is not cn]
                    tbox(sl, 128, cy, 760, 170, txt(cn), 140, 'gold' if 'o' in cn.get('class', []) else 'light', serif=True, bold=True, anchor=MSO_ANCHOR.BOTTOM); cy += 190
                    tbox(sl, 128, cy, 760, 90, ' '.join(txt(p) for p in ds), 32, 'pale'); cy += 110
            else:
                facts_block(128, y if not split.find('h2') else 180, 760, split.find_all('div', class_='fact'), split.find('h2'))
        continue
    cards = sec.find('div', class_='cards') or sec.find('div', class_='cards3')
    if cards is not None:
        items = cards.find_all('div', class_='card'); cols = 3 if 'cards3' in cards.get('class', []) else 2
        rows = math.ceil(len(items) / cols); gap = 28; cw = (1664 - gap * (cols - 1)) / cols; ch = (960 - y - gap * (rows - 1)) / rows
        for i, c in enumerate(items):
            cx, cy = 128 + (i % cols) * (cw + gap), y + (i // cols) * (ch + gap); acc = 'accent' in c.get('class', [])
            rect(sl, cx, cy, cw, ch, 'dark' if acc else 'panel')
            iy = cy + 30
            for p in c.find_all('p'):
                k = p.get('class', [])
                if 'tag' in k: tbox(sl, cx + 36, iy, cw - 72, 32, txt(p), 24, 'gold' if acc else 'teal', bold=True); iy += 42
                elif 'big' in k: tbox(sl, cx + 36, iy, cw - 72, 62, txt(p), 52, 'light' if acc else 'dark', serif=True, bold=True); iy += 70
                else:
                    n = lines(txt(p), cw - 72, 28); tbox(sl, cx + 36, iy, cw - 72, n * 40, txt(p), 28, 'pale' if acc else 'ink'); iy += n * 40 + 8
        continue
    lst = sec.find('div', class_='list')
    if lst is not None:
        for li in lst.find_all('div', class_='li'):
            n_, p_ = li.find('p', class_='n'), [p for p in li.find_all('p') if 'n' not in p.get('class', [])]
            t = ' '.join(txt(p) for p in p_); nl = lines(t, 1568, 38)
            tbox(sl, 128, y, 72, 56, txt(n_), 48, 'teal', serif=True, bold=True)
            tbox(sl, 224, y, 1568, nl * 52, t, 38, 'ink'); y += nl * 52 + 40
        continue
    tab = sec.find('table')
    if tab is not None:
        trs = tab.find_all('tr'); ncol = len(trs[0].find_all(['th', 'td']))
        fs = int(re.search(r'font-size:\s*(\d+)', tab.get('style', '') or 'font-size:28').group(1)) if tab.get('style') else 28
        rh = int(fs * 1.9); gt = sl.shapes.add_table(len(trs), ncol, px(128), px(y), px(1664), px(rh * len(trs))).table
        ws = []
        for th in trs[0].find_all(['th', 'td']):
            m = re.search(r'width:\s*(\d+)%', th.get('style', '')); ws.append(int(m.group(1)) if m else None)
        free = 100 - sum(w for w in ws if w); nfree = sum(1 for w in ws if not w) or 1
        ws = [w or free / nfree for w in ws]
        for j, w in enumerate(ws): gt.columns[j].width = px(1664 * w / 100)
        for i, tr in enumerate(trs):
            for j, cell in enumerate(tr.find_all(['th', 'td'])):
                c = gt.cell(i, j); c.fill.solid(); c.fill.fore_color.rgb = rgb('panel' if i == 0 else 'light')
                c.margin_left = c.margin_right = px(10); c.margin_top = c.margin_bottom = px(4)
                tf = c.text_frame; tf.word_wrap = True; p = tf.paragraphs[0]; r = p.add_run(); r.text = txt(cell)
                st = cell.get('style', '')
                if 'right' in st: p.alignment = PP_ALIGN.RIGHT
                r.font.size = Pt(fs * 0.5); r.font.name = SANS; r.font.bold = (i == 0)
                r.font.color.rgb = rgb('orange' if 'B85F12' in st else 'ink')
        y += rh * len(trs) + 30
        for p in sec.find_all('p', recursive=False):
            if not p.get('class'):
                tbox(sl, 128, y, 1664, 80, txt(p), 28, 'soft')
        continue
prs.save(out); print('slaydlar:', len(prs.slides))
