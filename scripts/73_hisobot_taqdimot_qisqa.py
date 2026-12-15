"""3 yillik hisobot taqdimoti, qisqa (18 slayd): bitta shrift, ochiq qizil urg'u.
Shablon: out/hisobot/Hisobot_taqdimoti_yakuniy.pptx (master va bezaklar olinadi, slaydlar o'chiriladi).
Natija: out/hisobot/Hisobot_taqdimoti_batafsil_Sirochov_A.pptx
Foydalanish: python3 scripts/73_hisobot_taqdimot_qisqa.py"""
import re, copy, math
from PIL import Image
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

TPL = 'out/hisobot/Hisobot_taqdimoti_yakuniy.pptx'
OUT = 'out/hisobot/Hisobot_taqdimoti_18_slayd_Sirochov_A.pptx'
COL = dict(dark='13293D', light='F6F4EE', panel='EAE6DA', ink='1F2D3A', soft='46566A',
           teal='17706B', red='F6D9D5', redt='B4473B', pale='C9D6DF', gold='E9A35E', white='FFFFFF')
SERIF = SANS = 'Calibri'   # butun taqdimotda bitta shrift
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


def header(sl, eyebrow, title, tsize=28):  # hamma slaydda bir xil o'lcham
    text(sl, X0, 0.55, W0, 0.3, eyebrow.upper(), 14, 'teal', bold=True)
    text(sl, X0, 0.88, 10.2, 1.0, title, tsize, 'dark', bold=True, serif=True)
    text(sl, 11.06, 6.95, 1.39, 0.3, str(N[0]), 14, 'soft', align=PP_ALIGN.RIGHT)


def card(sl, x, y, w, h, label, big, body, red=False, bsize=16, bigsize=24):  # o'lchamlar bir xil
    rect(sl, x, y, w, h, 'red' if red else 'panel')
    text(sl, x + 0.22, y + 0.17, w - 0.44, 0.3, label, 15, 'redt' if red else 'teal', bold=True)
    dy = 0.5
    if big:
        text(sl, x + 0.22, y + 0.47, w - 0.44, 0.45, big, bigsize, 'redt' if red else 'dark', bold=True, serif=True)
        dy = 0.47 + bigsize / 72 * 1.25
    text(sl, x + 0.22, y + dy, w - 0.44, h - dy - 0.1, body, bsize, 'ink')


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


def stats(sl, items, x=X0, y=2.1, w=4.3, gap=0.18, big=24, small=16):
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
text(sl, X0, 0.9, W0, 0.3, "TAYANCH DOKTORANTNING UCH YILLIK HISOBOTI · 05.09.06 – GIDROTEXNIKA VA MELIORATSIYA QURILISHI", 14, 'gold', bold=True)
text(sl, X0, 2.1, 10.6, 2.0, "GAT texnologiyalari asosida meliorativ tizimlar samaradorligi va ishonchliligini ta'minlash", 36, 'light', bold=True)
text(sl, X0, 4.25, 10.6, 0.4, "Andijon viloyati Marhamat tumani misolida", 20, 'pale')
text(sl, X0, 5.75, 6.0, 0.35, "Sirochov Abdumutalib Muqumjon o'g'li", 18, 'light', bold=True)
text(sl, X0, 6.15, 6.0, 0.3, "Ilmiy rahbar: t.f.n., dotsent A.Xakimov", 16, 'pale')
text(sl, 6.4, 6.15, 5.1, 0.3, "Andijon qishloq xo'jaligi va agrotexnologiyalar instituti · 2026", 16, 'pale', align=PP_ALIGN.RIGHT)

