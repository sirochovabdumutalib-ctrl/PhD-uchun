"""3 yillik hisobot taqdimoti (batafsil hisobot asosida), muallif shabloni uslubida.
Shablon: out/hisobot/Hisobot_taqdimoti_yakuniy.pptx (master va bezaklar olinadi, slaydlar o'chiriladi).
Natija: out/hisobot/Hisobot_taqdimoti_batafsil_Sirochov_A.pptx
Foydalanish: python3 scripts/71_hisobot_taqdimot.py"""
import re, copy, math
from PIL import Image
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

TPL = 'out/hisobot/Hisobot_taqdimoti_yakuniy.pptx'
OUT = 'out/hisobot/Hisobot_taqdimoti_batafsil_Sirochov_A.pptx'
COL = dict(dark='13293D', light='F6F4EE', panel='EAE6DA', ink='1F2D3A', soft='46566A',
           teal='17706B', red='C00000', pale='C9D6DF', gold='E9A35E', white='FFFFFF')
SERIF, SANS = 'Cambria', 'Calibri'
X0, W0 = 0.89, 11.55          # chap chegara va kontent kengligi (dyuym)


def uz(s):
    s = re.sub(r"([oOgG])'", lambda m: m.group(1) + 'ʻ', s)
    return s.replace("'", 'ʼ')


rgb = lambda k: RGBColor.from_string(COL.get(k, k))

prs = Presentation(TPL)
# eski slaydlarni o'chirish (master/shablon saqlanadi)
sld = prs.slides._sldIdLst
for s in list(sld):
    prs.part.drop_rel(s.rId); sld.remove(s)
BL = prs.slide_layouts[6]
# shablonning izohlar masterida matn joyi yo'q: standart masterdagi joylar ko'chiriladi
nm_el = prs.part.notes_master_part._element
if not nm_el.xpath('.//p:ph[@type="body"]'):
    dflt_el = Presentation().part.notes_master_part._element
    old = nm_el.cSld.spTree; old.getparent().replace(old, copy.deepcopy(dflt_el.cSld.spTree))
N = [0]


def new(dark=False, notes=''):
    sl = prs.slides.add_slide(BL)
    bg = sl.background.fill; bg.solid(); bg.fore_color.rgb = rgb('dark' if dark else 'light')
    if notes: sl.notes_slide.notes_text_frame.text = uz(notes)
    N[0] += 1
    return sl


def text(sl, x, y, w, h, s, size=18, color='ink', bold=False, serif=False, align=PP_ALIGN.LEFT,
         anchor=MSO_ANCHOR.TOP, spacing=1.05):
    tb = sl.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h)); tf = tb.text_frame
    tf.word_wrap = True; tf.vertical_anchor = anchor
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    for k, line in enumerate(s.split('\n')):
        p = tf.paragraphs[0] if k == 0 else tf.add_paragraph()
        p.alignment = align; p.line_spacing = spacing
        for part in re.split(r'(\*\*.+?\*\*)', line):
            if not part: continue
            b = part.startswith('**')
            r = p.add_run(); r.text = uz(part[2:-2] if b else part)
            f = r.font; f.size = Pt(size); f.bold = bold or b; f.color.rgb = rgb(color)
            f.name = SERIF if serif else SANS
    return tb


def rect(sl, x, y, w, h, fill, rounded=True):
    s = sl.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE if rounded else MSO_SHAPE.RECTANGLE,
                            Inches(x), Inches(y), Inches(w), Inches(h))
    s.fill.solid(); s.fill.fore_color.rgb = rgb(fill); s.line.fill.background(); s.shadow.inherit = False
    if rounded: s.adjustments[0] = 0.05
    return s


def header(sl, eyebrow, title, tsize=28):
    text(sl, X0, 0.55, W0, 0.3, eyebrow.upper(), 14, 'teal', bold=True)
    text(sl, X0, 0.88, W0, 1.0, title, tsize, 'dark', bold=True, serif=True)
    text(sl, 11.06, 6.95, 1.39, 0.3, str(N[0]), 14, 'soft', align=PP_ALIGN.RIGHT)


def card(sl, x, y, w, h, label, big, body, red=False, bsize=16, bigsize=24):
    rect(sl, x, y, w, h, 'red' if red else 'panel')
    text(sl, x + 0.22, y + 0.17, w - 0.44, 0.3, label, 15, 'gold' if red else 'teal', bold=True)
    dy = 0.5
    if big:
        text(sl, x + 0.22, y + 0.47, w - 0.44, 0.45, big, bigsize, 'light' if red else 'dark', bold=True, serif=True)
        dy = 0.47 + bigsize / 72 * 1.25
    text(sl, x + 0.22, y + dy, w - 0.44, h - dy - 0.1, body, bsize, 'pale' if red else 'ink')


def grid(sl, items, cols, y0=2.05, h_total=4.75, gap=0.2, x0=X0, w_total=W0, **kw):
    rows = (len(items) + cols - 1) // cols
    w = (w_total - gap * (cols - 1)) / cols; h = (h_total - gap * (rows - 1)) / rows
    for k, it in enumerate(items):
        r, c = divmod(k, cols)
        card(sl, x0 + c * (w + gap), y0 + r * (h + gap), w, h, *it, **kw)


def picture(sl, f, x, y, w, h):
    path = f'figures/{f}'
    iw, ih = Image.open(path).size; s = min(w / iw, h / ih); dw, dh = iw * s, ih * s
    rect(sl, x, y, w, h, 'white')
    sl.shapes.add_picture(path, Inches(x + (w - dw) / 2), Inches(y + (h - dh) / 2), Inches(dw), Inches(dh))


