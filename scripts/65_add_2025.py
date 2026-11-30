"""2025-yil kuzatuv quduqlari sathini bazaga qo'shish (viloyat meliorativ ekspeditsiyasi: «... Сизот Сувлар Сатхи бўйича 2025 йилга бўлган МАЪЛУМОТ», 14 ta tuman varag'i).
- Marhamat → data/gw_levels_long.csv (year, well_no, decade, level_m)
- barcha tumanlar → data/region_levels_long.csv (year, district, well_no, decade, level_m)
Qayta ishga tushirilsa, avval 2025-yil qatorlari o'chiriladi (idempotent). «Ўртача», «N та», «Туман б-ча Жами» kabi jami qatorlari olinmaydi.
Foydalanish: python3 scripts/65_add_2025.py <xls>"""
import sys, os, re, xlrd, numpy as np, pandas as pd
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0, 'scripts')
from summary_rows import is_ta_row

SHEETS = {'Анд. р-н': 'Andijon', 'Асака': 'Asaka', 'Балыкчи': 'Baliqchi', 'Булакбаши': 'Buloqboshi', 'Буз': "Bo'ston", 'Жалакудук': 'Jalaquduq',
          'Избаскан': 'Izboskan', 'Улугнар': "Ulug'nor", 'Мархамат': 'Marhamat', 'Олтинкул': "Oltinko'l", 'Ходжаабад': "Xo'jaobod",
          'Пахтаабад': 'Paxtaobod', 'Шахрихан': 'Shahrixon', 'Кургантепа': "Qo'rg'ontepa"}
YEAR = 2025


def wid(v):
    if v == '' or v is None: return None
    if isinstance(v, float): return str(int(v)) if v == int(v) else str(v)
    s = str(v).strip()
    return s[:-2] if s.endswith('.0') else (s or None)


def num(v):
    try: return float(str(v).replace(',', '.'))
    except ValueError: return np.nan


b = xlrd.open_workbook(sys.argv[1]); rows = []; info = {}
for name, dist in SHEETS.items():
    sh = b.sheet_by_name(name)
    hr = next((r, c) for r in range(10) for c in range(sh.ncols) if str(sh.cell_value(r, c)).strip().lower().startswith('январ'))
    r0, c0 = hr[0] + 3, hr[1]                                     # sarlavha, dekada va ustun raqamlari qatorlaridan keyin
    # quduq raqami ustuni: dekadalardan oldingi ustunlar ichida eng ko'p raqam yozilgani
    cand = {c: sum(wid(sh.cell_value(r, c)) is not None and re.match(r'^\d+[^\s/,]*$', wid(sh.cell_value(r, c)) or '') is not None
                   for r in range(r0, sh.nrows)) for c in range(1, c0)}
    wc = max(cand, key=cand.get)
    n_skip = 0
    for r in range(r0, sh.nrows):
        lab = str(sh.cell_value(r, 0)).strip().lower()
        w = wid(sh.cell_value(r, wc))
        if not w or 'ўртача' in lab or 'урта' in lab or 'жами' in lab or 'б-ча' in lab or is_ta_row(w):
            n_skip += w is not None; continue
        vals = [num(sh.cell_value(r, c0 + d)) for d in range(36)]
        if np.isnan(vals).all(): continue
        for d, v in enumerate(vals):
            if not np.isnan(v): rows.append((YEAR, dist, w, d + 1, v))
    info[dist] = dict(well_col=wc, skipped=n_skip)
N = pd.DataFrame(rows, columns=['year', 'district', 'well_no', 'decade', 'level_m'])
N = N.drop_duplicates(['district', 'well_no', 'decade'])

R = pd.read_csv('data/region_levels_long.csv', dtype={'well_no': str}); R = R[R.year != YEAR]
prev = R[R.year == R.year.max()]
rep = N.groupby('district').agg(wells=('well_no', 'nunique'), obs=('level_m', 'size'))
rep['common_with_' + str(prev.year.max())] = [len(set(N[N.district == d].well_no) & set(prev[prev.district == d].well_no)) for d in rep.index]
rep['wells_' + str(prev.year.max())] = [prev[prev.district == d].well_no.nunique() for d in rep.index]
print(rep.to_string()); print(info)
pd.concat([R, N]).sort_values(['year', 'district', 'well_no', 'decade']).to_csv('data/region_levels_long.csv', index=False)

G = pd.read_csv('data/gw_levels_long.csv', dtype={'well_no': str}); G = G[G.year != YEAR]
m = N[N.district == 'Marhamat'][['year', 'well_no', 'decade', 'level_m']]
print('Marhamat 2025:', m.well_no.nunique(), 'quduq,', len(m), "o'lchov; 2024 bilan umumiy:", len(set(m.well_no) & set(G[G.year == 2024].well_no)))
pd.concat([G, m]).sort_values(['year', 'well_no', 'decade']).to_csv('data/gw_levels_long.csv', index=False)