# =============== 2. DOLZARBLIK ===============
sl = new(notes="Respublikada 142,9 ming km kollektor-drenaj tarmog'i bor, ularning ko'pchiligi o'tgan asr o'rtalarida qurilgan. "
         "Marhamatda 90 ta kollektorning uzunlik bo'yicha 90 foizi 50 yildan eski, 2017–2020-yillarda ta'mirga 48,2 mlrd so'm sarflangan. "
         "Lekin ta'mir natijasi ish hajmi bilan o'lchanadi, monitoring ma'lumotlarining to'g'riligi esa tekshirilmaydi; "
         "tumanda drenaj tarmog'ining raqamli xaritasi ham yo'q edi.")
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
         "har biri adabiyotlar tahlilida topilgan ochiq masalalardan biriga javob beradi.")
header(sl, "Maqsad va vazifalar", "Avval ma'lumotlar ishonchliligi, keyin tizim ishonchliligi")
text(sl, X0, 1.85, W0, 0.7, "**Maqsad:** GAT asosida monitoring ma'lumotlarining ishonchliligini baholash, sizot suvi sathining o'zgarishi va drenaj tarmog'iga bog'liqligini aniqlash, tizim ishonchliligi va ta'mir samarasini baholash, tavsiyalar ishlab chiqish.", 16, 'ink')
vz = ["Mavjud baholash usullarini tahlil qilish, ochiq masalalarni aniqlash",
      "Kadastr va xaritalar asosida GAT bazasini yaratish, aniqligini baholash",
      "Monitoring ma'lumotlarini tekshirish tartibi; 2009–2025, 14 tuman bilan solishtirish",
      "Sathning yillar, mavsumlar va hududlar bo'yicha o'zgarishi; xavfli hududlar",
      "Sathning drenaj tarmog'i, kanallar va relyefga bog'liqligi (har bir quduq)",
      "Ishonchlilik ko'rsatkichlari; drenaj modulini suv balansi bo'yicha hisoblash",
      "Ta'mirning sathga ta'siri, haqiqiy narxi, xarajatlar taqsimoti",
      "Monitoring, ta'mir samarasini o'lchash va ustuvorlik bo'yicha tavsiyalar"]
for k, v in enumerate(vz):
    c, r = divmod(k, 4); x = X0 + c * 5.85; y = 2.75 + r * 1.0
    rect(sl, x, y, 5.65, 0.88, 'panel')
    text(sl, x + 0.15, y + 0.12, 0.4, 0.6, str(k + 1), 24, 'teal', bold=True)
    text(sl, x + 0.6, y + 0.12, 4.9, 0.7, v, 16, 'ink', anchor=MSO_ANCHOR.MIDDLE)

# =============== 4. OBYEKT ===============
sl = new(notes="Tadqiqot obyekti — Marhamat tumani meliorativ tizimi: 90 ta kollektor, 332 ta ichki zovur, sakkiz massivdagi 188 ta kuzatuv qudug'i. "
         "455 ta inshootdan suv o'lchash inshooti atigi oltita, shuning uchun tarmoq ishini amalda faqat sizot sathi orqali baholash mumkin. "
         "Iqlim qurg'oqchil: yog'in 323 mm, bug'lanuvchanlik 1 185 mm. Solishtirish uchun viloyatning 14 tumanidagi 1 973 ta quduq olindi.")
header(sl, "Tadqiqot obyekti", "Marhamat tumani: sakkizta massiv, 188 ta kuzatuv qudug'i")
stats(sl, [("90 kollektor · 265,8 km", "332 ichki zovur (370,7 km), 91,7 km yopiq drenaj"),
           ("188 quduq", "8 massiv; 2009–2025-yillarda 80 636 o'lchov"),
           ("455 inshoot", "shundan suv o'lchash inshootlari atigi 6 ta"),
           ("323 / 1 185 mm", "yillik yog'in va bug'lanuvchanlik"),
           ("14 tuman", "solishtirish uchun: 1 973 quduq, 914 169 o'lchov")], w=4.6, gap=0.08)
picture(sl, 'map1_location.png', 5.75, 1.85, 6.6, 5.0)

