"""Xorijiy maqola uchun rasmlarning inglizcha nusxalari: out/nashrlar/maqola_EN/figures/Figure{1..5}, FigureS1.{png,pdf}.

Asl skriptlar o'zgartirilmaydi: har biri xotirada o'qilib, yozuvlari inglizchaga, o'nli vergul nuqtaga almashtiriladi,
chiqish yo'li maqola papkasiga, yon natija fayllari (results/...) esa vaqtinchalik papkaga yo'naltiriladi va shu holda bajariladi.
Hisob va raqamlar dissertatsiyadagi rasmlar bilan bir xil.  Ishlatish: python3 scripts/76_maqola_EN_rasmlar.py
"""
import os, sys, re, types, tempfile, shutil, glob

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT); sys.path.insert(0, os.path.join(ROOT, 'scripts'))
OUT = 'out/nashrlar/maqola_EN/figures'
TMP = tempfile.mkdtemp()
os.makedirs(OUT, exist_ok=True)

COMMON = {
    "replace('.', ',')": "replace('.', '.')", 'replace(".", ",")': 'replace(".", ".")',
    'Proyeksiya: WGS 84 / UTM 43N.': 'Projection: WGS 84 / UTM 43N.',
    'Asos: Copernicus GLO-30 relyef soyasi.': 'Base: Copernicus GLO-30 hillshade.',
}