def stats(sl, items, x=X0, y=2.1, w=4.3, gap=0.18, big=24, small=15):
    """Chap ustundagi raqamli ko'rsatkichlar: (katta son, izoh)."""
    for b, s in items:
        rect(sl, x, y + 0.05, 0.06, 0.85, 'teal', rounded=False)
        text(sl, x + 0.2, y, w - 0.2, 0.45, b, big, 'dark', bold=True, serif=True)
        n = max(1, len(uz(s)) // 40 + 1)
        text(sl, x + 0.2, y + big / 72 * 1.3, w - 0.2, 0.3 * n, s, small, 'soft')
        y += big / 72 * 1.3 + 0.26 * n + gap


def bullets(sl, items, x=X0, y=2.05, w=W0, size=18, gap=0.12, num=True, color='ink'):
    for k, it in enumerate(items, 1):
        n = max(1, math.ceil(len(uz(it)) * size * 0.0068 / (w - (0.5 if num else 0))))
        if num: text(sl, x, y, 0.45, 0.4, str(k), size, 'teal', bold=True)
        text(sl, x + (0.5 if num else 0), y, w - (0.5 if num else 0), 0.33 * n, it, size, color)
        y += size / 72 * 1.22 * n + gap
    return y


def table(sl, rows, x, y, w, ws, size=13, head='dark', rowh=0.4):
    t = sl.shapes.add_table(len(rows), len(rows[0]), Inches(x), Inches(y), Inches(w), Inches(rowh * len(rows))).table
    tot = sum(ws)
    for k, cw in enumerate(ws): t.columns[k].width = Inches(w * cw / tot)
    for a, row in enumerate(rows):
        for b, v in enumerate(row):
            c = t.cell(a, b); c.fill.solid()
            c.fill.fore_color.rgb = rgb(head if a == 0 else ('white' if a % 2 else 'panel'))
            c.margin_left = c.margin_right = Inches(0.08); c.margin_top = c.margin_bottom = Inches(0.04)
            tf = c.text_frame; tf.word_wrap = True; p = tf.paragraphs[0]
            r = p.add_run(); r.text = uz(v); f = r.font; f.size = Pt(size); f.name = SANS
            f.bold = a == 0 or b == 0; f.color.rgb = rgb('light' if a == 0 else 'ink')
    return t


# =============== 1. TITUL ===============
sl = new(True, "Assalomu alaykum, hurmatli komissiya a'zolari! Men tayanch doktoranturada o'qish davrida "
         "«GAT texnologiyalari asosida meliorativ tizimlar samaradorligi va ishonchliligini ta'minlash» mavzusi "
         "bo'yicha bajargan ishlarim haqida hisobot beraman. Ilmiy rahbarim — t.f.n., dotsent A.Xakimov.")
text(sl, X0, 0.9, W0, 0.3, "TAYANCH DOKTORANTNING UCH YILLIK HISOBOTI · 05.09.06 – GIDROTEXNIKA VA MELIORATSIYA QURILISHI", 12, 'gold', bold=True)
text(sl, X0, 2.1, 10.6, 2.0, "GAT texnologiyalari asosida meliorativ tizimlar samaradorligi va ishonchliligini ta'minlash", 36, 'light', bold=True, serif=True)
text(sl, X0, 4.25, 10.6, 0.4, "Andijon viloyati Marhamat tumani misolida", 20, 'pale')
text(sl, X0, 5.75, 6.0, 0.35, "Sirochov Abdumutalib Muqumjon o'g'li", 18, 'light', bold=True)
text(sl, X0, 6.15, 6.0, 0.3, "Ilmiy rahbar: t.f.n., dotsent A.Xakimov", 14, 'pale')
text(sl, 6.9, 6.15, 4.6, 0.3, "Andijon qishloq xo'jaligi va agrotexnologiyalar instituti · 2026", 14, 'pale', align=PP_ALIGN.RIGHT)

# =============== 2. DOLZARBLIK ===============
sl = new(notes="Respublikada 142,9 ming km kollektor-drenaj tarmog'i bor, ularning ko'pchiligi o'tgan asr o'rtalarida qurilgan. "
         "Marhamatda 90 ta kollektorning uzunlik bo'yicha 90 foizi 50 yildan eski, 2017–2020-yillarda ta'mirga 48,2 mlrd so'm sarflangan. "
         "Lekin ikki muammo bor: ta'mir natijasi ish hajmi bilan o'lchanadi, monitoring ma'lumotlarining to'g'riligi esa tekshirilmaydi. "
         "Bundan tashqari tumanda drenaj tarmog'ining raqamli xaritasi yo'q edi.")
header(sl, "Dolzarblik", "Tarmoq eskirgan, ta'mirga katta mablag' sarflanadi, lekin natija o'lchanmaydi")
grid(sl, [
    ("Respublikada", "142,9 ming km", "kollektor-drenaj tarmog'i (PF-6024, 2020–2030 konsepsiya); sho'rlangan yerlar dunyoda 1 381 mln ga"),
    ("Marhamat tumani", "90 kollektor", "265,8 km; uzunlik bo'yicha 90 foizi 50 yildan eski, 1980-yillardan keyin yangi kollektor qurilmagan"),
    ("Xarajat", "48,2 mlrd so'm", "2017–2020-yillarda kollektorlar ta'miriga sarflangan (2026-yil narxlarida)"),
    ("Muammo", "", "Ta'mir natijasi bajarilgan hajm bilan o'lchanadi; monitoring ma'lumotlarining ~15 foizi haqiqiy o'lchovni aks ettirmaydi; tarmoqning raqamli xaritasi yo'q edi", True),
], 2)

# =============== 3. MAQSAD VA VAZIFALAR ===============
sl = new(notes="Maqsad — GAT asosida monitoring ma'lumotlarining ishonchliligini baholash, sathning o'zgarishi va drenaj tarmog'iga bog'liqligini "
         "aniqlash, tizim ishonchliligi va ta'mir samarasini baholash, shu asosda tavsiyalar berish. Sakkizta vazifa qo'yildi; "
         "har biri adabiyotlar tahlilida topilgan to'rtta ochiq masaladan biriga javob beradi.")
header(sl, "Maqsad va vazifalar", "Avval ma'lumotlar ishonchliligi, keyin tizim ishonchliligi")
text(sl, X0, 1.85, W0, 0.7, "**Maqsad:** GAT asosida monitoring ma'lumotlarining ishonchliligini baholash, sizot suvi sathining o'zgarishi va drenaj tarmog'iga bog'liqligini aniqlash, tizim ishonchliligi va ta'mir samarasini baholash, tavsiyalar ishlab chiqish.", 16, 'ink')
vz = ["Mavjud baholash usullarini tahlil qilish, ochiq masalalarni aniqlash",
      "Kadastr va xaritalar asosida GAT bazasini yaratish, aniqligini baholash",
      "Monitoring ma'lumotlarini tekshirish tartibi; 2009–2025 ma'lumotlari, 14 tuman bilan solishtirish",
      "Sathning yillar, mavsumlar va hududlar bo'yicha o'zgarishi; xavfli hududlar",
      "Sathning drenaj tarmog'i, kanallar va relyefga bog'liqligi (har bir quduq)",
      "Ishonchlilik ko'rsatkichlari; drenaj modulini suv balansi bo'yicha hisoblash",
      "Ta'mirning sathga ta'siri, haqiqiy narxi, xarajatlar taqsimoti",
      "Monitoring, ta'mir samarasini o'lchash va ustuvorlik bo'yicha tavsiyalar"]
for k, v in enumerate(vz):
    c, r = divmod(k, 4); x = X0 + c * 5.85; y = 2.75 + r * 1.0
    rect(sl, x, y, 5.65, 0.88, 'panel')
    text(sl, x + 0.15, y + 0.1, 0.4, 0.6, str(k + 1), 22, 'teal', bold=True, serif=True)
    text(sl, x + 0.6, y + 0.12, 4.9, 0.7, v, 15, 'ink', anchor=MSO_ANCHOR.MIDDLE)

# =============== 4. OBYEKT ===============
sl = new(notes="Tadqiqot obyekti — Marhamat tumani meliorativ tizimi: 90 ta kollektor, 332 ta ichki zovur, sakkiz massivdagi 188 ta kuzatuv qudug'i. "
         "Tumanda 455 ta inshoot bor, lekin suv o'lchash inshooti atigi oltita, shuning uchun tarmoq ishini amalda faqat sizot sathi orqali baholash mumkin. "
         "Iqlim qurg'oqchil: yog'in 323 mm, bug'lanuvchanlik 1 185 mm. Solishtirish uchun viloyatning 14 tumanidagi 1 973 ta quduq olindi.")
header(sl, "Tadqiqot obyekti", "Marhamat tumani: sakkizta massiv, 188 ta kuzatuv qudug'i")
stats(sl, [("90 kollektor · 265,8 km", "332 ta xo'jalik ichki zovuri (370,7 km), 91,7 km yopiq drenaj"),
           ("188 quduq", "8 massiv; 2009–2025-yillarda 80 636 ta o'lchov; quduq chuqurligi medianasi 3,2 m"),
           ("455 inshoot", "shundan suv o'lchash inshootlari atigi 6 ta"),
           ("323 / 1 185 mm", "yillik yog'in va bug'lanuvchanlik; sath iyul–avgustda eng sayoz"),
           ("14 tuman", "solishtirish uchun: 1 973 quduq, 914 169 o'lchov")], w=4.6, big=21, small=14, gap=0.1)
picture(sl, 'map1_location.png', 5.75, 1.85, 6.6, 5.0)

# =============== 5. AVVALGI TADQIQOTLAR ===============
sl = new(notes="Mavzu bo'yicha 139 ta manba o'rganildi. Yetti yo'nalish ajratildi. Har birida kuchli usullar bor, lekin ochiq masala qolgan: "
         "drenaj nazariyasi loyiha holatini ko'rsatadi, monitoring ko'rsatkichlari ma'lumotni to'g'ri deb oladi, ishonchlilik nazariyasi uchun "
         "nosozliklar hisobi yo'q, xaritalashda drenaj tarmog'i fon bo'lib qoladi, trend tahlili tarmoq o'zgarishini hisobga olmaydi, "
         "ma'lumot sifati meliorativ adabiyotda kam yoritilgan, ta'mir samarasi esa kuzatuv quduqlari bilan o'lchanmagan.")
header(sl, "I bob · Adabiyotlar tahlili (139 manba)", "Yetti yo'nalish: nima qilingan va nima ochiq qolgan", 26)
table(sl, [["Yo'nalish", "Mualliflar", "Ochiq qolgan masala"],
           ["Drenaj nazariyasi, loyihalash", "Kostyakov, Averyanov, Aydarov, Hooghoudt, Ritzema, Skaggs", "Loyiha holati, 50–60 yildan keyingi haqiqiy holat emas"],
           ["Monitoring ko'rsatkichlari", "Ikromov, Barayev, Yusupov, Duxovniy, Kenjabayev", "Ma'lumotni tekshirish qoidalari yo'q"],
           ["Tizim ishonchliligi", "Mirtsxulava; Bos, Burton, Molden; Vlotman", "Nosozliklar va ta'mirlar hisobi yuritilmaydi"],
           ["GAT va geostatistika", "Burrough, Goovaerts, Ibrakhimov, Kulmatov", "Tarmoq xaritada fon; kriging sayoz joylarni ko'rsatadimi?"],
           ["Ko'p yillik o'zgarish", "Mann, Kendall, Sen, Hamed, Hamidov", "Kuzatuv tarmog'i o'zgarishi hisobga olinmaydi"],
           ["Ma'lumot sifati", "WMO; Pettitt, Alexandersson", "Quruq quduq («kesilgan» qiymat) yoritilmagan"],
           ["Ta'mir samarasi", "Tilekeyev, Kirbasheva («farqlar farqi»)", "Kollektor ta'miri va sizot sathiga qo'llanilmagan"]],
      X0, 1.85, W0, [2.9, 4.4, 4.25], size=13, rowh=0.6)

# =============== 6. 4 OCHIQ MASALA ===============
sl = new(notes="Tahlil natijasida to'rtta hal etilmagan masala aniqlandi va tadqiqot shularga qaratildi. Eng asosiy qoida: barcha yondashuvlar "
         "ma'lumotni to'g'ri deb oladi; ma'lumot tekshirilmasa, eng yaxshi usul ham noto'g'ri xulosa beradi. Shuning uchun ma'lumotlar "
         "ishonchliligi alohida, birinchi bosqich sifatida baholandi.")
header(sl, "I bob · Ilmiy masala", "To'rtta hal etilmagan masala va ularning dissertatsiyada hal etilishi", 26)
grid(sl, [("1. Ma'lumotlar ishonchliligi", "", "Qoidalar va son ko'rsatkichi yo'q → **3 tekshiruv qoidasi, quruq quduqni aniqlash** (2.3-§)"),
          ("2. Raqamli xaritasi yo'q hudud", "", "GAT bazasini tiklash usuli yo'q → **quduqlar tayanch nuqta, xato 1,9 m** (2.2-§)"),
          ("3. Sath va drenaj tarmog'i", "", "Har bir quduq bo'yicha o'rganilmagan → **masofa va zichlik, 0,8–1,0 km** (3.3-§)"),
          ("4. Ta'mir samarasi", "", "Monitoring bilan o'lchanmagan → **solishtirish usuli, ≈95 quduq kerak** (3.5-§)")],
     2, y0=1.95, h_total=3.55, bsize=16)
rect(sl, X0, 5.7, W0, 1.1, 'red')
text(sl, X0 + 0.25, 5.8, W0 - 0.5, 0.9, "Asosiy qoida: tizim ishonchliligini baholashdan oldin shu baholash tayanadigan ma'lumotlarning ishonchliligini baholash kerak.", 19, 'light', bold=True, serif=True, anchor=MSO_ANCHOR.MIDDLE)

# =============== 7. BOSQICHLAR VA USULLAR ===============
sl = new(notes="Tadqiqot to'rt bosqichda bajarildi, har bir bosqich oldingisiga tayanadi: GAT bazasi, ma'lumotlarni tekshirish, sath tahlili, "
         "tizim holati va ta'mir. Usullar: GAT tahlili, geostatistika, Mann–Kendall va Pettitt mezonlari, farqlar farqi usuli, FAO-56 suv balansi "
         "va Manning formulasi. Hisoblar Python dasturlarida, xaritalar QGIS va GIS Cloud'da; barcha hisoblar takrorlanadi.")
header(sl, "I bob · Tadqiqot mantiqi", "To'rt bosqich: har biri oldingisining natijasiga tayanadi")
st = [("1", "GAT bazasi", "qog'oz xarita va quduq koordinatalaridan tarmoqni tiklash"),
      ("2", "Ma'lumotlarni tekshirish", "2009–2025 va viloyat ma'lumotlari, qoidalar"),
      ("3", "Sath tahlili", "dinamika, xavfli hududlar, tarmoqqa bog'liqlik"),
      ("4", "Tizim va ta'mir", "drenaj moduli, ta'mir ta'siri va narxi, ustuvorlik")]
w = (W0 - 3 * 0.35) / 4
for k, (n, a, b) in enumerate(st):
    x = X0 + k * (w + 0.35)
    rect(sl, x, 1.95, w, 2.05, 'dark' if k % 2 == 0 else 'teal')
    text(sl, x + 0.2, 2.05, w - 0.4, 0.5, n, 30, 'gold', bold=True, serif=True)
    text(sl, x + 0.2, 2.6, w - 0.4, 0.6, a, 17, 'light', bold=True)
    text(sl, x + 0.2, 3.25, w - 0.4, 0.75, b, 14, 'pale')
    if k < 3:
        ar = sl.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, Inches(x + w + 0.03), Inches(2.8), Inches(0.29), Inches(0.35))
        ar.fill.solid(); ar.fill.fore_color.rgb = rgb('gold'); ar.line.fill.background()