# =============== 5. OCHIQ MASALALAR ===============
sl = new(notes="Mavzu bo'yicha 139 ta manba o'rganildi: drenaj nazariyasi (Kostyakov, Averyanov, Hooghoudt, Ritzema), monitoring (Ikromov va boshqalar), "
         "ishonchlilik (Mirtsxulava), GAT va geostatistika (Ibrakhimov, Kulmatov va boshqalar). Barcha yondashuvlar ma'lumotni to'g'ri deb oladi. "
         "To'rtta ochiq masala aniqlandi va tadqiqot shularga qaratildi. Asosiy qoida: avval ma'lumotlar ishonchliligi, keyin tizim ishonchliligi.")
header(sl, "I bob · Ilmiy masala (139 manba)", "To'rtta hal etilmagan masala va ularning yechimi")
grid(sl, [("1. Ma'lumotlar ishonchliligi", "", "Qoidalar va son ko'rsatkichi yo'q → **3 tekshiruv qoidasi, quruq quduqni aniqlash**"),
          ("2. Raqamli xaritasi yo'q hudud", "", "GAT bazasini tiklash usuli yo'q → **quduqlar tayanch nuqta, xato 1,9 m**"),
          ("3. Sath va drenaj tarmog'i", "", "Har bir quduq bo'yicha o'rganilmagan → **masofa va zichlik, 0,8–1,0 km**"),
          ("4. Ta'mir samarasi", "", "Monitoring bilan o'lchanmagan → **solishtirish usuli, ≈95 quduq kerak**")],
     2, y0=1.95, h_total=3.55)
rect(sl, X0, 5.7, W0, 1.1, 'red')
text(sl, X0 + 0.25, 5.8, W0 - 0.5, 0.9, "Asosiy qoida: tizim ishonchliligini baholashdan oldin shu baholash tayanadigan ma'lumotlarning ishonchliligini baholash kerak.", 20, 'redt', bold=True, anchor=MSO_ANCHOR.MIDDLE)

# =============== 6. GAT BAZASI ===============
sl = new(notes="Tumanda drenaj tarmog'ining raqamli xaritasi yo'q edi. Kuzatuv quduqlari ham jadvalda koordinatasi bilan, ham xaritada raqami bilan bor. "
         "Ularni tayanch nuqta qilib, xarita joyga chiqmasdan koordinataga bog'landi: 181 nuqta, o'rtacha xato 1,9 m. 214,6 km kollektor va 170,9 km kanal "
         "raqamlandi, 60 ta kollektor kadastr bilan bog'landi, 8 ta massiv chegarasi tiklandi.")
header(sl, "II bob · 2.2-§ GAT bazasi", "Qog'oz xaritadan raqamli baza: kuzatuv quduqlari tayanch nuqta")
table(sl, [["Bosqich", "Natija"],
           ["1. Rastrlash (300 dpi)", "piksel joyda 4,23 m"],
           ["2. Quduq belgilarini aniqlash", "202 ta quduq belgisi"],
           ["3. Koordinataga bog'lash", "181 tayanch nuqta, xato 1,9 m"],
           ["4. Tarmoqni raqamlash", "kollektorlar 214,6 km, kanallar 170,9 km"],
           ["5. Atributlarni biriktirish", "60 kollektor (114,8 km), 8 massiv"]],
      X0, 1.95, 6.0, [2.8, 3.2], size=15, rowh=0.55)
text(sl, X0, 5.45, 6.0, 1.3, "Nuqtalarning 91 foizida xato 5 m dan kichik. **Usul qo'shimcha dala o'lchovi talab qilmaydi** va boshqa tumanlarda takrorlanadi.", 16, 'ink')
picture(sl, 'fig23_gis_layers.png', 7.15, 1.85, 5.2, 5.0)

# =============== 7. MA'LUMOTLAR SIFATI ===============
sl = new(notes="Ayrim quduqlarda yil bo'yi bir xil son yozilgan, sug'oriladigan hududda bunday bo'lishi mumkin emas. Uchta qoida ishlab chiqildi: "
         "yil ichidagi o'zgarmaslik (30/36), o'lchov birligi va kuzatuv tarmog'i tarkibi; quruq quduq qiymatlari «kamida shuncha chuqur» deb saqlanadi. "
         "Natija: 80 636 o'lchovning 85,2 foizi yaroqli. Nuqsonlar tasodifiy emas: sath sayoz massivlarda yaroqli o'lchov 96–97 foiz, sath chuqur massivlarda "
         "52–55 foiz. Bu viloyatning 14 tumanida ham tasdiqlandi, ρ = +0,82.")
