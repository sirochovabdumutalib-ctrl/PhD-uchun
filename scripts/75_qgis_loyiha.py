"""QGIS loyihasi: out/gis_paket/Marhamat_GAT_loyiha.qgz (74-skriptdan keyin ishga tushiriladi).

Tizim Python va PyQGIS bilan ishlaydi:  QT_QPA_PLATFORM=offscreen /usr/bin/python3.12 scripts/75_qgis_loyiha.py
Qatlamlar Marhamat_GAT.gpkg dan nisbiy yo'l bilan olinadi, shuning uchun paket papkasini istalgan joyga ko'chirish mumkin.
Uslublar gpkg ichiga ham yoziladi (gpkg ni loyihasiz ochganda ham ranglar chiqadi) va QGIS_uslublar/*.qml fayllariga saqlanadi.
Tekshirish uchun maket out/gis_paket/QGIS_uslublar/maket_namuna.png ga chiqariladi.
"""
import os, sys
from qgis.core import (QgsApplication, QgsProject, QgsVectorLayer, QgsRasterLayer, QgsCoordinateReferenceSystem,
                       QgsSymbol, QgsRendererCategory, QgsCategorizedSymbolRenderer, QgsRuleBasedRenderer,
                       QgsGraduatedSymbolRenderer, QgsRendererRange, QgsSingleSymbolRenderer,
                       QgsPalLayerSettings, QgsTextFormat, QgsTextBufferSettings, QgsVectorLayerSimpleLabeling,
                       QgsHillshadeRenderer, QgsSingleBandGrayRenderer, QgsContrastEnhancement,
                       QgsPrintLayout, QgsLayoutItemMap, QgsLayoutItemLabel, QgsLayoutItemLegend, QgsLayoutItemScaleBar,
                       QgsLayoutItemPicture, QgsLayoutPoint, QgsLayoutSize, QgsUnitTypes, QgsLayoutExporter,
                       QgsLegendStyle, QgsMapLayerLegendUtils)
from qgis.PyQt.QtGui import QColor, QFont

ROOT = os.path.abspath('out/gis_paket')
GPKG = f'{ROOT}/Marhamat_GAT.gpkg'
ADM = f'{ROOT}/Mamuriy_chegaralar.gpkg'
STY = f'{ROOT}/QGIS_uslublar'
os.makedirs(STY, exist_ok=True)

app = QgsApplication([], False); app.initQgis()
P = QgsProject.instance()
P.setCrs(QgsCoordinateReferenceSystem('EPSG:32643'))
P.setTitle('Marhamat tumani meliorativ tizimi (GAT bazasi)')
P.writeEntry('Paths', '/Absolute', False)


def vec(path, layer, title):
    lyr = QgsVectorLayer(f'{path}|layername={layer}', title, 'ogr')
    assert lyr.isValid(), layer
    return lyr


def sym(kind, **p):
    s = QgsSymbol.defaultSymbol(kind)
    sl = s.symbolLayer(0)
    if 'color' in p: s.setColor(QColor(p['color']))
    if 'width' in p: s.setWidth(p['width'])
    if 'size' in p: s.setSize(p['size'])
    if 'stroke' in p: sl.setStrokeColor(QColor(p['stroke']))
    if 'stroke_w' in p: sl.setStrokeWidth(p['stroke_w'])
    if 'fill' in p: sl.setFillColor(QColor(p['fill']))
    return s


def label(lyr, field, size=8, color='#13293D'):
    s = QgsPalLayerSettings(); s.fieldName = field; s.enabled = True
    f = QgsTextFormat(); f.setFont(QFont('Arial')); f.setSize(size); f.setColor(QColor(color))
    b = QgsTextBufferSettings(); b.setEnabled(True); b.setSize(0.8); b.setColor(QColor('white')); f.setBuffer(b)
    s.setFormat(f)
    lyr.setLabeling(QgsVectorLayerSimpleLabeling(s)); lyr.setLabelsEnabled(True)


from qgis.core import QgsWkbTypes
GEOM_POLY, GEOM_LINE, GEOM_PT = QgsWkbTypes.PolygonGeometry, QgsWkbTypes.LineGeometry, QgsWkbTypes.PointGeometry