text(sl, X0, 4.3, W0, 0.35, "USULLAR", 14, 'teal', bold=True)
grid(sl, [("GAT tahlili", "", "koordinataga bog'lash, raqamlash, masofalar"),
          ("Geostatistika", "", "variogramma, kriging, ehtimollik xaritasi"),
          ("Statistika", "", "Mann–Kendall, Pettitt, Sen, korrelyatsiya"),
          ("Ta'mir ta'siri", "", "«farqlar farqi»: oldin/keyin, yaqin/uzoq"),
          ("Hisoblar", "", "FAO-56 suv balansi, Manning formulasi")],
     5, y0=4.7, h_total=1.55, gap=0.15, bsize=13)
text(sl, X0, 6.4, W0, 0.35, "Dasturlar: Python (takrorlanadigan hisoblar), QGIS, GIS Cloud", 14, 'soft')

# =============== 8. GAT BAZASI ===============
sl = new(notes="Tumanda drenaj tarmog'ining raqamli xaritasi yo'q edi. Kuzatuv quduqlari ham jadvalda koordinatasi bilan, ham xaritada raqami bilan bor. "
         "Ularni tayanch nuqta qilib, xarita joyga chiqmasdan koordinataga bog'landi. Baza besh bosqichda yaratildi: 181 tayanch nuqta, o'rtacha xato 1,9 m, "
         "91 foiz nuqtada xato 5 m dan kichik. 214,6 km kollektor va 170,9 km kanal raqamlandi, 60 ta kollektor kadastr bilan bog'landi, 8 ta massiv chegarasi tiklandi.")