header(sl, "II bob · 2.3-§ Ma'lumotlarni tekshirish", "Nuqsonlar tasodifiy emas: ular sath chuqur joylarda to'plangan")
stats(sl, [("3 qoida + quruq quduq", "o'zgarmaslik (30/36), o'lchov birligi, tarmoq tarkibi"),
           ("85,2 %", "80 636 o'lchovdan yaroqli; 7,7 foizi quruq quduq holati"),
           ("96–97 % · 52–55 %", "yaroqli o'lchovlar: sath sayoz va sath chuqur massivlarda"),
           ("ρ = +0,82", "viloyatning 14 tumanida tasdiqlandi (1 973 quduq)")], w=4.5)
picture(sl, 'map2_data_quality.png', 5.65, 1.85, 6.7, 5.0)

# =============== 8. SATH DINAMIKASI ===============
sl = new(notes="Ko'p yillik o'zgarish faqat 79 ta doimiy quduq bo'yicha baholandi. Sath 1,57 m dan 2,05 m gacha chuqurlashgan, yiliga 3–4 sm. "
         "Tekshiruvsiz hisob tezlikni 1,3 baravar oshirib ko'rsatadi. Oltita massivda sath chuqurlashgan, Z.M.Bobur massivida esa chuqurlashmagan. "
         "Yil ichida sath iyul oxirida eng sayoz, shuning uchun drenaj tizimini yozgi sath bilan baholash kerak.")
header(sl, "III bob · 3.1-§ Sath dinamikasi", "Doimiy quduqlarda sath 16 yilda qariyb 0,5 m chuqurlashgan")
stats(sl, [("1,57 → 2,05 m", "79 doimiy quduq, 2009–2025; yiliga 0,030–0,037 m"),
           ("1,3 baravar", "tekshiruvsiz hisob tezlikni shuncha oshirib ko'rsatadi"),
           ("Z.M.Bobur", "chuqurlashmagan; qolgan 6 massivda 3,3–5,8 sm/yil"),
           ("0,48 m", "yil ichidagi tebranish; iyul oxirida eng sayoz")], w=4.3)
picture(sl, 'ch3_dynamics.png', 5.45, 1.85, 6.9, 5.0)

# =============== 9. SAYOZ SATH VA SHO'RLANISH ===============
sl = new(notes="Kriging xaritasi sayoz sathli maydonni o'nlab baravar kam ko'rsatadi: yozda quduqlarning 24 foizida sath 1,5 m dan sayoz, xaritada esa "
         "bunday maydon 0,4 foiz. Shuning uchun sayoz sath ehtimoli xaritasi taklif etildi: Mash'al, Z.M.Bobur va Istiqlolda maydonning 44–66 foizida "
         "ehtimol 0,3 dan katta. Sho'rlanish xavfi ham shu massivlarda: 111 quduqdan 56 tasi, ularning 82 foizi shu uch massivda.")
header(sl, "III bob · 3.2-§ Xavfli hududlar", "Oddiy xarita xavfli maydonni o'nlab baravar kam ko'rsatadi")
stats(sl, [("24 % ↔ 0,4 %", "yozda sayoz (<1,5 m) quduqlar va kriging xaritasidagi maydon"),
           ("44–66 %", "Istiqlol, Z.M.Bobur, Mash'al maydonida xavf ehtimoli > 0,3"),
           ("56 / 111", "quduq sho'rlanish xavfida; 82 % shu uch massivda"),
           ("90 quduq", "bundan ortiq quduq xarita aniqligini oshirmaydi")], w=4.3)