TR = {
    '30_map1_location': {
        "'OʻZBEKISTON'": "'UZBEKISTAN'", "'QOZOGʻISTON'": "'KAZAKHSTAN'", "'QIRGʻIZISTON'": "'KYRGYZSTAN'",
        "'TOJIKISTON'": "'TAJIKISTAN'", "'TURKMANISTON'": "'TURKMENISTAN'", "'AFGʻONISTON'": "'AFGHANISTAN'",
        "'Andijon viloyati'": "'Andijan region'", "'Namangan v.'": "'Namangan reg.'", "+ ' t.'": "+ ' d.'",
        "'Tuman chegarasi'": "'District boundary'", "'Massivlar chegarasi'": "'Block (massif) boundaries'",
        "'Kollektorlar (kadastr\\nnomi biriktirilgan)'": "'Collectors linked\\nto the cadastre'",
        "'Boshqa kollektor\\nva zovurlar'": "'Other collectors\\nand drains'",
        "'Sugʻorish kanallari'": "'Irrigation canals'", "'Kuzatuv quduqlari'": "'Observation wells'",
        "'Gorizontallar, m'": "'Contours, m'", "'Shartli belgilar'": "'Legend'", "'Mutlaq balandlik, m'": "'Elevation, m a.s.l.'",
        "Manbalar: tiklangan geomaʼlumotlar bazasi (2.3-§); relyef — Copernicus GLO-30 DEM (© ESA/DLR), soyasi vertikal 2,5 marta boʻrttirilgan;\\n":
            "Sources: reconstructed GIS database (this study); relief — Copernicus GLO-30 DEM (© ESA/DLR), hillshade with 2.5× vertical exaggeration;\\n",
        "maʼmuriy chegaralar (a, b) — geoBoundaries (CC BY 4.0).": "administrative boundaries (a, b) — geoBoundaries (CC BY 4.0).",
    },
    '31_map2_data_quality': {
        "'≥ 3 yil oʻzgarmas\\nqator'": "'Constant record\\nin ≥ 3 years'",
        "'Yaroqli oʻlchovlar ulushi, %'": "'Share of valid records, %'",
        "< 0: pasport bilan\\nnomuvofiq (": "< 0: inconsistent\\nwith passport (",
        "Chuqurlik nomaʼlum (": "Depth unknown (",
        "'Quduq tubigacha zaxira, m\\n(chuqurlik − 2019–2025-yillar oʻrtacha sathi)'": "'Margin to well bottom, m\\n(well depth − mean level 2019–2025)'",
        "Massiv yozuvlarida: a — yaroqli oʻlchovlar ulushi (3.1-§, oʻlchovlar soni boʻyicha), b — zaxira medianasi. ":
            "Block labels: a — share of valid records (by number of records), b — median margin. ",
        "\\nKuzatuv davri 2009–2025 (2010, 2013, 2017-yillar — mustaqil kuzatuvsiz, chiqarilgan); koordinatasi aniqlangan {len(w)} ta quduq.":
            "\\nPeriod 2009–2025 (2010, 2013 and 2017 excluded: no independent observations); {len(w)} wells with coordinates.",
        "'results/map2_wells.csv'": f"'{TMP}/map2_wells.csv'",
    },
    '32_map3_collector_zones': {
        "Yozgi oʻlchov yoʻq (": "No summer data (",
        "'Yozgi sath (iyul–avgust,\\n2019–2025), m'": "'Summer water-table depth\\n(July–August, 2019–2025), m'",
        "'Kollektorgacha masofa\\n(tuman maydonidan ulushi)'": "'Distance to collector\\n(share of district area)'",
        "'< −1 (koʻtarilish)'": "'< −1 (rise)'", "'> +6 (chuqurlashish)'": "'> +6 (deepening)'",
        "'Boʻsh belgi: p ≥ 0,05'": "'Open symbol: p ≥ 0.05'", "Qator < 8 yil (": "Series < 8 years (",
        "'Sathning oʻzgarish tezligi (Sen qiyaligi),\\nsm/yil; toʻldirilgan: p < 0,05'": "'Rate of water-table change (Sen slope),\\ncm/yr; filled: p < 0.05'",
        "Zonalar — tumandagi barcha kollektor va zovurlardan bufer (2.3-§ qatlami); quduqgacha masofa shu qatlam boʻyicha. ":
            "Zones are buffers around all digitised collectors and drains; well distances use the same layer. ",
        "\\nTekshirilgan oʻlchovlar (3.1-§); oʻzgarish tezligi — yillik oʻrtachalar boʻyicha Sen qiyaligi, Mann–Kendall mezoni; {len(D)} ta quduq.":
            "\\nScreened records; rate of change — Sen slope of annual means, Mann–Kendall test; {len(D)} wells.",
        "'results/map3_zones.json'": f"'{TMP}/map3_zones.json'", "'results/map3_wells.csv'": f"'{TMP}/map3_wells.csv'",
    },
    '39_fig23_gis_layers': {
        "('Kuzatuv quduqlari', 'nuqta · 202 ta', 'quduq raqami; sath va minerallashuv (2024-04-01);\\npasport; kollektor/kanalgacha masofa; 1 km radiusdagi\\nkollektorlar uzunligi; 2009–2025 tekshirilgan oʻrtacha sath')":
            "('Observation wells', 'point · 202', 'well ID; level and salinity (1 April 2024);\\npassport; distance to collector/canal; collector\\nlength within 1 km; screened mean level 2009–2025')",
        "('Kollektorlar', 'chiziq · 332 boʻlak · 214,6 km', 'boʻlak uzunligi; kadastrdagi nomi (130 boʻlak,\\n60 kollektor); foydalanishga topshirilgan va\\noxirgi taʼmir yili')":
            "('Collectors', 'line · 332 segments · 214.6 km', 'segment length; cadastre name (130 segments,\\n60 collectors); year commissioned and\\nyear of last repair')",
        "('Sugʻorish kanallari', 'chiziq · 426 boʻlak · 170,9 km', 'boʻlak uzunligi')": "('Irrigation canals', 'line · 426 segments · 170.9 km', 'segment length')",
        "('Massivlar', 'poligon · 8 ta', 'nomi; umumiy va sugʻoriladigan maydon')": "('Blocks (massifs)', 'polygon · 8', 'name; total and irrigated area')",
        "('Tuman chegarasi', 'poligon · 1 ta', '329 km² (xarita boʻyicha)')": "('District boundary', 'polygon · 1', '329 km² (from the map)')",
        "('Relyef modeli (qoʻshimcha)', 'raster · 30 m', 'Copernicus GLO-30, UTM 43N ga\\nqayta proyeksiyalangan')":
            "('Elevation model (auxiliary)', 'raster · 30 m', 'Copernicus GLO-30, reprojected\\nto UTM 43N')",
        "'Barcha vektor qatlamlar GeoJSON formatida, WGS 84 da saqlanadi; hisoblar WGS 84 / UTM 43N da bajariladi. Monitoring jadvallari (2009–2025) qatlamga quduq raqami, '":
            "'Vector layers are stored as GeoJSON in WGS 84; computations are done in WGS 84 / UTM 43N. Monitoring tables (2009–2025) are joined by well ID and the '",
        "'\\nmeliorativ kadastr (2021) kollektor nomi orqali bogʻlanadi (2.3-§). Qatlamlar haqiqiy geometriya boʻyicha, qiya proyeksiyada (masshtabsiz) koʻrsatilgan.'":
            "'\\nreclamation cadastre (2021) by collector name. Layers show true geometry in an oblique view (not to scale).'",
    },
    '42_fig36_summer_prob': {
        "'Iyul–avgustdagi sizot suvi sathi (2019–2025), m'": "'July–August water-table depth (2019–2025), m'",
        "'Sath 1,5 m dan sayoz boʻlish ehtimoli (qora chiziq — 0,3)'": "'Probability of depth < 1.5 m (black line — 0.3)'",
        "Oddiy kriging, eksponensial variogramma (qisman plato ": "Ordinary kriging, exponential variogram (partial sill ",
        "' km, nagget '": "' km, nugget '",
        "ta quduq. Xarita eng yaqin quduqqacha 1,5 km dan oshmaydigan va tuman ichidagi hudud uchun koʻrsatilgan. Chiziqlar — kollektorlar.":
            "wells. Shown inside the district where the nearest well is within 1.5 km. Lines — collectors.",
        "'\\nb da massiv yozuvida — ehtimollik 0,3 dan katta maydon ulushi.'": "'\\nb: block labels give the share of area with probability > 0.3.'",
    },
    '60_charts': {
        "'Tekshirilmagan maʼlumot, barcha quduqlar'": "'Unscreened data, all wells'",
        "f'Tekshirilgan, doimiy kuzatilgan quduqlar ({t[\"panel_wells\"]} ta)'": "f'Screened panel ({t[\"panel_wells\"]} wells)'",
        "'Yil'": "'Year'", "'Sizot suvi sathi, m'": "'Water-table depth, m'", "'Oʻn kunlik'": "'Decade (ten-day period)'",
        "'iyul–avgust'": "'July–August'",
        "b.set_xticks(range(2, 37, 3), MONTHS)": "b.set_xticks(range(2, 37, 3), MONTHS, rotation=45)",
    },
}
FIG = {'30_map1_location': ('map1_location', 'Figure1_study_area'), '39_fig23_gis_layers': ('fig23_gis_layers', 'FigureS1_GIS_database'),
       '31_map2_data_quality': ('map2_data_quality', 'Figure2_data_validity'), '60_charts': ('ch3_dynamics', 'Figure3_water_table_trend'),
       '42_fig36_summer_prob': ('fig36_summer_prob', 'Figure4_kriging_probability'), '32_map3_collector_zones': ('map3_collector_zones', 'Figure5_collector_zones')}