header(sl, "II bob · 2.2-§ GAT bazasi", "Qog'oz xaritadan raqamli baza: kuzatuv quduqlari tayanch nuqta")
table(sl, [["Bosqich", "Natija"],
           ["1. Rastrlash (300 dpi)", "piksel joyda 4,23 m"],
           ["2. Quduq belgilarini aniqlash", "202 ta quduq belgisi"],
           ["3. Koordinataga bog'lash", "181 tayanch nuqta, xato 1,9 m"],
           ["4. Tarmoqni raqamlash", "kollektorlar 214,6 km, kanallar 170,9 km"],
           ["5. Atributlarni biriktirish", "60 kollektor (114,8 km), 8 massiv"]],
      X0, 1.95, 6.0, [2.8, 3.2], size=14, rowh=0.55)
text(sl, X0, 5.45, 6.0, 1.3, "Nuqtalarning 91 foizida xato 5 m dan kichik; 174 ta pasportli quduqning barchasi o'z massivi chegarasida. "
     "**Usul qo'shimcha dala o'lchovi talab qilmaydi** va boshqa tumanlarda takrorlanadi.", 15, 'ink')
picture(sl, 'fig23_gis_layers.png', 7.15, 1.85, 5.2, 5.0)

# =============== 9. TEKSHIRUV QOIDALARI ===============
sl = new(notes="Ayrim quduqlarda yil bo'yi bir xil son yozilgan. Sug'oriladigan hududda sath yil davomida o'zgarmay qolishi mumkin emas. "
         "Shu asosda uchta qoida ishlab chiqildi: yil ichidagi o'zgarmaslik (30/36), o'lchov birligi va kuzatuv tarmog'i tarkibi. Quduq qurigan "
         "holatlar tashlanmaydi, «sath kamida shuncha chuqur» degan ma'lumot sifatida saqlanadi. Qoidalar dasturga aylantirildi, chegara 3 dan 12 gacha "
         "o'zgartirilganda natija deyarli o'zgarmaydi.")
header(sl, "II bob · 2.3-§ Ma'lumotlarni tekshirish", "Uchta tekshiruv qoidasi va quruq quduqni aniqlash")
grid(sl, [("1-qoida", "Yil ichidagi o'zgarmaslik", "bir yildagi o'lchovlarning kamida 30/36 qismi bir xil bo'lsa — quduq-yil yaroqsiz"),
          ("2-qoida", "O'lchov birligi", "metr o'rniga santimetr va boshqa birlik xatolari aniqlanadi"),
          ("3-qoida", "Tarmoq tarkibi", "quduqlar soni va tarkibi o'zgargan yillar belgilanadi (2018-yilda +60 quduq)"),
          ("Quruq quduq", "«Kamida shuncha chuqur»", "sath quduq chuqurligiga yaqin bo'lsa, qiymat tashlanmaydi, kesilgan ma'lumot sifatida saqlanadi", True)],
     2, y0=1.95, h_total=3.7, bigsize=20, bsize=15)
text(sl, X0, 5.85, 10.3, 0.9, "Qoidalar dasturga aylantirildi: bitta tuman bir necha daqiqada tekshiriladi, qo'shimcha o'lchov kerak emas. "
     "1-qoida chegarasi 3 dan 12 gacha o'zgartirilganda natija deyarli o'zgarmaydi.", 15, 'soft')

# =============== 10. NUQSONLAR TASODIFIY EMAS ===============
sl = new(notes="80 636 ta o'lchovning 85,2 foizi yaroqli, 7,7 foizi quruq quduqni ko'rsatadi. 350 ta quduq-yilda yil davomida bitta qiymat yozilgan — "
         "eng ko'p 3,0 m, ya'ni quduqning odatiy chuqurligi. Eng muhimi: nuqsonlar tasodifiy emas. Sath sayoz Mash'al va Istiqlolda yaroqli o'lchov 96–97 foiz, "
         "sath chuqur T.Mirzayev va Y.Oxunboboyevda 52–55 foiz. Bu viloyatning 14 tumanida ham tasdiqlandi, ρ = +0,82. Demak, tekshirilmagan ma'lumot "
         "bo'yicha har qanday xarita bir tomonga og'adi.")
header(sl, "II bob · 2.3-§ Natija", "Nuqsonlar tasodifiy emas: ular sath chuqur joylarda to'plangan")
stats(sl, [("85,2 %", "80 636 ta o'lchovdan yaroqli; 7,7 foizi quruq quduq holati"),
           ("350 quduq-yil", "yil bo'yi bitta qiymat — asosan quduq chuqurligi (3,0 m)"),
           ("96–97 % · 52–55 %", "yaroqli o'lchovlar: sath sayoz va sath chuqur massivlarda"),
           ("ρ = +0,82", "viloyatning 14 tumanida ham tasdiqlandi (1 973 quduq)")], w=4.5)
picture(sl, 'map2_data_quality.png', 5.65, 1.85, 6.7, 5.0)

# =============== 11. SATH DINAMIKASI ===============
sl = new(notes="Ko'p yillik o'zgarish faqat 79 ta doimiy quduq bo'yicha baholandi. Sath 1,57 m dan 2,05 m gacha chuqurlashgan, Mann–Kendall p = 0,0001, "
         "Sen qiyaligi yiliga 3–4 sm. Tekshiruvsiz hisob tezlikni 1,3 baravar oshirib ko'rsatadi. O'zgarish pog'ona ko'rinishida: 2009–2016-yillarda 1,60 m, "
         "2018–2025-yillarda 1,93 m. Yil ichida sath yanvar–fevralda eng chuqur, iyul oxirida eng sayoz, tebranish 0,48 m. Shuning uchun drenaj tizimini "
         "yozgi sath bilan baholash kerak.")
header(sl, "III bob · 3.1-§ Sath dinamikasi", "Doimiy quduqlarda sath 16 yilda qariyb 0,5 m chuqurlashgan")
stats(sl, [("1,57 → 2,05 m", "79 ta doimiy quduq, 2009–2025; Mann–Kendall p = 0,0001"),
           ("0,030–0,037 m/yil", "Sen qiyaligi; viloyatda 14 tumandan 13 tasida ham chuqurlashgan"),
           ("1,3 baravar", "tekshiruvsiz hisob tezlikni shuncha oshirib ko'rsatadi"),
           ("0,48 m", "yil ichidagi tebranish; iyul oxirida eng sayoz")], w=4.3)
picture(sl, 'ch3_dynamics.png', 5.45, 1.85, 6.9, 5.0)

# =============== 12. MASSIVLAR ===============
sl = new(notes="Tuman o'rtachasi massivlardagi turlicha jarayonlarni yashiradi. Oltita massivda sath yiliga 3,3–5,8 sm chuqurlashgan, Z.M.Bobur massivida esa "
         "chuqurlashmagan: 2019–2024-yillarda 1,29–1,75 m gacha ko'tarilgan. Kamida 8 yil ma'lumotli 163 ta quduqdan 45 tasida sath sayozlashgan, "
         "ularning katta qismi Z.M.Boburda. Pog'onaning sababini — ta'mirmi yoki tarmoq qayta tuzilishimi — mavjud ma'lumot bilan to'liq ajratib bo'lmaydi.")
header(sl, "III bob · 3.1-§ Massivlar bo'yicha", "Tuman o'rtachasi massivlardagi turlicha jarayonlarni yashiradi")
grid(sl, [("Oltita massivda", "3,3–5,8 sm/yil", "sath barqaror chuqurlashgan"),
          ("Z.M.Bobur massivida", "chuqurlashmagan", "2019–2024-yillarda sath 1,29–1,75 m gacha ko'tarilgan; 2025-yilda 1,87 m", True),
          ("Sayozlashgan quduqlar", "45 / 163", "kamida 8 yil ma'lumotli quduqlardan; katta qismi Z.M.Boburda"),
          ("Pog'ona, 2016-yildan keyin", "1,60 → 1,93 m", "Pettitt mezoni; shu yillarda 55 kollektor ta'mirlangan va tarmoq qayta tuzilgan — sababini to'liq ajratib bo'lmaydi")],
     2, bsize=16)