picture(sl, 'fig36_summer_prob.png', 5.45, 1.85, 6.9, 5.0)

# =============== 10. DRENAJ TARMOG'I ===============
sl = new(notes="Har bir quduq uchun kollektorgacha masofa va tarmoq zichligi hisoblandi. Sath kollektorga yaqin joylarda sayozroq, ρ = +0,42 va −0,47; "
         "bog'lanish 0,8–1,0 km gacha. Sababi — kollektorlar tabiatan sath sayoz joylarga qurilgan. Demak, drenaj samarasini turli joylarni emas, "
         "bir joyni vaqt bo'yicha solishtirib baholash kerak. Vaqt bo'yicha uzoqda sath tezroq chuqurlashgan: yiliga 6,3 va 1,8 sm.")
header(sl, "III bob · 3.3-§ Sath va drenaj tarmog'i", "Kollektorlar sath sayoz joylarga qurilgan")
stats(sl, [("ρ = +0,42 · −0,47", "masofa va tarmoq zichligi bilan bog'lanish"),
           ("0,8–1,0 km", "bog'lanish masofasi; massivlar ichida ham saqlanadi"),
           ("6,3 vs 1,8 sm/yil", "800 m dan uzoqda va 150 m gacha chuqurlashish"),
           ("Xulosa", "drenaj samarasini bir joyni vaqt bo'yicha solishtirib baholash kerak")], w=4.3)
picture(sl, 'map3_collector_zones.png', 5.45, 1.85, 6.9, 5.0)

# =============== 11. TIZIM HOLATI VA DRENAJ MODULI ===============
sl = new(notes="Kollektorlar yoshi medianasi 61 yil; ta'mir yili yoshi, uzunligi va sarfiga bog'liq emas — ta'mir dasturlar bo'yicha o'tkazilgan. "
         "Ichki zovurlarning 64,7 foizida ta'mir qayd etilmagan. Talab etiladigan drenaj moduli iyulda 0,16–0,66 l/(s·ga); 2025-yilda o'lchangan "
         "zovur oqimi 0,37 — hisob oralig'iga tushadi. Kadastrdagi sarflar bo'yicha 90 tadan 27–48 ta kollektor sarfi talabdan past.")
header(sl, "III bob · 3.4-§ Tizim holati va drenaj moduli", "Ta'mir holatga qarab emas, dasturlar bo'yicha o'tkazilgan")
grid(sl, [("Kollektorlar yoshi", "61 yil", "medianasi; ta'mir yili yosh, uzunlik va sarfga bog'liq emas"),
          ("Ichki zovurlar", "64,7 %", "uzunligida ta'mir qayd etilmagan — eng zaif bo'g'in"),
          ("Talab etiladigan modul, iyul", "0,16–0,66", "l/(s·ga), FAO-56 suv balansi; 27–48 / 90 kollektor sarfi talabdan past"),
          ("Mustaqil tekshiruv, 2025", "0,37", "l/(s·ga) — o'lchangan zovur oqimi hisob oralig'iga tushadi", True)],
     2)

# =============== 12. TA'MIR TA'SIRI ===============
sl = new(notes="Ta'mir ta'siri ta'mirlangan 28 ta kollektor yonidagi 36 ta quduq va uzoqdagi 45 ta quduqni solishtirib baholandi. Natija −0,14 m, "
         "ishonch oralig'i −0,34 … +0,06 m — ta'sir aniqlanmadi. Bu ta'mir foydasiz degani emas: 0,20 m lik ta'sirni aniqlash uchun taxminan 95 ta quduq kerak, "
         "hozir 36 ta. Asosiy natija — o'lchash usuli va kuzatuv tarmog'iga aniq talab.")