MONTHS_EN = "['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']"


def decimal_points(src):
    """Matn qatorlaridagi o'nli vergulni (1,5 → 1.5) almashtirish; kod qismiga tegmaydi."""
    out = []
    for line in src.split('\n'):
        res, q = [], None
        for i, ch in enumerate(line):
            if q is None and ch in '\'"':
                q = ch
            elif q is not None and ch == q and line[i - 1] != '\\':
                q = None
            if ch == ',' and q is not None and 0 < i < len(line) - 1 and line[i - 1].isdigit() and line[i + 1].isdigit():
                ch = '.'
            res.append(ch)
        out.append(''.join(res))
    return '\n'.join(out)


def patched(path, extra):
    src = open(path, encoding='utf-8').read()
    for a, b in {**COMMON, **extra}.items():
        src = src.replace(a, b)
    return decimal_points(src)


def load_module(name, extra=None):
    mod = types.ModuleType(name); mod.__file__ = os.path.join(ROOT, 'scripts', f'{name}.py')
    sys.modules[name] = mod
    exec(compile(patched(mod.__file__, extra or {}), mod.__file__, 'exec'), mod.__dict__)
    return mod


load_module('chartkit', {"['Yan', 'Fev', 'Mar', 'Apr', 'May', 'Iyn', 'Iyl', 'Avg', 'Sen', 'Okt', 'Noy', 'Dek']": MONTHS_EN,
                         ".replace('-', '−')": ".replace('-', '−')"})
load_module('carto', {"'Sh', transform=ax.transAxes": "'N', transform=ax.transAxes"})


def simple_export(fig, stem, *a, **k):
    for ext in ('png', 'pdf'):
        fig.savefig(f'{stem}.{ext}', dpi=600 if ext == 'png' else None, metadata={'Author': 'Sirochov A.'} if ext == 'pdf' else None)
    import matplotlib.pyplot as _plt; _plt.close(fig)


sys.modules['carto'].export = simple_export; sys.modules['chartkit'].export = simple_export

missing = []
for script, (stem, newname) in FIG.items():
    path = os.path.join(ROOT, 'scripts', f'{script}.py')
    tr = dict(TR[script]); tr[f"'figures/{stem}'"] = f"'{OUT}/{newname}'"
    src = patched(path, tr)
    for k in tr:
        if k not in open(path, encoding='utf-8').read():
            missing.append((script, k[:60]))
    g = {'__name__': '__main__', '__file__': path}
    argv = sys.argv; sys.argv = [path, 'dynamics'] if script == '60_charts' else [path]
    try:
        exec(compile(src, path, 'exec'), g)
    finally:
        sys.argv = argv
    os.chdir(ROOT)
    print('ok', newname)

for f in glob.glob(f'{OUT}/*'):
    if not f.endswith(('.png', '.pdf')):
        os.remove(f)
shutil.rmtree(TMP, ignore_errors=True)
if missing:
    print('TOPILMAGAN almashtirishlar:', *missing, sep='\n  ')
