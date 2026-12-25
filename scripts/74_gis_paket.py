"""Dissertatsiyada ishlatilgan GAT qatlamlarini mustaqil tahrirlash uchun bitta paketga yig'ish.

Natija: out/gis_paket/
  Marhamat_GAT.gpkg          — asosiy qatlamlar, UTM 43N (EPSG:32643), QGIS uchun tayyor uslublar bilan
  Mamuriy_chegaralar.gpkg    — davlat, viloyat va tuman chegaralari (EPSG:4326)
  Relyef_DEM30_UTM43.tif     — relyef modeli (30 m)
  geojson_WGS84/             — manba GeoJSON fayllar (o'zgartirilmagan)
  jadvallar/                 — atribut va monitoring jadvallari (CSV)
  OQING.txt                  — qatlamlar va maydonlar tavsifi
Keyin QGIS loyihasi uchun: QT_QPA_PLATFORM=offscreen /usr/bin/python3.12 scripts/75_qgis_loyiha.py
Faqat repozitoriydagi mavjud ma'lumotlar ko'chiriladi va birlashtiriladi; yangi qiymat hisoblanmaydi.
"""
import json, os, shutil, sqlite3
import pandas as pd
import geopandas as gpd

OUT = 'out/gis_paket'
GPKG = f'{OUT}/Marhamat_GAT.gpkg'
UTM = 'EPSG:32643'
MASSIV = {'З.М.Бобур': "Z.M.Bobur", 'Машъал': "Mash'al", 'Истиқлол': 'Istiqlol', 'У.Қорабоев': 'U.Qoraboyev',
          'Т.Мирзаев': 'T.Mirzayev', 'Пахтакор': 'Paxtakor', 'М.Тожибоев': "M.To'jiboyev", 'Й.Охунбобоев': 'Y.Oxunboboyev'}

shutil.rmtree(OUT, ignore_errors=True)
os.makedirs(f'{OUT}/geojson_WGS84'); os.makedirs(f'{OUT}/jadvallar')


def rd(f):
    g = gpd.read_file(f)
    return g.set_crs('EPSG:4326', allow_override=True) if g.crs is None else g


layers = {}

# 1. Tuman chegarasi
g = rd('gis/district.geojson').rename(columns={'name': 'nomi'})
layers['tuman_chegarasi'] = g

# 2. Massivlar
g = rd('gis/massifs.geojson')
g.insert(0, 'massiv', g['massif'].map(MASSIV))
g = g.rename(columns={'massif': 'massiv_manba', 'area_ha': 'maydon_ga', 'irrigated_ha': 'sugoriladigan_ga'})
layers['massivlar'] = g

# 3. Kollektorlar (xaritadan raqamlangan bo'laklar + kadastr ma'lumotlari)
g = rd('gis/collectors_named.geojson').drop(columns=['layer'])
c = pd.read_csv('data/collectors.csv').rename(columns={
    'no': 'kadastr_no', 'class': 'sinf', 'q_end_m3s': 'sarf_oxirida_m3s', 'length_km': 'kadastr_uzunlik_km',
    'service_ha': 'xizmat_maydoni_ga', 'operator': 'tashkilot', 'repair_type': 'tamir_turi', 'repair_pk': 'tamir_pk',
    'repair_org': 'tamir_pudratchi', 'repair_cost_mln': 'tamir_narxi_mln_som', 'balance_value': 'balans_qiymati'})
c = c.drop(columns=['commissioned', 'repair_year'])
g = g.merge(c, left_on='cad_name', right_on='name', how='left').drop(columns=['name'])
g = g.rename(columns={'length_m': 'bolak_uzunligi_m', 'cad_name': 'kadastr_nomi', 'repair_year': 'tamir_yili',
                      'commissioned': 'foydalanishga_topshirilgan'})
layers['kollektorlar'] = g

# 4. Kanallar
g = rd('gis/canals.geojson').drop(columns=['layer']).rename(columns={'length_m': 'uzunlik_m'})
layers['kanallar'] = g