# =============== 13. KRIGING VS EHTIMOLLIK ===============
sl = new(notes="Kriging xaritasining xatosi 0,78 m, tuman o'rtachasidan atigi 13 foiz yaxshi. Eng muhimi: yozda quduqlarning 24 foizida sath 1,5 m dan sayoz, "
         "kriging xaritasida esa bunday maydon 0,4 foiz. Shuning uchun sayoz sath ehtimoli xaritasi taklif etildi: Mash'al, Z.M.Bobur va Istiqlolda "
         "maydonning 66, 48 va 44 foizida ehtimol 0,3 dan katta. Kritik chuqurlik 2,0 yoki 2,5 m olinganda ham shu uch massiv ajraladi. "
         "Quduqlarni 90 tadan oshirish xarita aniqligini oshirmaydi.")
header(sl, "III bob · 3.2-§ Xaritalash", "Oddiy xarita sayoz sathli maydonni o'nlab baravar kam ko'rsatadi")
stats(sl, [("24 % ↔ 0,4 %", "yozda sayoz (<1,5 m) quduqlar ulushi va kriging xaritasidagi maydon"),
           ("0,78 m", "kriging xatosi — o'rtachadan atigi 13 % yaxshi"),
           ("44–66 %", "Istiqlol, Z.M.Bobur, Mash'al maydonida xavf ehtimoli > 0,3"),
           ("90 quduq", "bundan ortiq quduq xarita aniqligini oshirmaydi")], w=4.3)
picture(sl, 'fig36_summer_prob.png', 5.45, 1.85, 6.9, 5.0)

# =============== 14. SHO'RLANISH ===============
sl = new(notes="Minerallashuv bo'yicha faqat 2004–2010-yillar ma'lumotlari ishonchli: Mash'alda 2,47 g/l, T.Mirzayev va U.Qoraboyevda 0,80–0,84 g/l. "
         "Yozgi sath 2,0 m dan sayoz va minerallashuv 1 g/l dan yuqori bo'lgan 111 ta quduqdan 56 tasi sho'rlanish xavfi ostida, 82 foizi uchta massivda. "
         "Ehtimollik xaritasi va sho'rlanish xavfi mustaqil hisoblangan, lekin bir xil massivlarni ajratadi. Bu quduqlarda minerallashuvni qayta o'lchash tavsiya etildi.")
header(sl, "III bob · 3.2-§ Sho'rlanish xavfi", "Quduqlarning yarmi sho'rlanish xavfi ostida")
stats(sl, [("56 / 111", "quduq: yozgi sath < 2,0 m (2019–2025) va minerallashuv > 1 g/l (2004–2010)"),
           ("82 %", "ular Mash'al, Z.M.Bobur va Istiqlol massivlarida"),
           ("2,47 vs 0,80–0,84 g/l", "Mash'al va T.Mirzayev, U.Qoraboyev — uch baravar farq"),
           ("Mustaqil tasdiq", "ehtimollik xaritasi ham aynan shu uch massivni ajratadi")], w=4.3)
picture(sl, 'map4_salinity_risk.png', 5.45, 1.85, 6.9, 5.0)

# =============== 15. DRENAJ TARMOG'I ===============
sl = new(notes="Har bir quduq uchun kollektorgacha masofa, 1 km radiusdagi tarmoq zichligi, kanalgacha masofa va relyef hisoblandi. Natija kutilganidan teskari: "
         "sath kollektorga yaqin joylarda sayozroq, ρ = +0,42 va −0,47; bog'lanish 0,8–1,0 km gacha. Sababi — kollektorlar tabiatan sath sayoz joylarga qurilgan. "
         "Demak, turli joylarni solishtirib drenaj samarasini baholab bo'lmaydi. Vaqt bo'yicha esa uzoqda sath tezroq chuqurlashgan: yiliga 6,3 va 1,8 sm.")
header(sl, "III bob · 3.3-§ Sath va drenaj tarmog'i", "Kollektor yonida sath sayozroq — chunki kollektor sayoz joyga qurilgan")
stats(sl, [("ρ = +0,42 · −0,47", "masofa va tarmoq zichligi bilan bog'lanish"),
           ("0,8–1,0 km", "bog'lanish masofasi; massivlar ichida ham saqlanadi"),
           ("6,3 vs 1,8 sm/yil", "800 m dan uzoqda va 150 m gacha — vaqt bo'yicha chuqurlashish"),
           ("Uslubiy xulosa", "drenaj samarasini joylarni emas, bir joyni vaqt bo'yicha solishtirib baholash kerak")], w=4.3)
picture(sl, 'map3_collector_zones.png', 5.45, 1.85, 6.9, 5.0)

# =============== 16. KOLLEKTORLAR HOLATI ===============
sl = new(notes="Kollektorlar yoshi medianasi 61 yil, 90 foizi 50 yildan eski. Barchasi 2010–2020-yillarda ta'mirlangan, lekin ta'mir yili yoshi, uzunligi va sarfiga "
         "bog'liq emas — ta'mir holatga qarab emas, dasturlar bo'yicha o'tkazilgan. Eng zaif bo'g'in — xo'jalik ichki zovurlari: 64,7 foizida ta'mir qayd etilmagan. "
         "Kadastrda nosozliklar tarixi yo'q, shuning uchun ishonchlilik vazifani bajarish darajasi orqali baholandi.")
header(sl, "III bob · 3.4-§ Tizim holati", "Ta'mir holatga qarab emas, dasturlar bo'yicha o'tkazilgan")
stats(sl, [("61 yil", "kollektorlar yoshi medianasi (36–103); 90 % uzunlik 50 yildan eski"),
           ("ρ = −0,06…+0,17", "ta'mir yili yosh, uzunlik va sarfga bog'liq emas"),
           ("64,7 %", "ichki zovurlar uzunligida ta'mir qayd etilmagan (217 / 332)"),
           ("Kadastr", "faqat oxirgi ta'mir yili — nosozliklar jurnali kerak")], w=4.3)
picture(sl, 'map5_collector_age_repair.png', 5.45, 1.85, 6.9, 5.0)

# =============== 17. DRENAJ MODULI ===============
sl = new(notes="Suv balansi bo'yicha iyulda talab etiladigan drenaj moduli 0,16–0,66 l/(s·ga), o'rta variantda 0,26–0,43. 2025-yilda o'lchangan zovur oqimi 0,37 — "
         "hisob oralig'iga tushadi, bu mustaqil tasdiq. Kadastrdagi sarflar to'g'ri deb olinsa, 90 tadan 27–48 ta kollektor sarfi talabdan past. Manning hisobi "
         "bo'yicha o'simlik va loyqa o'tkazish qobiliyatini 29–61 foizga kamaytiradi; o'simlik ta'siri oddiy tozalash bilan tiklanadi.")
header(sl, "III bob · 3.4-§ Drenaj moduli", "Hisob 2025-yilgi o'lchov bilan mustaqil tasdiqlandi")
grid(sl, [("Talab etiladigan modul, iyul", "0,16–0,66", "l/(s·ga), FAO-56 suv balansi; o'rta variant 0,26–0,43. Sug'orish samaradorligi oshsa talab 2,5 baravar kamayadi"),
          ("Talabdan past kollektorlar", "27–48 / 90", "variantga qarab; kadastrdagi sarf to'g'ri deb olinganda"),
          ("O'zan holati (Manning)", "29–61 %", "o'simlik va loyqa o'tkazish qobiliyatini shunchaga kamaytiradi"),
          ("Mustaqil tekshiruv, 2025", "0,37", "l/(s·ga) — iyulda o'lchangan zovur oqimi hisob oralig'iga tushadi", True)],
     2, bsize=15)