header(sl, "III bob · 3.5-§ Ta'mir ta'siri", "Ta'mir samarasini o'lchash uchun nima kerakligi aniqlandi")
stats(sl, [("−0,14 m", "baho; 95 % oraliq −0,34 … +0,06 m — ta'sir aniqlanmadi"),
           ("36 / 45 quduq", "28 ta ta'mirlangan kollektor yonida va uzoqda"),
           ("≈95 quduq", "0,20 m lik ta'sirni aniqlash uchun kerak (hozir 36)"),
           ("Natija", "o'lchash usuli + monitoring tarmog'iga son talabi")], w=4.3)
picture(sl, 'ch4_event_study.png', 5.45, 1.85, 6.9, 5.0)

# =============== 13. XARAJATLAR ===============
sl = new(notes="1 km ta'mirning 2026-yil narxlaridagi medianasi 348 mln so'm; yengil tozalash 34, kapital ta'mir 368 mln so'm/km. 48,2 mlrd so'm "
         "meliorativ xavfga qarab taqsimlanmagan: xavf yuqori Z.M.Boburga gektariga o'rtachadan kam ajratilgan. Ta'mir turini o'zan holatiga qarab tanlash "
         "22–44 foiz tejashi mumkin; bu taxminiy baho.")
header(sl, "III bob · 3.5-§ Ta'mir xarajatlari", "Mablag' meliorativ xavfga qarab taqsimlanmagan")
stats(sl, [("348 mln so'm/km", "ta'mir narxi medianasi (2026-yil narxlarida)"),
           ("34 vs 368", "mln so'm/km: yengil tozalash va kapital ta'mir"),
           ("Z.M.Bobur", "xavf yuqori, lekin gektariga o'rtachadan kam mablag'"),
           ("22–44 %", "tejash imkoniyati (10,7–21,3 mlrd so'm), taxminiy")], w=4.3)
picture(sl, 'map7_repair_cost.png', 5.45, 1.85, 6.9, 5.0)

# =============== 14. USTUVORLIK VA TAVSIYALAR ===============
sl = new(notes="Massivlar uch guruhga ajratildi. Birinchi navbatda Z.M.Bobur va Istiqlolda tarmoqni tekshirish va ta'mirlash, Mash'alda sug'orishni yaxshilash "
         "va minerallashuvni o'lchash kerak. Monitoring bo'yicha 15 ta tavsiya berildi, to'qqiztasi qo'shimcha mablag' talab qilmaydi: ma'lumotlarni majburiy "
         "tekshirish, quduqlarni chuqurlashtirish, ta'mir daftarini yuritish va boshqalar.")
header(sl, "III bob · 3.6-§ Ustuvorlik va tavsiyalar", "Mablag' birinchi navbatda qayerga yo'naltiriladi")
stats(sl, [("I guruh", "Z.M.Bobur, Istiqlol — drenaj tarmog'ini tekshirish va ta'mirlash"),
           ("II guruh", "Mash'al — sug'orishni yaxshilash, minerallashuvni o'lchash"),
           ("III guruh", "U.Qoraboyev, T.Mirzayev, Paxtakor, M.To'jiboyev; Y.Oxunboboyev — monitoringni tiklash"),
           ("15 tavsiya", "9 tasi mablag'siz: majburiy tekshiruv, quduqlarni chuqurlashtirish, ta'mir daftari")], w=4.3, gap=0.1)
picture(sl, 'map8_priority.png', 5.45, 1.85, 6.9, 5.0)

# =============== 15. ILMIY YANGILIK ===============
sl = new(notes="Ilmiy yangilik yettita natijadan iborat; har biri bitta vazifaga mos. Bir jumlada: tizimni baholashdan oldin ma'lumotni baholash usuli ishlab chiqildi va bu bosqich tashlansa "
         "xulosalar qanchalik buzilishi son bilan ko'rsatildi — o'zgarish tezligi 1,3 baravar oshadi, xavfli maydon o'nlab baravar kam ko'rinadi.")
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

