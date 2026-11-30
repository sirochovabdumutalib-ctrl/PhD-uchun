"""wells_metrics.csv dagi sath ustunlarini 2009–2025-yillar bo'yicha yangilash (06-skript qayta ishga tushirilmaydi, chunki u tarmoq
ko'rsatkichlarini qayta hisoblab, faylni buzadi). Ta'rif 06-skriptdagidek: mustaqil kuzatuv ma'lumotlari mavjud bo'lmagan yillar (2010, 2013, 2017)
olinmaydi, sm da yozilgan qiymatlar 100 ga bo'linadi, 1-qoida bo'yicha yaroqsiz quduq-yillar chiqariladi (summary_rows.rule1_table);
avval yil ichida, keyin yillar bo'yicha o'rtacha. Yangilanadigan ustunlar: n_years, n_valid_years, level_mean_m,
level_2019_2025_m (oldingi level_2019_2024_m o'rniga), level_2009_2016_m. Yozgi sath 46-skript bilan yangilanadi."""
import os, sys, numpy as np, pandas as pd
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0, 'scripts')
from carto import nkey
from summary_rows import rule1_table

L = pd.read_csv('data/gw_levels_long.csv'); L = L[~L.year.isin({2010, 2013, 2017})].copy(); L['well'] = L.well_no.map(nkey)
L['level'] = np.where(L.level_m > 20, L.level_m / 100, L.level_m)
g = rule1_table(L, ['year', 'well'])
ok = g[~g['const']][['year', 'well']]
A = L.merge(ok, on=['year', 'well']).groupby(['well', 'year'])['level'].mean().reset_index()
n_years = L.groupby('well').year.nunique(); n_valid = A.groupby('well').year.nunique()
mean_all = A.groupby('well')['level'].mean()
recent = A[A.year >= 2019].groupby('well')['level'].mean(); early = A[A.year <= 2016].groupby('well')['level'].mean()

W = pd.read_csv('data/wells_metrics.csv'); k = W.well_no.map(nkey)
old = W.get('level_2019_2024_m', W.get('level_2019_2025_m')).copy()
W['n_years'] = k.map(n_years).fillna(0).astype(int); W['n_valid_years'] = k.map(n_valid).fillna(0).astype(int)
W['level_mean_m'] = k.map(mean_all).round(3); W['level_2009_2016_m'] = k.map(early).round(3)
W['level_2019_2025_m'] = k.map(recent).round(3)
if 'level_2019_2024_m' in W: W = W.drop(columns='level_2019_2024_m')
cols = list(W.columns); cols.remove('level_2019_2025_m'); cols.insert(cols.index('level_2009_2016_m'), 'level_2019_2025_m'); W = W[cols]
W.to_csv('data/wells_metrics.csv', index=False)
d = (W.level_2019_2025_m - old).abs()
print('quduqlar', len(W), '| 2019–2025 sathi bor:', int(W.level_2019_2025_m.notna().sum()), '(oldin', int(old.notna().sum()), ')',
      '| o‘rtacha o‘zgarish', round(float(d.mean()), 3), 'max', round(float(d.max()), 3))