# =============== 18. TA'MIR TA'SIRI ===============
sl = new(notes="Ta'mir ta'siri «farqlar farqi» usulida baholandi: ta'mirlangan 28 ta kollektordan 300 m gacha 36 ta quduq va 600 m dan uzoqdagi 45 ta quduq. "
         "Natija −0,14 m, ishonch oralig'i −0,34 … +0,06 m — ta'sir aniqlanmadi. Bu ta'mir foydasiz degani emas: 0,20 m lik ta'sirni aniqlash uchun "
         "taxminan 95 ta quduq kerak, hozir 36 ta. Asosiy natija — ta'mir samarasini o'lchash usuli va kuzatuv tarmog'iga aniq talab.")
header(sl, "III bob · 3.5-§ Ta'mir ta'siri", "Mavjud tarmoq bilan ta'mir samarasini o'lchab bo'lmaydi — nima kerakligi aniqlandi")
stats(sl, [("−0,14 m", "baho; 95 % oraliq −0,34 … +0,06 m — ta'sir aniqlanmadi"),
           ("36 / 45 quduq", "28 ta ta'mirlangan kollektor yonida va uzoqda"),
           ("≈95 quduq", "0,20 m lik ta'sirni aniqlash uchun kerak (hozir 36)"),
           ("Natija", "o'lchash usuli + monitoring tarmog'iga son talabi")], w=4.3)
picture(sl, 'ch4_event_study.png', 5.45, 1.85, 6.9, 5.0)

# =============== 19. XARAJATLAR ===============
sl = new(notes="1 km ta'mirning 2026-yil narxlaridagi medianasi 348 mln so'm; yengil tozalash 34, kapital ta'mir 368 mln so'm/km — o'n baravar farq. "
         "48,2 mlrd so'm meliorativ xavfga qarab taqsimlanmagan: xavf yuqori Z.M.Boburga gektariga o'rtachadan kam ajratilgan. Kapital ta'mirning 25–50 foizini "
         "tozalash bilan almashtirish mumkin bo'lsa 10,7–21,3 mlrd, ya'ni 22–44 foiz tejaladi. Bu taxminiy baho: o'zan holati qayd etilishi kerak.")
header(sl, "III bob · 3.5-§ Ta'mir xarajatlari", "Mablag' meliorativ xavfga qarab taqsimlanmagan")
stats(sl, [("348 mln so'm/km", "ta'mir narxi medianasi (2026-yil narxlarida)"),
           ("34 vs 368", "mln so'm/km: yengil tozalash va kapital ta'mir"),
           ("Z.M.Bobur", "xavf yuqori, lekin gektariga o'rtachadan kam mablag'"),
           ("22–44 %", "tejash imkoniyati (10,7–21,3 mlrd so'm), taxminiy stsenariy")], w=4.3)
picture(sl, 'map7_repair_cost.png', 5.45, 1.85, 6.9, 5.0)

# =============== 20. USTUVORLIK ===============
sl = new(notes="Massivlar meliorativ xavf, tarmoq holati va xarajatlar bo'yicha uch guruhga ajratildi. Birinchi navbatda Z.M.Bobur va Istiqlolda tarmoqni tekshirish "
         "va ta'mirlash, Mash'alda esa sug'orishni yaxshilash va minerallashuvni o'lchash kerak — u yerda tarmoq eng yaxshi, holatni sug'orish belgilaydi. "
         "Bu xulosalar tumanga topshirilgan tavsiyanoma bilan mos keladi.")
header(sl, "III bob · 3.6-§ Ustuvorlik guruhlari", "Uch guruh: mablag' qayerga birinchi navbatda yo'naltiriladi")
stats(sl, [("I guruh", "Z.M.Bobur, Istiqlol — drenaj tarmog'ini tekshirish va ta'mirlash"),
           ("II guruh", "Mash'al — tarmoq yaxshi, sath sayoz: sug'orishni yaxshilash, minerallashuvni o'lchash"),
           ("III guruh", "U.Qoraboyev, T.Mirzayev, Paxtakor, M.To'jiboyev; Y.Oxunboboyev — monitoringni tiklash"),
           ("Tavsiyanoma, 2026", "xulosalar tumanga topshirilgan tavsiyanoma bilan mos")], w=4.3)
picture(sl, 'map8_priority.png', 5.45, 1.85, 6.9, 5.0)

# =============== 21. TAVSIYALAR ===============
sl = new(notes="Monitoring tizimini takomillashtirish bo'yicha 15 ta tavsiya berildi, to'qqiztasi qo'shimcha mablag' talab qilmaydi — hisobot yuritish va "
         "rejalashtirish tartibini o'zgartiradi. Asosiylari ekranda.")
header(sl, "III bob · 3.6-§ Tavsiyalar", "15 ta tavsiya, ulardan 9 tasi qo'shimcha mablag' talab qilmaydi")
tv = ["Monitoring ma'lumotlarini qoidalar bo'yicha majburiy tekshirish",
      "Quruq quduqlarni jadvalda maxsus belgi bilan ko'rsatish",
      "Sath chuqur joylarda kuzatuv quduqlarini chuqurlashtirish",
      "Yangi quduqlarni ta'mirlanadigan kollektorlar yoniga qurish",
      "Sayoz sath ehtimoli xaritalaridan foydalanish",
      "Kollektorlarda suv sarfini muntazam o'lchash",
      "Ta'mir daftari: sana, uchastka, ish turi, o'zan holati",
      "Ta'mir navbatini holat va meliorativ xavf bo'yicha belgilash"]
for k, v in enumerate(tv):
    c, r = divmod(k, 4); x = X0 + c * 5.85; y = 2.0 + r * 1.18
    rect(sl, x, y, 5.65, 1.03, 'panel')
    text(sl, x + 0.18, y + 0.15, 0.45, 0.6, str(k + 1), 24, 'teal', bold=True, serif=True)
    text(sl, x + 0.7, y + 0.1, 4.8, 0.85, v, 16, 'ink', anchor=MSO_ANCHOR.MIDDLE)

# =============== 22. ILMIY YANGILIK ===============
sl = new(notes="Ilmiy yangilik yettita natijadan iborat: GAT bazasini tiklash usuli; ma'lumotlar ishonchliligini baholash usuli; doimiy quduqlar bo'yicha trend; "
         "sayoz sath ehtimoli xaritasi va zarur quduqlar soni; sathning tarmoqqa bog'liqligi har bir quduq bo'yicha; kollektorlar o'tkazish qobiliyatini suv balansi bo'yicha talab bilan solishtirish; ta'mir ta'sirini monitoring bilan baholash usuli. "
         "Bir jumlada: tizimni baholashdan oldin ma'lumotni baholash usuli ishlab chiqildi va bu bosqich tashlansa xulosalar qanchalik buzilishi son bilan ko'rsatildi.")
header(sl, "IV bob · 4.1-§ Ilmiy yangilik", "Yettita yangi natija")
grid(sl, [("1. GAT bazasini tiklash", "", "kuzatuv quduqlari tayanch nuqta; joyga chiqmasdan; 181 nuqta, 1,9 m"),
          ("2. Ma'lumot ishonchliligi", "", "3 qoida + quruq quduq; nuqsonlar sath chuqurligiga bog'liq (ρ = +0,82)"),
          ("3. Ko'p yillik o'zgarish", "", "faqat 79 doimiy quduq; tekshiruvsiz hisob 1,3 baravar katta"),
          ("4. Ehtimollik xaritasi", "", "kriging xavfni yashiradi (24 % ↔ 0,4 %); 90 quduqdan ortig'i foydasiz"),
          ("5. Sath va tarmoq", "", "har bir quduq bo'yicha; joylarni emas, vaqtni solishtirish kerak"),
          ("6. Drenaj moduli", "", "talab suv balansidan (0,16–0,66 l/(s·ga)); zovur oqimi 0,37 bilan tekshirildi"),
          ("7. Ta'mir ta'siri", "", "«farqlar farqi» drenajga moslashtirildi; ≈95 quduq kerak"),
          ("Asosiy g'oya", "", "tizimni baholashdan oldin ma'lumotni baholash", True)],
     4, bsize=14)