# 5. Kuzatuv quduqlari: tahlilda ishlatilgan 188 ta quduq (2-xarita ro'yxati) + o'lchov va hisob ko'rsatkichlari
q = pd.read_csv('results/map2_wells.csv', dtype={'well': str})
m = pd.read_csv('data/wells_metrics.csv', dtype={'well_no': str}).drop_duplicates('well_no')
z = pd.read_csv('results/map3_wells.csv', dtype={'well_no': str})[['well_no', 'zone', 'summer', 'sen', 'p']].drop_duplicates('well_no')
r = pd.read_csv('results/map4_wells.csv', dtype={'well_no': str})[['well_no', 'mmed', 'risk']].drop_duplicates('well_no')
w = q.rename(columns={'well': 'well_no'})[['well_no', 'massif', 'x_utm43', 'y_utm43', 'n', 'yrs', 'valid', 'const_years', 'depth_m']]
w = w.merge(m.drop(columns=['massif', 'x_utm43', 'y_utm43', 'massif_map']), on='well_no', how='left')
w = w.merge(z, on='well_no', how='left').merge(r, on='well_no', how='left')
w = w.rename(columns={
    'well_no': 'quduq_no', 'massif': 'massiv', 'n': 'olchovlar_soni', 'yrs': 'kuzatuv_yillari', 'valid': 'yaroqli_olchov_foiz',
    'const_years': 'ozgarmas_yillar', 'depth_m': 'quduq_chuqurligi_m', 'dist_collector_m': 'kollektorgacha_m',
    'dist_canal_m': 'kanalgacha_m', 'collector_len_1km_m': 'kollektor_uzunligi_1km_m', 'built_year': 'qurilgan_yil',
    'well_depth_cm': 'pasport_chuqurligi_sm', 'n_years': 'yillar_soni', 'n_valid_years': 'yaroqli_yillar',
    'level_mean_m': 'sath_ortacha_m', 'level_2019_2025_m': 'sath_2019_2025_m', 'level_2009_2016_m': 'sath_2009_2016_m',
    'level_summer_m': 'sath_yozgi_m', 'level_2024_04_m': 'sath_2024_04_m', 'miner_2024_04_gl': 'minerallashuv_2024_04_gl',
    'zone': 'kollektor_zonasi', 'summer': 'sath_yozgi_2019_2025_m', 'sen': 'sen_qiyaligi_m_yil', 'p': 'trend_p',
    'mmed': 'minerallashuv_mediana_gl', 'risk': 'shorlanish_xavfi'})
w = gpd.GeoDataFrame(w, geometry=gpd.points_from_xy(w.x_utm43, w.y_utm43), crs=UTM)
layers['kuzatuv_quduqlari'] = w

for name, g in layers.items():
    g.to_crs(UTM).to_file(GPKG, layer=name, driver='GPKG')

# Uslublar (QGIS gpkg ichidagi layer_styles jadvalidan avtomatik o'qiydi)
def qml(kind, color, width=0.5, outline='60,60,60,255', size=2.4):
    if kind == 'line':
        sym = f'<symbol type="line" name="0" alpha="1"><layer class="SimpleLine"><prop k="line_color" v="{color}"/><prop k="line_width" v="{width}"/></layer></symbol>'
    elif kind == 'fill':
        sym = f'<symbol type="fill" name="0" alpha="1"><layer class="SimpleFill"><prop k="color" v="{color}"/><prop k="outline_color" v="{outline}"/><prop k="outline_width" v="{width}"/></layer></symbol>'
    else:
        sym = f'<symbol type="marker" name="0" alpha="1"><layer class="SimpleMarker"><prop k="color" v="{color}"/><prop k="name" v="circle"/><prop k="size" v="{size}"/><prop k="outline_color" v="{outline}"/></layer></symbol>'
    return f'<!DOCTYPE qgis><qgis version="3.28"><renderer-v2 type="singleSymbol"><symbols>{sym}</symbols></renderer-v2></qgis>'

styles = {'tuman_chegarasi': qml('fill', '0,0,0,0', 0.8, '19,41,61,255'),
          'massivlar': qml('fill', '233,163,94,50', 0.4, '150,100,50,255'),
          'kanallar': qml('line', '70,130,200,255', 0.35),
          'kollektorlar': qml('line', '23,112,107,255', 0.6),
          'kuzatuv_quduqlari': qml('marker', '180,71,59,255', size=2.2)}
con = sqlite3.connect(GPKG)
con.execute('''CREATE TABLE IF NOT EXISTS layer_styles (id INTEGER PRIMARY KEY AUTOINCREMENT, f_table_catalog TEXT,
 f_table_schema TEXT, f_table_name TEXT, f_geometry_column TEXT, styleName TEXT, styleQML TEXT, styleSLD TEXT,
 useAsDefault BOOLEAN, description TEXT, owner TEXT, ui TEXT, update_time DATETIME DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')))''')
for t, s in styles.items():
    con.execute('INSERT INTO layer_styles (f_table_catalog,f_table_schema,f_table_name,f_geometry_column,styleName,styleQML,styleSLD,useAsDefault,description) '
                'VALUES ("","",?,"geom",?,?,"",1,"")', (t, t, s))