# --- Asosiy qatlamlar ---
tuman = vec(GPKG, 'tuman_chegarasi', 'Tuman chegarasi')
s = sym(GEOM_POLY); s.symbolLayer(0).setFillColor(QColor(0, 0, 0, 0)); s.symbolLayer(0).setStrokeColor(QColor('#13293D')); s.symbolLayer(0).setStrokeWidth(0.8)
tuman.setRenderer(QgsSingleSymbolRenderer(s))

massiv = vec(GPKG, 'massivlar', 'Massivlar')
s = sym(GEOM_POLY); s.symbolLayer(0).setFillColor(QColor(233, 163, 94, 45)); s.symbolLayer(0).setStrokeColor(QColor('#B07A3E')); s.symbolLayer(0).setStrokeWidth(0.45)
massiv.setRenderer(QgsSingleSymbolRenderer(s)); label(massiv, 'massiv', 9)

kanal = vec(GPKG, 'kanallar', 'Sug\'orish kanallari')
kanal.setRenderer(QgsSingleSymbolRenderer(sym(GEOM_LINE, color='#4A86C8', width=0.35)))

koll = vec(GPKG, 'kollektorlar', 'Kollektorlar')
root = QgsRuleBasedRenderer.Rule(None)
r1 = QgsRuleBasedRenderer.Rule(sym(GEOM_LINE, color='#17706B', width=0.7), 0, 0, '"kadastr_nomi" IS NOT NULL', 'Kadastr bilan bog\'langan')
r2 = QgsRuleBasedRenderer.Rule(sym(GEOM_LINE, color='#8FB8B4', width=0.4), 0, 0, '"kadastr_nomi" IS NULL', 'Kadastrda nomi aniqlanmagan')
root.appendChild(r1); root.appendChild(r2)
koll.setRenderer(QgsRuleBasedRenderer(root))


def wells(title, renderer):
    lyr = vec(GPKG, 'kuzatuv_quduqlari', title); lyr.setRenderer(renderer); return lyr


def pt(color, size=2.4, shape=None):
    s = sym(GEOM_PT, color=color, size=size, stroke='#1A1A1A', stroke_w=0.2)
    if shape is not None: s.symbolLayer(0).setShape(shape)
    return s


from qgis.core import QgsSimpleMarkerSymbolLayerBase as SM
cats = [QgsRendererCategory(2, pt('#985356', 3.2, SM.Triangle), 'Juda yuqori xavf (< 1,5 m; ≥ 1 g/l)'),
        QgsRendererCategory(1, pt('#C98A8C', 2.8, SM.Diamond), 'Yuqori xavf (1,5–2,0 m; ≥ 1 g/l)'),
        QgsRendererCategory(0, pt('#C8C8C8', 2.2), 'Qolganlari'),
        QgsRendererCategory(None, pt('#FFFFFF', 1.6), 'Ma\'lumot yetarli emas')]
q_risk = wells('Quduqlar — sho\'rlanish xavfi (4-xarita)', QgsCategorizedSymbolRenderer('shorlanish_xavfi', cats))
label(q_risk, 'quduq_no', 6, '#46566A'); q_risk.setLabelsEnabled(False)

cats = [QgsRendererCategory(0, pt('#08519C'), '0–150 m'), QgsRendererCategory(1, pt('#4292C6'), '150–400 m'),
        QgsRendererCategory(2, pt('#9ECAE1'), '400–800 m'), QgsRendererCategory(3, pt('#F7FBFF'), '> 800 m'),
        QgsRendererCategory(None, pt('#BDBDBD', 1.6), 'Sath ma\'lumoti yo\'q')]
q_zone = wells('Quduqlar — kollektorgacha masofa (3-xarita)', QgsCategorizedSymbolRenderer('kollektor_zonasi', cats))

rng = [(0, 1.5, '#B2182B', '< 1,5 m'), (1.5, 2.0, '#EF8A62', '1,5–2,0 m'), (2.0, 2.5, '#FDDBC7', '2,0–2,5 m'),
       (2.5, 3.0, '#D1E5F0', '2,5–3,0 m'), (3.0, 99, '#2166AC', '> 3,0 m')]