# =============== 23. FARQI ===============
sl = new(notes="Jadvalda har bir yangilik bo'yicha avvalgi ishlarda qanday edi va mazkur tadqiqotda nima qilingani, asosiy dalil bilan ko'rsatilgan.")
header(sl, "IV bob · 4.1-§ Avvalgi ishlardan farqi", "Avval qanday edi — nima qilindi — dalil", 26)
table(sl, [["№", "Avvalgi ishlarda", "Mazkur tadqiqotda", "Asosiy dalil"],
           ["1", "GPS nuqtalari yoki tayyor qatlam", "Kuzatuv quduqlari tayanch nuqta", "181 nuqta, xato 1,9 m"],
           ["2", "Ma'lumot to'g'ri deb olinadi", "3 qoida, quruq quduqni aniqlash", "85,2 %; 96–97 % va 52–55 %"],
           ["3", "Barcha quduqlar o'rtachasi", "Faqat 79 doimiy quduq", "Tekshiruvsiz 1,3 baravar katta"],
           ["4", "Kriging yoki IDW sath xaritasi", "Sayoz sath ehtimoli xaritasi", "24 % quduq ↔ 0,4 % maydon"],
           ["5", "Tarmoq xaritada fon", "Har bir quduq: masofa, zichlik", "ρ = +0,42 / −0,47; 0,8–1,0 km"],
           ["6", "Ta'mir hajm va pul bilan", "Yaqin/uzoq quduqlar, oldin/keyin", "36 ta bor, ≈95 ta kerak"]],
      X0, 1.85, W0, [0.5, 3.5, 3.8, 3.75], size=15, rowh=0.68)

# =============== 24. AMALIY NATIJALAR ===============
sl = new(notes="Amaliy natijalar: tumanning GAT bazasi, tekshirilgan baza va viloyatda sinalgan dastur, xavf xaritalari va 56 ta xavfli quduq, ta'mirning haqiqiy narxi "
         "va 22–44 foiz tejash imkoniyati, 15 ta tavsiya. Foydalanuvchilar — meliorativ ekspeditsiya, tuman suv xo'jaligi bo'limi, suv iste'molchilari uyushmalari. "
         "Natijalardan tumanga topshirilgan tavsiyanomada foydalanildi.")
header(sl, "IV bob · 4.2-§ Amaliy natijalar", "Meliorativ ekspeditsiya va suv xo'jaligi uchun tayyor vositalar")
grid(sl, [("GAT bazasi", "5 qatlam", "quduqlar, kollektorlar, kanallar, massivlar; GIS Cloud interaktiv xaritasi"),
          ("Tekshiruv dasturi", "914 169", "o'lchovda viloyat miqyosida sinalgan; tekshirilgan 2009–2025 bazasi"),
          ("Xavf xaritalari", "56 quduq", "sho'rlanish xavfi ostida; massivlar 3 ustuvorlik guruhida"),
          ("Ta'mir narxi", "348 mln/km", "haqiqiy narx; ta'mir turini tanlash 22–44 % tejaydi"),
          ("Tavsiyalar", "15 ta", "9 tasi qo'shimcha mablag'siz"),
          ("Tavsiyanoma", "2026", "natijalar Marhamat tumani uchun tavsiyanomada foydalanildi", True)],
     3, bsize=14, bigsize=22)

# =============== 25. ISHONCHLILIK VA CHEKLOVLAR ===============
sl = new(notes="Ishonchlilik: rasmiy ma'lumotlar oldindan tekshirilgan, 181 nuqtada aniqlik baholangan, xaritalar kross-validatsiya qilingan, chegaralar o'zgartirilganda "
         "natijalar saqlanadi, drenaj moduli 2025 o'lchovi bilan tasdiqlangan, natijalar 13 tumanda sinalgan, hisoblar takrorlanadi. Cheklovlar ham ochiq aytilgan: "
         "dala o'lchovlari tarmoq miqyosida o'tkazilmagan, minerallashuv faqat 2004–2010, kadastrda faqat oxirgi ta'mir yili, kollektor kesimi va sarflari o'lchanmagan.")
header(sl, "IV bob · 4.3-§ Ishonchlilik va cheklovlar", "Natijalar tekshirilgan, cheklovlar ochiq ko'rsatilgan")
text(sl, X0, 1.9, 5.6, 0.35, "ISHONCHLILIK", 15, 'teal', bold=True)
bullets(sl, ["Rasmiy ma'lumotlar, oldindan tekshirilgan",
             "Bog'lash aniqligi — 181 tayanch nuqta",
             "Xaritalar kross-validatsiya qilingan",
             "Kritik chuqurlik 1,5 / 2,0 / 2,5 m — bir xil massivlar",
             "Drenaj moduli 2025 o'lchovi bilan tasdiqlangan",
             "Viloyatning 13 tumanida sinalgan; hisoblar takrorlanadi"], x=X0, y=2.35, w=5.6, size=16, num=False)
rect(sl, 6.75, 1.85, 5.7, 4.95, 'panel')
text(sl, 7.0, 2.0, 5.3, 0.35, "CHEKLOVLAR", 15, 'red', bold=True)
bullets(sl, ["Dala o'lchovlari tarmoq miqyosida o'tkazilmagan",
             "Minerallashuv: faqat 2004–2010 ishonchli",
             "Kadastrda faqat oxirgi ta'mir yili",
             "Kollektor kesimi va sarflari o'lchanmagan",
             "2025 bahori: ikki rasmiy manba farq qiladi",
             "Har biri uchun tavsiyada yechim berilgan"], x=7.0, y=2.45, w=5.25, size=16, num=False)

# =============== 26. BAJARILGAN ISHLAR ===============
sl = new(notes="Uch yil davomida yakka tartibdagi rejaning asosiy qismi bajarildi: ishchi dastur himoya qilindi, ma'lumotlar to'plandi, GAT bazasi yaratildi, "
         "ma'lumotlar tekshirildi, tahlillar bajarildi, dissertatsiya matni to'liq yozildi — 114 bet, 139 manba.")
header(sl, "Uch yilda bajarilgan ishlar", "Yakka tartibdagi rejaning asosiy qismi bajarildi")
table(sl, [["Bosqich", "Bajarilgan ishlar", "Natija"],
           ["Dastlabki", "Ishchi dastur himoyasi, adabiyotlar, ArcGIS/QGIS, tuproq namunalari (U.Qoraboyev), «Bo'lajak olim»", "4 ochiq masala"],
           ["Ma'lumotlar, GAT", "Kadastr, xaritalar, 2009–2025 jadvallari, 14 tuman; xarita bog'landi va raqamlandi", "5 qatlamli baza, GIS Cloud"],
           ["Tekshirish", "Qoidalar va dastur; Marhamat va viloyat ma'lumotlari tekshirildi", "Tekshirilgan baza"],
           ["Tahlil", "Dinamika, xaritalar, tarmoqqa bog'liqlik, minerallashuv, drenaj moduli, ta'mir", "10+ xarita, 15 tavsiya"],
           ["Yakuniy", "Dissertatsiya matni, avtoreferat, taqdimot, ilmiy ishlar", "114 bet, 139 manba"]],
      X0, 1.9, W0, [2.2, 6.6, 2.75], size=15, rowh=0.8)

# =============== 27. NASHRLAR ===============
sl = new(notes="Mavzu bo'yicha 5 ta ish chop etildi: Mashinasozlik jurnalida maqola va 4 ta konferensiya materiali. Yana 4 ta ish chop etishga tayyorlandi: "
         "xorijiy jurnal uchun maqola, OAK ro'yxatidagi jurnal uchun maqola va 2 ta xalqaro konferensiya materiali.")