# =============== 16. AMALIY NATIJALAR VA NASHRLAR ===============
sl = new(notes="Amaliy natijalar: tumanning GAT bazasi, viloyatda sinalgan tekshiruv dasturi, xavf xaritalari, ta'mirning haqiqiy narxi va 15 ta tavsiya; "
         "natijalardan tumanga topshirilgan tavsiyanomada foydalanildi. Mavzu bo'yicha 5 ta ish chop etildi — Mashinasozlik jurnalida maqola va 4 ta "
         "konferensiya materiali; yana 4 ta ish chop etishga tayyor. Dissertatsiya matni to'liq yozildi: 114 bet, 139 manba.")
header(sl, "IV bob · 4.2-§ Amaliy natijalar va ilmiy ishlar", "Uch yilda bajarilgan ishlar natijasi")
grid(sl, [("GAT bazasi", "5 qatlam", "quduqlar, kollektorlar, kanallar, massivlar; GIS Cloud interaktiv xaritasi"),
          ("Tekshiruv dasturi", "914 169", "o'lchovda viloyat miqyosida sinalgan"),
          ("Tavsiyanoma", "2026", "natijalar Marhamat tumani uchun tavsiyanomada foydalanildi"),
          ("Chop etilgan", "5 ta ish", "1 maqola — Mashinasozlik jurnali (OAK), 2026, №2; 4 ta konferensiya materiali"),
          ("Chop etishga tayyor", "4 ta ish", "xorijiy va OAK jurnallari uchun maqolalar; 2 ta xalqaro konferensiya materiali"),
          ("Dissertatsiya", "114 bet", "matn to'liq yozildi; 139 manba; avtoreferat 3 tilda", True)],
     3)

# =============== 17. XULOSALAR ===============
sl = new(notes="Asosiy xulosalar ekranda. Eng muhimi: monitoring ma'lumotlari tekshirilmasa xulosalar buziladi; ta'mir samarasini o'lchash uchun kuzatuv tarmog'i "
         "qayta loyihalanishi kerak; mablag' birinchi navbatda Z.M.Bobur va Istiqlolga yo'naltirilishi kerak. Himoyagacha tayyor ishlarni chop ettirish, "
         "seminarda muhokama va hujjatlarni topshirish rejalashtirilgan.")
header(sl, "Xulosalar", "Asosiy natijalar va himoyagacha reja")
y = bullets(sl, ["Monitoring nuqsonlari tasodifiy emas: sath chuqur joylarda to'plangan (85,2 % yaroqli; 14 tumanda tasdiqlandi)",
                 "Sath 2009–2025-yillarda 1,57 m dan 2,05 m gacha chuqurlashgan; Z.M.Boburda chuqurlashmagan",
                 "Kriging xavfli maydonni o'nlab baravar kam ko'rsatadi; 56/111 quduq sho'rlanish xavfida",
                 "Drenaj samarasini joylarni emas, vaqtni solishtirib baholash kerak; ta'mir ta'siri uchun ≈95 quduq kerak",
                 "Mablag' xavfga qarab taqsimlanmagan; ta'mir turini tanlash 22–44 % tejashi mumkin"], w=10.3, size=18, gap=0.18)
rect(sl, X0, 5.75, 10.3, 1.0, 'panel')
text(sl, X0 + 0.25, 5.85, 9.8, 0.8, "**Himoyagacha:** tayyor ishlarni chop ettirish, konferensiyalarda ma'ruza, yakuniy tahrir, kafedra va ilmiy seminar muhokamasi, hujjatlarni topshirish", 16, 'ink', anchor=MSO_ANCHOR.MIDDLE)

# =============== 18. RAHMAT ===============
sl = new(True, "E'tiboringiz uchun rahmat. Savollaringizga javob berishga tayyorman.")
text(sl, X0, 2.6, W0, 1.0, "E'tiboringiz uchun rahmat!", 40, 'light', bold=True)
text(sl, X0, 3.7, W0, 0.5, "Savollaringizga javob berishga tayyorman", 20, 'pale')
text(sl, X0, 5.9, 7, 0.35, "Sirochov Abdumutalib · tayanch doktorant, 05.09.06", 18, 'light', bold=True)

prs.save(OUT)
print(N[0], 'slayd ->', OUT)