q_sum = wells('Quduqlar — yozgi sath 2019–2025 (iyul–avgust)',
              QgsGraduatedSymbolRenderer('sath_yozgi_2019_2025_m', [QgsRendererRange(a, b, pt(c), l) for a, b, c, l in rng]))

rng = [(0, 50, '#D7191C', '< 50 %'), (50, 75, '#FDAE61', '50–75 %'), (75, 90, '#FFFFBF', '75–90 %'),
       (90, 99.95, '#A6D96A', '90–99,9 %'), (99.95, 101, '#1A9641', '100 %')]
q_qc = wells('Quduqlar — yaroqli o\'lchovlar ulushi (2-xarita)',
             QgsGraduatedSymbolRenderer('yaroqli_olchov_foiz', [QgsRendererRange(a, b, pt(c), l) for a, b, c, l in rng]))

# --- Relyef ---
dem = QgsRasterLayer(f'{ROOT}/Relyef_DEM30_UTM43.tif', 'Relyef (Copernicus GLO-30, 30 m)')
assert dem.isValid()
g = QgsSingleBandGrayRenderer(dem.dataProvider(), 1)
ce = QgsContrastEnhancement(dem.dataProvider().dataType(1)); ce.setContrastEnhancementAlgorithm(QgsContrastEnhancement.StretchToMinimumMaximum)
st = dem.dataProvider().bandStatistics(1); ce.setMinimumValue(st.minimumValue); ce.setMaximumValue(st.maximumValue)
g.setContrastEnhancement(ce); dem.setRenderer(g); dem.renderer().setOpacity(0.55)
hs = QgsRasterLayer(f'{ROOT}/Relyef_DEM30_UTM43.tif', 'Relyef soyasi')
hs.setRenderer(QgsHillshadeRenderer(hs.dataProvider(), 1, 315, 45)); hs.renderer().setOpacity(0.35)

# --- Ma'muriy chegaralar ---
vil = vec(ADM, 'viloyatlar', 'Viloyatlar')
s = sym(GEOM_POLY); s.symbolLayer(0).setFillColor(QColor(0, 0, 0, 0)); s.symbolLayer(0).setStrokeColor(QColor('#7A7A7A')); s.symbolLayer(0).setStrokeWidth(0.5)
vil.setRenderer(QgsSingleSymbolRenderer(s))
tum = vec(ADM, 'tumanlar', 'Tumanlar')
s = sym(GEOM_POLY); s.symbolLayer(0).setFillColor(QColor(0, 0, 0, 0)); s.symbolLayer(0).setStrokeColor(QColor('#B0B0B0')); s.symbolLayer(0).setStrokeWidth(0.25)
tum.setRenderer(QgsSingleSymbolRenderer(s))
osm = QgsRasterLayer('type=xyz&url=https://tile.openstreetmap.org/{z}/{x}/{y}.png&zmax=19&zmin=0', 'OpenStreetMap (internet kerak)', 'wms')

# --- Qatlamlar daraxti ---
tree = P.layerTreeRoot()
order = [('Kuzatuv quduqlari', [q_risk, q_zone, q_sum, q_qc]), ('Drenaj va sug\'orish tarmog\'i', [koll, kanal]),
         ('Chegaralar', [tuman, massiv]), ('Relyef', [hs, dem]), ('Ma\'muriy chegaralar', [vil, tum]), ('Asos xarita', [osm])]
visible = {q_risk, koll, kanal, tuman, massiv, hs, dem}
for gname, lyrs in order:
    grp = tree.addGroup(gname)
    for lyr in lyrs:
        P.addMapLayer(lyr, False)
        node = grp.addLayer(lyr); node.setItemVisibilityChecked(lyr in visible)
    if gname in ('Ma\'muriy chegaralar', 'Asos xarita'):
        grp.setExpanded(False)

# Uslublarni gpkg ga (standart sifatida) va QML fayllarga yozish
for lyr, name in [(tuman, 'tuman_chegarasi'), (massiv, 'massivlar'), (kanal, 'kanallar'), (koll, 'kollektorlar'), (q_risk, 'kuzatuv_quduqlari')]:
    lyr.saveStyleToDatabase(name, 'Dissertatsiya uslubi', True, '')