con.execute("INSERT OR REPLACE INTO gpkg_contents (table_name, data_type, identifier, description, last_change) "
            "VALUES ('layer_styles', 'attributes', 'layer_styles', '', strftime('%Y-%m-%dT%H:%M:%fZ','now'))")
con.commit(); con.close()

# Ma'muriy chegaralar
adm = f'{OUT}/Mamuriy_chegaralar.gpkg'
for f, n in [('UZB_ADM0', 'ozbekiston'), ('UZB_ADM1', 'viloyatlar'), ('UZB_ADM2', 'tumanlar'), ('KAZ_ADM0', 'qozogiston'),
             ('KGZ_ADM0', 'qirgiziston'), ('TJK_ADM0', 'tojikiston'), ('TKM_ADM0', 'turkmaniston'), ('AFG_ADM0', 'afgoniston')]:
    rd(f'gis/admin/{f}.geojson').to_file(adm, layer=n, driver='GPKG')

shutil.copy('gis/dem/marhamat_dem30_utm43.tif', f'{OUT}/Relyef_DEM30_UTM43.tif')
for f in ['district', 'massifs', 'collectors', 'collectors_named', 'canals', 'wells_2024']:
    shutil.copy(f'gis/{f}.geojson', f'{OUT}/geojson_WGS84/')
shutil.copy('gis/georef.json', f'{OUT}/geojson_WGS84/')
for f in ['data/collectors.csv', 'data/inner_drains.csv', 'data/massif_areas.csv', 'data/wells_metrics.csv',
          'data/wells_passport.csv', 'data/gw_levels_long.csv', 'data/miner_1999_2015.csv', 'data/repair_panel.csv',
          'results/ch4_drainage_modulus.csv', 'results/ch4_repair_costs.csv']:
    shutil.copy(f, f'{OUT}/jadvallar/')

shutil.copy('scripts/74_gis_paket_oqing.txt', f'{OUT}/OQING.txt')

# ArcGIS fayl geobazasi (.gdb): xuddi shu qatlamlar va maydon nomlari
os.makedirs(f'{OUT}/ArcGIS')
def int32(g):
    g = g.copy()
    for col in g.columns:
        if str(g[col].dtype) == 'int64':
            g[col] = g[col].astype('int32')
    return g


for name, g in layers.items():
    int32(g).to_crs(UTM).to_file(f'{OUT}/ArcGIS/Marhamat_GAT.gdb', layer=name, driver='OpenFileGDB',
                                     promote_to_multi=name != 'kuzatuv_quduqlari')
for f, n in [('UZB_ADM0', 'ozbekiston'), ('UZB_ADM1', 'viloyatlar'), ('UZB_ADM2', 'tumanlar'), ('KAZ_ADM0', 'qozogiston'),
             ('KGZ_ADM0', 'qirgiziston'), ('TJK_ADM0', 'tojikiston'), ('TKM_ADM0', 'turkmaniston'), ('AFG_ADM0', 'afgoniston')]:
    int32(rd(f'gis/admin/{f}.geojson')).to_file(f'{OUT}/ArcGIS/Mamuriy_chegaralar.gdb', layer=n, driver='OpenFileGDB', promote_to_multi=True)

# Shapefile: maydon nomi 10 belgidan oshmasligi kerak, shuning uchun qisqartiriladi; to'liq nomlar maydon_nomlari.csv da
os.makedirs(f'{OUT}/Shapefile')
rows = []
for name, g in layers.items():
    short, used = {}, set()
    for col in g.columns:
        if col == 'geometry':
            continue
        s = col[:10]; k = 1
        while s in used:
            s = f'{col[:8]}{k:02d}'; k += 1
        used.add(s); short[col] = s; rows.append({'qatlam': name, 'shapefile_maydoni': s, 'toliq_nomi': col})
    g.to_crs(UTM).rename(columns=short).to_file(f'{OUT}/Shapefile/{name}.shp', driver='ESRI Shapefile', encoding='UTF-8')
pd.DataFrame(rows).to_csv(f'{OUT}/Shapefile/maydon_nomlari.csv', index=False, encoding='utf-8-sig')

# KML (Google Earth): WGS 84
os.makedirs(f'{OUT}/Google_Earth_KML')
for name, g in layers.items():
    nf = {'tuman_chegarasi': 'nomi', 'massivlar': 'massiv', 'kollektorlar': 'kadastr_nomi', 'kuzatuv_quduqlari': 'quduq_no'}.get(name)
    g.to_crs('EPSG:4326').to_file(f'{OUT}/Google_Earth_KML/{name}.kml', driver='KML',
                                   dataset_options={'NameField': nf} if nf else None)
info = {n: (len(g), g.geom_type.iloc[0]) for n, g in layers.items()}
print(json.dumps(info, ensure_ascii=False))
