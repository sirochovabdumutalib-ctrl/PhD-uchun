"""Ilovasiz nusxa uchun asosiy matndagi ilovalarga havolalarni olib tashlash.
13_build_docx.py ILOVASIZ=1 bilan ishga tushirilganda ishlatiladi; text/*.md o'zgarmaydi."""
import re

N = r"\d+(?:[–-]\d+)?"
ILV = rf"{N}(?: va {N})?-ilova(?:lar)?"


def clean(t):
    # 0) aniq iboralar
    fix = {
        ' va ilovalardan iborat': 'dan iborat',
        'Massivlarning asosiy tavsifi 3-ilovada, ularning xarita': 'Massivlarning xarita',
        ' (u yerda har bir tahlilga kiritilgan quduqlar soni ham bor)': '',
        ' Ikki hujjatning solishtiruvi 55-ilovada, tavsiyanoma jadvallari va rasmlari 56–73-ilovalarda.': '',
        '(2.5-§; 74-ilova)': '(2.5-§)',
        '— 54-ilovadagi tavsiyalar': '— 4.5-§ dagi tavsiyalar',
        '54-ilovadagi 15 ta tavsiyaning': '4.5-§ dagi 15 ta tavsiyaning',
    }
    for a, b in fix.items():
        t = t.replace(a, b)
    t = re.sub(r'; yordamchi jadval va rasmlar \d+ ta ilovada berilgan', '', t)
    verbs = r"(?:keltirilgan|ko[’']rsatilgan|berilgan|umumlashtirilgan|jamlangan)"
    # 1) "...; ... N-ilovada keltirilgan." bo'lagi
    t = re.sub(rf";[^.!?;\n]*?{N}-ilova(?:da|larda)[^.!?;\n]*?{verbs}\.", '.', t)
    # 2) "Natijalar N-ilova va 3.2-rasmda" / "3.5-rasm va N-ilovada"
    t = re.sub(rf"{N}-ilova va (\d\.\d+-(?:rasm|jadval))", r"\1", t)
    t = re.sub(rf"(\d\.\d+-(?:rasm|jadval)) va {N}-ilovada", r"\1da", t)
    # 3) faqat ilovaga yo'naltiruvchi gaplar
    t = re.sub(rf"(?<=[.!?:])\s+[^.!?;\n]*?{N}-ilova(?:da|larda)(?: va {N}-ilovada)?[^.!?;\n]*?{verbs}\.", '', t)
    # 4) qavs ichidagi havolalar
    t = re.sub(rf"\s*\({N}-ilova va {N}-ilova\)", '', t)
    t = re.sub(rf"\s*\((?:massivlar bo[’']yicha )?{ILV}(?:da)?(?:, [a-c])?\)", '', t)
    t = re.sub(rf"\({ILV}(?:, [a-c])?; ", '(', t)
    t = re.sub(rf" va {ILV}(?:, [a-c])?\)", ')', t)
    t = re.sub(rf"\({ILV}(?:, [a-c])? va ", '(', t)
    # 5) gap ichidagi iboralar
    t = re.sub(rf"{N}-ilovadan ko[’']rinadiki, (\w)", lambda m: m.group(1).upper(), t)
    return t


def leftovers(t):
    return [s for s in re.split(r'(?<=[.!?])\s+', t) if re.search(r'\d-ilova', s)]