for lyr, f in [(tuman, 'tuman_chegarasi'), (massiv, 'massivlar'), (kanal, 'kanallar'), (koll, 'kollektorlar'),
               (q_risk, 'quduqlar_shorlanish_xavfi'), (q_zone, 'quduqlar_kollektor_zonasi'), (q_sum, 'quduqlar_yozgi_sath'),
               (q_qc, 'quduqlar_yaroqli_olchov'), (dem, 'relyef'), (hs, 'relyef_soyasi')]:
    lyr.saveNamedStyle(f'{STY}/{f}.qml')

# --- A4 maket ---
L = QgsPrintLayout(P); L.initializeDefaults(); L.setName('Xarita A4')
page = L.pageCollection().page(0); page.setPageSize('A4', page.Landscape)
mp = QgsLayoutItemMap(L); mp.attemptMove(QgsLayoutPoint(8, 18)); mp.attemptResize(QgsLayoutSize(200, 184))
ext = tuman.extent(); ext.grow(600); mp.setFrameEnabled(True); L.addLayoutItem(mp)
mp.attemptResize(QgsLayoutSize(200, 184)); mp.zoomToExtent(ext)
t = QgsLayoutItemLabel(L); t.setText('Marhamat tumani meliorativ tizimi'); t.setFont(QFont('Arial', 16, QFont.Bold))
t.attemptMove(QgsLayoutPoint(8, 6)); t.attemptResize(QgsLayoutSize(200, 10)); L.addLayoutItem(t)
lg = QgsLayoutItemLegend(L); lg.setLinkedMap(mp); lg.setTitle('Shartli belgilar'); lg.setLegendFilterByMapEnabled(False)
lg.setAutoUpdateModel(False)
lroot = lg.model().rootGroup()
for child in list(lroot.children()):
    lroot.removeChildNode(child)
for lyr in [q_risk, koll, kanal, massiv, tuman]:
    lroot.addLayer(lyr)
lg.attemptMove(QgsLayoutPoint(214, 18)); lg.attemptResize(QgsLayoutSize(75, 120)); L.addLayoutItem(lg)
for st_, sz in ((QgsLegendStyle.SymbolLabel, 8), (QgsLegendStyle.Subgroup, 9)):
    tf = QgsTextFormat(); tf.setFont(QFont('Arial')); tf.setSize(sz); lg.rstyle(st_).setTextFormat(tf)
lg.adjustBoxSize()
sb = QgsLayoutItemScaleBar(L); sb.setStyle('Single Box'); sb.setLinkedMap(mp); sb.setUnits(QgsUnitTypes.DistanceKilometers)
sb.setUnitLabel('km'); sb.setNumberOfSegments(4); sb.setNumberOfSegmentsLeft(0); sb.setUnitsPerSegment(2)
sb.attemptMove(QgsLayoutPoint(214, 180)); L.addLayoutItem(sb)
na = QgsLayoutItemPicture(L)
arrow = '/usr/share/qgis/svg/arrows/NorthArrow_02.svg'
if os.path.exists(arrow):
    na.setPicturePath(arrow); na.attemptMove(QgsLayoutPoint(270, 150)); na.attemptResize(QgsLayoutSize(14, 20)); L.addLayoutItem(na)
src = QgsLayoutItemLabel(L)
src.setText('Koordinatalar: WGS 84 / UTM 43N. Manba: meliorativ kadastr, monitoring ma\'lumotlari, muallif tahlili (Sirochov A.)')
src.setFont(QFont('Arial', 7)); src.attemptMove(QgsLayoutPoint(214, 195)); src.attemptResize(QgsLayoutSize(75, 10)); L.addLayoutItem(src)
P.layoutManager().addLayout(L)

out = f'{ROOT}/Marhamat_GAT_loyiha.qgz'
assert P.write(out), 'loyiha yozilmadi'
ex = QgsLayoutExporter(L)
s = QgsLayoutExporter.ImageExportSettings(); s.dpi = 110
print('maket png:', ex.exportToImage(f'{STY}/maket_namuna.png', s) == QgsLayoutExporter.Success)
print('saqlandi:', out)
app.exitQgis()