header(sl, "Ilmiy ishlar", "5 ta ish chop etilgan, 4 tasi chop etishga tayyor")
grid(sl, [("Chop etilgan", "5", "1 maqola — Mashinasozlik ilmiy-texnika jurnali (OAK ro'yxati), 2026, №2, B.105–111; 4 ta konferensiya materiali"),
          ("Chop etishga tayyor", "4", "xorijiy jurnal uchun maqola (ingliz tilida); OAK ro'yxatidagi jurnal uchun maqola; 2 ta xalqaro konferensiya materiali"),
          ("Amaliyotga taqdim etilgan", "1", "Marhamat tumani uchun tavsiyanoma (2026)"),
          ("Avtoreferat", "3 tilda", "o'zbek, rus, ingliz; yangilangan ma'lumotlar asosida tayyorlandi", True)],
     2, bsize=15)

# =============== 28. XULOSALAR ===============
sl = new(notes="Asosiy xulosalar ekranda. Eng muhimi: monitoring ma'lumotlari tekshirilmasa, sath o'zgarishi 1,3 baravar oshib, xavfli maydon o'nlab baravar kam ko'rinadi; "
         "ta'mir samarasini o'lchash uchun kuzatuv tarmog'i qayta loyihalanishi kerak; mablag' birinchi navbatda Z.M.Bobur va Istiqlolga yo'naltirilishi kerak.")
header(sl, "Xulosalar", "Asosiy natijalar")
bullets(sl, ["Monitoring nuqsonlari tasodifiy emas: sath chuqur joylarda to'plangan (85,2 % yaroqli; 14 tumanda tasdiqlandi)",
             "GAT bazasi qog'oz xaritadan tiklandi: 181 nuqta, xato 1,9 m; 214,6 km kollektor",
             "Sath 2009–2025-yillarda 1,57 m dan 2,05 m gacha chuqurlashgan; Z.M.Boburda chuqurlashmagan",
             "Kriging xavfli maydonni o'nlab baravar kam ko'rsatadi; 56/111 quduq sho'rlanish xavfida",
             "Drenaj samarasini joylarni emas, vaqtni solishtirib baholash kerak",
             "Ta'mir ta'sirini o'lchash uchun ≈95 quduq kerak (hozir 36)",
             "Mablag' xavfga qarab taqsimlanmagan; ta'mir turini tanlash 22–44 % tejaydi"], w=10.3, size=19, gap=0.22)

# =============== 29. HIMOYAGACHA ===============
sl = new(notes="Himoyagacha tayyorlangan ishlarni chop ettirish, konferensiyalarda ma'ruza qilish, dissertatsiyani yakuniy tahrir qilish, kafedra va ilmiy seminarda "
         "muhokama va himoya hujjatlarini topshirish rejalashtirilgan.")
header(sl, "Himoyagacha bajariladigan ishlar", "Reja")
bullets(sl, ["Tayyorlangan maqola va konferensiya materiallarini chop ettirish",
             "Natijalarni xalqaro va respublika konferensiyalarida ma'ruza qilish",
             "Dissertatsiyani ilmiy rahbar bilan yakuniy tahrir qilish",
             "Avtoreferatni kengash talablariga moslab yakunlash",
             "Kafedra va ilmiy seminarda muhokamadan o'tkazish",
             "Himoya hujjatlarini tayyorlab topshirish"], size=20, gap=0.2)

# =============== 30. RAHMAT ===============
sl = new(True, "E'tiboringiz uchun rahmat. Savollaringizga javob berishga tayyorman.")
text(sl, X0, 2.6, W0, 1.0, "E'tiboringiz uchun rahmat!", 40, 'light', bold=True, serif=True)
text(sl, X0, 3.7, W0, 0.5, "Savollaringizga javob berishga tayyorman", 20, 'pale')
text(sl, X0, 5.9, 7, 0.35, "Sirochov Abdumutalib · tayanch doktorant, 05.09.06", 16, 'light', bold=True)

# =============== ZAXIRA: SAVOL-JAVOB ===============
QA = [("Ilmiy yangiligingizni bir jumlada ayting.",
       "Tizimni baholashdan oldin monitoring ma'lumotlarining ishonchliligini baholash usuli ishlab chiqildi va bu bosqich tashlansa xulosalar qanchalik buzilishi son bilan ko'rsatildi: o'zgarish tezligi 1,3 baravar oshadi, xavfli maydon o'nlab baravar kam ko'rinadi."),
      ("Ishingiz 05.09.06 ixtisosligiga qanday bog'liq?",
       "Obyekt — meliorativ inshootlar tizimi (kollektorlar, zovurlar, yopiq drenaj, kuzatuv quduqlari). Ishonchlilik, o'tkazish qobiliyati, drenaj moduli, ta'mirni rejalashtirish — melioratsiya qurilishi masalalari. GAT — vosita."),
      ("Ta'mir samarasi aniqlanmagan bo'lsa, bu qism natijasizmi?",
       "Yo'q. Natija: mavjud tarmoq bilan ta'mir samarasini o'lchab bo'lmaydi, buning uchun ta'mirlangan kollektorlar yonida ≈95 quduq kerak (hozir 36). Bu monitoring tarmog'ini loyihalash uchun aniq talab."),
      ("Kollektor yonida sath sayozroq — demak kollektor ishlamaydimi?",
       "Yo'q. Kollektorlar tarixan sath sayoz joylarga qurilgan. Vaqt bo'yicha solishtirganda kollektordan uzoqda sath tezroq chuqurlashgan (6,3 va 1,8 sm/yil)."),
      ("Nega kriging xaritasidan voz kechdingiz?",
       "Voz kechmadim, cheklovini ko'rsatdim: yozda quduqlarning 24 foizida sath < 1,5 m, krigingda bunday maydon 0,4 foiz. Qaror uchun eng sayoz joylar muhim, shuning uchun ehtimollik xaritasi taklif etildi."),
      ("Dala o'lchovi qildingizmi, ma'lumot qanchalik ishonchli?",
       "Asosiy manba — rasmiy monitoring va kadastr, oldindan tekshirilgan. U.Qoraboyev massivida tuproq namunalari olindi. Drenaj moduli 2025-yilgi zovur oqimi (0,37 l/(s·ga)) bilan tasdiqlandi; natijalar 14 tumanda sinaldi."),
      ("Nega ayrim yillar tahlilga kiritilmagan?",
       "Ayrim yillar bo'yicha mustaqil kuzatuv ma'lumotlari mavjud emas, shuning uchun xulosalar 14 yil bo'yicha chiqarildi."),
      ("Natijalarning amaliy foydasi nimada?",
       "Tekshiruv dasturi, GAT bazasi, xavf xaritalari, ustuvor massivlar ro'yxati; 15 tavsiyadan 9 tasi mablag'siz; ta'mir turini tanlash 22–44 % (10,7–21,3 mlrd so'm) tejashi mumkin; tavsiyanomada foydalanildi.")]
for part in (QA[:4], QA[4:]):
    sl = new(notes="Zaxira slayd: savollarga javob berishda foydalanish uchun. Ma'ruza paytida ko'rsatilmaydi.")
    header(sl, "Zaxira · Kutilayotgan savollar", "Savol va qisqa javoblar", 26)
    y = 1.85
    for q, a in part:
        rect(sl, X0, y, W0, 1.15, 'panel')
        text(sl, X0 + 0.2, y + 0.1, W0 - 0.4, 0.35, q, 16, 'teal', bold=True)
        text(sl, X0 + 0.2, y + 0.45, W0 - 0.4, 0.7, a, 13.5, 'ink')
        y += 1.25

prs.save(OUT)
print(N[0], 'slayd ->', OUT)
