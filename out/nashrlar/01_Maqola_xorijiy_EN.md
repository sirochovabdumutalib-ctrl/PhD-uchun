---
title: "GIS-based assessment of groundwater-level monitoring in an irrigated district of the Fergana Valley, Uzbekistan: data validity, mapping uncertainty and drainage-network effects"
subtitle: "Manuscript draft — for the authors' revision before submission"
---

**Authors:** Abdumutalib Sirochov^1^, \[co-authors to be agreed with the supervisor, e.g. Anvarjon Karabayev^1^\]

^1^ Andijan Institute of Agriculture and Agrotechnologies, Andijan, Uzbekistan. Corresponding author: \[e-mail\]

# Highlights

- A drainage-network GIS was rebuilt from paper maps using observation wells as control points (median error 1.9 m).
- 85.2% of 80,636 groundwater-level records passed screening; defects clustered where the water table is deep.
- Unscreened data overstated the rate of water-table deepening 1.3-fold because the well network changed.
- Kriging showed shallow summer water tables on 0.4% of the area, although 24% of wells were shallower than 1.5 m.
- Water tables were shallower near collectors, which reflects where collectors were built, not how well they work.

# Abstract

Groundwater-level records from shallow observation wells are the main basis for assessing waterlogging risk and drainage performance on irrigated land in Central Asia, yet the drainage network is rarely digitised and the records are rarely checked. We addressed both in Marhamat district, Uzbekistan (329 km², 188 monitoring wells). A GIS database was reconstructed from 1:50,000 paper maps, with 181 observation wells as control points (median residual 1.9 m); it holds 214.6 km of collectors, 170.9 km of canals and 8 irrigated blocks. Of 80,636 ten-day records for 2009–2025, 85.2% passed screening for within-year constancy, unit errors and network changes, and 7.7% of the valid records were censored at the well bottom. Valid records ranged from 96–97% in shallow-groundwater blocks to 52–55% in deep-groundwater blocks; each additional metre between the water table and the well bottom reduced the odds of a constant record 0.37-fold. On a panel of 79 continuously observed wells, the water table deepened by 0.037 m yr^−1^ (95% CI 0.028–0.045), mostly as a step after 2016; unscreened data overstated this rate 1.3-fold because deeper wells joined the network in 2018. Neighbouring wells differed strongly, so kriging reduced the cross-validation error by only 12–13% relative to the district mean. In July–August, 24% of wells were shallower than 1.5 m, but the kriged map showed such depths on only 0.4% of the area. Exceedance-probability maps identified the same three high-risk blocks under all thresholds and kriging variants tested. The water table was shallower near collectors and where the network was dense (Spearman ρ = 0.42 and −0.47), also within blocks, which reflects where collectors were built rather than how well they work. Monitoring records should be screened and placed in a GIS before trend, mapping or drainage assessments, and waterlogging risk should be mapped as exceedance probability rather than smoothed depth.

**Keywords:** groundwater monitoring; data quality; georeferencing; kriging; exceedance probability; collector-drainage network; Uzbekistan

# 1. Introduction

Waterlogging and secondary salinization threaten a large part of the irrigated land in arid regions; about 10% of irrigated cropland worldwide is affected by salinity (FAO, 2024). In the Aral Sea Basin, collector-drainage networks were built to control the water table on several million hectares, and their condition has deteriorated since the 1990s as funding and maintenance declined (Dukhovny et al., 2007; Okuda et al., 2015). In Uzbekistan, the reclamation status of irrigated land is assessed from groundwater depth, groundwater mineralization and soil salinity. Groundwater depth is measured three times a month in a dense network of shallow observation wells run by regional reclamation expeditions.

These records have been used to map groundwater depth and salinity and to relate them to irrigation and drainage (Ibrakhimov et al., 2007; Forkutsa et al., 2009; Kulmatov et al., 2024). Such studies rely on three assumptions that are rarely tested. The first is that the records are valid measurements. The WMO guide treats primary checking as a mandatory step (WMO, 2008), but two features of shallow-well networks make it critical. When the water table falls below the well bottom, the true level cannot be measured: the record is censored and, if entered as a number, biases the mean towards shallower levels (Helsel, 2005). Wells are also added, deepened or abandoned over time, so the network mean can change even when the water table does not. Trend tests such as Mann–Kendall and Sen's slope assume a homogeneous series (Mann, 1945; Kendall, 1975; Sen, 1968; Helsel and Hirsch, 1992) and cannot detect either problem.

The second assumption is that point measurements can be turned into reliable maps. Kriging is the standard tool (Matheron, 1963; Burgess and Webster, 1980; Oliver and Webster, 1990), but it smooths the field. Where neighbouring wells differ strongly, the kriged surface loses the shallowest and deepest values (Isaaks and Srivastava, 1989; Goovaerts, 1997). A depth map can then look reassuring, although many wells show critical water levels.

The third assumption is that the position of wells relative to the drainage network is known. In many districts the collector network exists only on paper maps, and the reclamation cadastre gives lengths and design parameters but no geometry. Without a GIS that links wells to collectors, the relation between drainage and the water table cannot be examined at well scale. Where it has been examined, cross-sectional comparisons are hard to interpret, because collectors are built where the water table is naturally shallow (Smedema et al., 2004).

In an earlier paper we proposed an algorithm that detects values carried over between reporting periods (Karabayev and Sirochov, 2026). Here we combine data screening with a GIS reconstructed from paper maps. The study asks four questions: (1) can a usable drainage-network GIS be rebuilt from paper maps with the monitoring wells themselves as control points; (2) how much of a district monitoring record is valid, and where are the defects; (3) how much do unscreened data and kriging distort the estimated change and spatial extent of shallow water tables; and (4) what can the well–network geometry tell about drainage performance?

# 2. Study area and data

Marhamat district lies in the south-east of the Fergana Valley (40°27′–40°37′ N, 72°12′–72°24′ E; Fig. 1). The climate is arid continental: annual precipitation is 323 mm and reference evapotranspiration about 1,185 mm. The district covers 329 km² on the map. Its northern and central parts are a flat irrigated plain at 550–650 m a.s.l.; the south rises towards the foothills on the border with Kyrgyzstan. Irrigated land is divided into eight administrative blocks (massifs). According to the reclamation cadastre (2021), the drainage network comprises 90 state collectors (265.8 km) and 332 on-farm drains (370.7 km).

![](maqola_EN/figures/Fig1_study_area.png)

*Figure 1. (a) Location of Andijan region in Central Asia; (b) Marhamat district in Andijan region; (c) relief, irrigated blocks, collectors, canals and observation wells from the reconstructed GIS database.*

Four sources were used (Table 1). Only one, a table exported from an earlier GIS, contains real coordinates, and only for wells. The 1:50,000 maps of the regional reclamation expedition (two sheets) show wells, collectors, canals and block boundaries, with labels for well numbers, the water level and mineralization on 1 April 2024, and collector names. However, they are images without coordinates. The cadastre and the monitoring tables have no location data at all.

*Table 1. Source data*

| Source | Form | Location data | Attributes |
| --- | --- | --- | --- |
| Observation-well coordinates | Table (GIS export) | Geographic coordinates of 205 points | Well ID |
| Reclamation expedition maps, 1:50,000 | PDF, 2 sheets | Image of wells, collectors, canals, block boundaries | Level and mineralization on 1 April 2024; collector names |
| Reclamation cadastre, 2021 | Tables | None | Collectors, drains, well passports (depth, year built) |
| Monitoring tables, 2009–2025 | Tables | None | Ten-day groundwater level (36 records per year) |

The monitoring tables record the groundwater level in 188 wells, mostly 2.5–3.5 m deep (median 3.2 m). No independent observations are available for 2010, 2013 and 2017, so these years were excluded, leaving 14 years and 80,636 records. Block and district subtotal rows were removed before analysis. For a regional comparison, the same tables were analysed for all 14 districts of Andijan region (1,973 wells, 914,169 records; no regional table was available for 2024). Relief was taken from the Copernicus GLO-30 elevation model (ESA, 2021).

# 3. Methods

## 3.1. Reconstruction of the GIS database

The idea of the method is that each well appears in two sources: in the coordinate table with its coordinates and on the map with its number. Matching the two turns the wells into control points for georeferencing the map. The database was built in six scripted steps.

1. *Rasterisation.* The map PDF holds an image layer and a text layer. The text layer was read separately, keeping each label's text, colour, size and position. The image was rendered without labels at 300 dpi (4.23 m per pixel on the ground), so that lines were not interrupted by text.
2. *Well symbols.* Wells are drawn as light-blue circles. Pixels of this colour were grouped, groups of 150–2,500 pixels were accepted as symbols, and their centroids were computed. The nearest black label within 90 pixels (about 380 m) was taken as the well number and the nearest red label as the measured value. Values that were physically impossible, and labels that matched canal or collector names, were rejected.
3. *Georeferencing.* Wells whose number matched the coordinate table were used as control points. Map pixel coordinates (x, y) were related to UTM coordinates (E, N) in WGS 84 / UTM zone 43N by an affine transformation, E = a~1~x + a~2~y + a~3~ and N = b~1~x + b~2~y + b~3~, fitted by least squares. Points with large residuals were removed and the fit repeated.
4. *Network digitising.* Collectors (green) and canals (blue) were separated by colour. Gaps under well symbols were closed, specks smaller than 300 pixels removed, and the lines thinned to one-pixel skeletons. Skeleton segments between nodes were converted to polylines, and spurs shorter than 40 m were dropped.
5. *Attribute linking.* Collector names on the map use Uzbek abbreviations, the cadastre uses Russian ones (for example, «АЗ» on the map corresponds to «АД» in the cadastre). With a correspondence table, each name label was attached to the nearest line segment within 220 m. The name was then propagated through nodes where the line continued straight (change of direction < 40°), and the segment was joined to the cadastre record.
6. *Block boundaries.* Block boundaries are drawn in red but are often hidden under other symbols. The visible red fragments were treated as barriers 400 times more costly to cross than open ground. Each grid cell was assigned to the block whose wells could be reached at the lowest cost-distance. Where the red line survives, the boundary follows it; elsewhere it runs midway between the wells of neighbouring blocks.

For each well, the database then gives the distance to the nearest collector and canal, the length of collectors within 1 km (network density) and the elevation. All vector layers are stored as GeoJSON in WGS 84; distances and areas are computed in UTM 43N.

## 3.2. Screening of monitoring records

Three rules were applied to each well and year.

1. *Within-year constancy.* The water table in irrigated land varies seasonally. A well-year was therefore rejected if it had more than six records and at least 30 of 36 (or the same proportion) were identical. The proportion criterion also captures dry wells in which a nominal value is written for most of the year and a different value in one or two months.
2. *Units.* Values above 20 m are impossible in wells shallower than 6 m; they had been recorded in centimetres and were divided by 100.
3. *Network composition.* The number of wells observed each year and the share of records deeper than 5 m were tracked. An abrupt change shows that new wells, or new measurement conditions, entered the record.

A valid record was also flagged as censored when it was within 0.1 m of the well depth in the passport. Defective records were removed, not replaced. Reliability was expressed as the share of valid records by year, block and well and mapped in the GIS. For each well, the margin between the passport depth and the mean 2019–2025 level was computed. Its effect on the occurrence of a constant record was estimated by logistic regression on well-years.

## 3.3. Trend estimation

Long-term change was estimated on a panel of wells observed in all 14 years that never produced a constant record. Annual and July–August means were computed for each well and averaged across the panel. Trend significance was tested with the Mann–Kendall test and the rate estimated with Sen's slope, both on actual years, so that the missing years do not distort the rate. Consecutive annual means were strongly autocorrelated (lag-1 coefficient 0.87). The test was therefore repeated with the Hamed–Rao correction (Hamed and Rao, 1998), and the change point was located with the Pettitt test (Pettitt, 1979). Trends of individual wells with at least eight valid years were tested with the Benjamini–Hochberg false-discovery-rate correction (Benjamini and Hochberg, 1995). For comparison, the same statistics were computed on the unscreened mean of all wells.

## 3.4. Mapping and its uncertainty

Two variables were mapped: the screened mean level of 2019–2025 (162 wells) and the July–August mean of the same years (161 wells), which is the period of highest drainage load. Experimental variograms were computed with a 500 m lag up to 10 km. Spherical, exponential and Gaussian models were fitted (Oliver and Webster, 2014), and directional variograms were checked for anisotropy. Each variant was evaluated by leave-one-out cross-validation using the mean error (ME), the root-mean-square error (RMSE) and the root-mean-square standardised error (RMSSE). RMSSE close to 1 means that the kriging variance describes the real error (Goovaerts, 1997; Hengl, 2009). Ordinary kriging was compared with universal kriging (linear trend), regression kriging with network covariates, the nearest-well value and the district mean. Maps were restricted to the part of the district within 1.5 km of a well.

Because kriging smooths extremes, we also mapped the probability that the summer level is shallower than the critical depth z~c~ = 1.5 m:

P(z < z~c~) = Φ((z~c~ − ẑ) / σ~K~),

where ẑ is the kriged level, σ~K~ the kriging standard error and Φ the standard normal distribution function. The share of each block's area with P > 0.3 was used to rank blocks. The ranking was checked for critical depths of 2.0 and 2.5 m, for kriging of log-transformed levels and for indicator kriging (Goovaerts, 1997).

To test how map accuracy depends on network density, 34 wells were set aside as a control set. From the remaining 128 wells, 25–100% were sampled at random, and the control wells were predicted from each sample. Each density was repeated 40 times.

## 3.5. Water table and the drainage network

Spearman correlations were computed between the mean 2019–2025 level of 162 wells and four GIS variables: distance to the nearest collector, collector length within 1 km, distance to the nearest canal and elevation. The separate effect of each factor was estimated by multiple regression, h = b~0~ + b~1~ lg(d + 10) + b~2~ lg(c + 10) + b~3~ z + ε, where d and c are the distances to the collector and canal in metres and z is elevation. The regression used heteroscedasticity-consistent (HC3) standard errors. Distances were log-transformed because their effect weakens with distance. A two-segment regression was used to locate the distance beyond which the water table no longer changes. Wells close to each other are not independent. The correlations were therefore recomputed with a block bootstrap over 2 × 2 km cells, and the residuals were tested for spatial autocorrelation with Moran's I (Moran, 1950). To separate within-block from between-block differences, the regressions were repeated with block fixed effects. Distance zones of 0–150, 150–400, 400–800 and > 800 m were drawn as buffers around all digitised collectors and drains.

All calculations were done in Python (geopandas, shapely, pyproj, scikit-image, pykrige, statsmodels, pymannkendall). The scripts and the reconstructed database are available from the authors.

# 4. Results

## 4.1. Accuracy of the GIS database

On both map sheets, 202 well symbols were detected. Of these, 190 had a number that matched the coordinate table. Nine points with large residuals were removed; all nine resulted from label-matching errors, such as numbers that appear twice on the map. The final transformation used 181 control points (Table 2). For 91% of the points the residual was below 5 m, i.e. one or two pixels. The RMSE of 11.9 m is much larger than the median because of a few points with large residuals. The fitted pixel size (4.232 m) agreed with the theoretical value for a 1:50,000 map scanned at 300 dpi (4.233 m). The map scale is therefore undistorted, and an affine transformation is sufficient.

*Table 2. Accuracy and content of the reconstructed GIS database*

| Indicator | Value |
| --- | --- |
| Well symbols detected / matched to the coordinate table | 202 / 190 |
| Control points retained | 181 |
| Median residual / RMSE | 1.9 m / 11.9 m |
| Residuals below 5 m | 91% |
| Fitted / theoretical pixel size | 4.232 / 4.233 m |
| Collector segments | 332 (214.6 km) |
| Canal segments | 426 (170.9 km) |
| Collectors linked to the cadastre | 60 (114.8 km of map length) |
| Blocks | 8 (32,872 ha; irrigated area 20,662 ha) |
| Distance from well to nearest collector | median 291 m (interquartile range 130–600 m) |

The digitised collectors were 19% shorter than the state collectors in the cadastre (265.8 km). Not all collectors are drawn on the map; where a collector runs beside a canal, the two appear as one line; and the parts of 14 inter-state collectors that lie in Kyrgyzstan are outside the map. On-farm drains are not drawn at all. Sixty-seven name labels were linked to 65 cadastre collectors, and 60 collectors received geometry. The median ratio of map length to cadastre length was 0.85. For 27 collectors the difference was within 25%. For 19, the map length was less than half the cadastre length, mostly in long collectors where the name stopped at a branching node. Two labels were excluded as possibly misassigned. As an independent check of the block boundaries, each of the eight block names on the map fell inside its own block. All 174 wells with a passport lay inside the block given in the passport.

The resulting database has five vector layers and an auxiliary elevation model (Fig. 2). It is coarser than the map line width allows: on a 1:50,000 map a line is 20–30 m wide on the ground, so distances from wells to collectors are known to within a few tens of metres.

![](maqola_EN/figures/Fig2_GIS_database.png)

*Figure 2. Structure of the reconstructed GIS database: layers, geometry type, number of features and attributes (oblique view, not to scale).*

## 4.2. How much of the record is valid, and where

Of 80,636 records, 68,677 (85.2%) passed screening (Table 3). Within-year constancy was the main defect. In 350 well-years (11,959 records), practically the whole year carried a single value; such records occurred in 61 wells, 44 of them in at least three years. The most frequent constant value was 3.0 m (77 well-years), followed by 2.8, 3.2 and 2.6 m, which are typical well depths. For wells with a known depth, 53% of constant values were within 0.3 m of the well bottom. Twelve values had been recorded in centimetres. Among valid records, 5,307 (7.7%) were censored. Records that reflect the true level thus make up about 79% of the total.

*Table 3. Screening results, Marhamat district, 2009–2025*

| Indicator | Value |
| --- | --- |
| Wells / records | 188 / 80,636 |
| Constant well-years (records) | 350 (11,959) |
| Wells with constant records in ≥ 3 years | 44 |
| Unit errors | 12 |
| Valid records | 68,677 (85.2%) |
| Censored among valid records | 5,307 (7.7%) |
| Wells added in 2018 | 60 |

The network changed abruptly in 2018. That year, 60 new wells joined and the number of observed wells rose from 128–138 to 188. Before 2018, records deeper than 5 m were almost absent (0–0.1%); from 2018 they made up 3.4–5.3% of records each year, and censored records rose from 29–137 to 469–848 per year.

Mapping the share of valid records showed that defects were not scattered at random (Fig. 3a). Of 38 wells with less than 75% valid records, 32 lay in the four south-eastern blocks (T. Mirzayev, Y. Oxunboboyev, M. To'jiboyev and U. Qoraboyev). The same blocks held 32 of the 44 wells with constant records in at least three years. The margin map explains this pattern (Fig. 3b). The median margin of 176 wells was 1.14 m, and 74 wells had a margin below 1 m. In seven wells the mean level lay below the passport depth, so either the passport or the measurements are wrong. Wells with a margin below 1 m had 82.6% valid records on average, the others 96.1%. When the margin was below 0.5 m, 49% of well-years were constant; at 1.0–1.5 m, only 5%. Each additional metre of margin reduced the odds of a constant record by a factor of 0.37 (p < 0.001; n = 2,059 well-years). A residual 9–15% of constant records in wells with a margin above 1.5 m points to reporting practice as a secondary cause.

![](maqola_EN/figures/Fig3_data_validity.png)

*Figure 3. (a) Share of valid records by well, 2009–2025 (block labels: share by block); (b) margin between the well bottom and the mean 2019–2025 water level (block labels: median).*

At block scale, valid records ranged from 96–97% in the shallow-groundwater blocks Mash'al and Istiqlol to 52–55% in the deep-groundwater blocks T. Mirzayev and Y. Oxunboboyev. In the latter, 17–35% of the valid records were also censored (Table 4). The same relation held across the 14 districts of the region. The share of constant records ranged from 0% to 37.5% and was strongly correlated with the district median water-table depth (ρ = 0.82, 95% CI 0.43–0.95); the share of valid records was inversely correlated (ρ = −0.82).

## 4.3. Long-term change of the water table

The panel of 79 wells showed a clear deepening of the water table, from 1.57 m in 2009 to 2.05 m in 2025 (Mann–Kendall τ = 0.80, p = 0.0001; Sen slope 0.037 m yr^−1^, 95% CI 0.028–0.045; Fig. 4a). The July–August level deepened at the same rate (from 1.41 to 1.87 m). The change was mainly a step. The mean level was 1.60 m in 2009–2016 and 1.93 m in 2018–2025 (difference 0.33 m, p < 0.001), with a Pettitt change point after 2016 (p = 0.018). Within 2009–2016 there was no significant trend (0.020 m yr^−1^, p = 0.26), whereas in 2018–2025 the deepening continued (0.033 m yr^−1^, p = 0.035).

The result was robust. With the Hamed–Rao correction the trend remained significant (p = 0.0001). Pre-whitening gave p = 0.10, as expected for a 14-year series with a step. Excluding censored records reduced the rate to 0.030 m yr^−1^ (p = 0.0005), so the true rate lies between 0.030 and 0.037 m yr^−1^. The seasonal course (Fig. 4b) had its deepest level in January–February and its shallowest in July.

Unscreened data gave a different picture. The mean of all wells moved from 1.89 m to 2.53 m, a rate of 0.044 m yr^−1^, or 1.3 times the panel estimate. The mean level itself was 0.31–0.55 m deeper in every year. The main reason was the inclusion of deeper wells in 2018.

![](maqola_EN/figures/Fig4_water_table_trend.png)

*Figure 4. (a) Annual mean water-table depth: unscreened mean of all wells and the screened panel of 79 wells; (b) mean seasonal course by ten-day period (panel wells).*

Six of the seven blocks with panel wells deepened at 0.033–0.058 m yr^−1^ (Table 4). In Z.M. Bobur the water table rose in 2019–2024 and returned in 2025, with no significant change over the whole period (p = 0.13). Of 163 wells with at least eight valid years, 42 deepened and 3 became shallower after the false-discovery-rate correction. In the region, the water table deepened significantly in 13 of 14 districts (median 3.1 cm yr^−1^); Marhamat (3.5 cm yr^−1^) was close to the median.

## 4.4. Water-table maps and their uncertainty

The median distance between neighbouring wells was 608 m. At the shortest lag (0.5–1.0 km), the semivariance was already 0.47–0.48 m², about 60% of the total variance (0.80 m²). Wells 500 m apart thus differed almost as much as any two wells in the district. Beyond this lag the variogram rose linearly without reaching a sill, which indicates a district-scale trend. A regression on coordinates explained 17% of the variance (p < 0.001): the water table deepened by 0.10 m km^−1^ eastwards and by 0.05 m km^−1^ southwards. Directional variograms differed little, so anisotropy was ignored.

The exponential model fitted by hand (nugget 0.418 m², 52% of the variance) gave the smallest error and a correct error estimate (RMSSE 0.98). An automatically fitted exponential model had a similar RMSE but a nugget of almost zero. It understated the error by nearly half (RMSSE 1.85) and was therefore not used. All mapping methods performed similarly (Table 5). Kriging reduced the error relative to the district mean by only 12–13%. Adding a trend or network covariates changed RMSE by less than 0.01 m, and the nearest-well value was worse than the district mean.

*Table 5. Leave-one-out cross-validation of mapping methods*

| Method | Annual level: RMSE, m | RMSSE | July–August level: RMSE, m | RMSSE |
| --- | --- | --- | --- | --- |
| District mean | 0.899 | — | 0.824 | — |
| Nearest well | 1.004 | — | 0.923 | — |
| Ordinary kriging | 0.778 | 0.98 | 0.727 | 1.00 |
| Universal kriging (linear trend) | 0.787 | 1.01 | 0.735 | 1.02 |
| Regression kriging (network covariates) | 0.768 | 0.99 | 0.718 | 1.00 |

The map of the annual level covered 81% of the district. The estimated depth was 1.62–4.31 m, and 29% of the mapped area was shallower than 2.0 m. The kriging standard error was 0.72–0.99 m, largest where wells were sparse and at the edges of the network.

The smoothing effect was decisive for the summer map (Fig. 5a). In July–August, 39 of 161 wells (24%) had a water table shallower than 1.5 m, yet the kriged map showed such depths on only 0.4% of the area. This was not an artefact of wells clustering in shallow areas: after cell declustering, 21–25% of wells remained shallower than 1.5 m. In cross-validation, kriging did not predict a level shallower than 1.5 m for any of the 161 wells.

![](maqola_EN/figures/Fig5_kriging_probability.png)

*Figure 5. July–August water-table depth, 2019–2025: (a) ordinary kriging estimate; (b) probability that the depth is less than 1.5 m (black line: P = 0.3; block labels: share of area with P > 0.3).*

The probability map gave a different picture (Fig. 5b). Over 34% of the mapped area, the probability of a summer level shallower than 1.5 m exceeded 0.3. Three blocks stood out: Mash'al (66% of the area), Z.M. Bobur (48%) and Istiqlol (44%). Together they held 31 of the 39 shallow wells. In the other blocks the share was 0–24%. Probability ranked the blocks better than depth. In U. Qoraboyev, 35% of the area had an estimated summer depth shallower than 2.0 m, but only 6% had P > 0.3. In Istiqlol the two shares were close (56% and 44%). U. Qoraboyev's water table thus usually stays at 1.5–2.0 m, whereas in Istiqlol it falls below the critical depth.

The percentages depended strongly on the threshold, but the ranking did not (Table 6). With z~c~ = 2.0 m, 54% of wells were shallower in summer and P > 0.3 covered 71% of the district; with 2.5 m, 80% and 91%. Under all thresholds and kriging variants, Mash'al, Z.M. Bobur and Istiqlol remained the top three blocks. Indicator kriging gave about half the high-risk area of ordinary kriging (18% vs 34%), so the percentages are approximate, while the ranking is robust.

*Table 6. Sensitivity of the high-risk area (P > 0.3) to the critical depth and kriging variant, % of mapped area*

| Indicator | 1.5 m | 2.0 m | 2.5 m | 1.5 m, log-kriging | 1.5 m, indicator kriging |
| --- | --- | --- | --- | --- | --- |
| Wells shallower than threshold in summer, % | 24 | 54 | 80 | — | — |
| Kriged depth shallower than threshold, % of area | 0.4 | 47.4 | 76.6 | — | — |
| P > 0.3: district | 34 | 71 | 91 | 31 | 18 |
| P > 0.3: Mash'al | 66 | 98 | 100 | 58 | 24 |
| P > 0.3: Z.M. Bobur | 48 | 77 | 95 | 49 | 39 |
| P > 0.3: Istiqlol | 44 | 83 | 100 | 44 | 29 |
| P > 0.3: other blocks (range) | 0–24 | 0–97 | 28–100 | 0–19 | 0–14 |

Network density set a clear limit to map accuracy. With 32 wells (median spacing 1.2 km), the control-set error was 0.84 m, hardly better than the district mean, and it stayed at 0.84–0.85 m with 51 and 70 wells. With 90 wells (810 m spacing), it fell to 0.79 m. Beyond this it hardly changed: 0.78–0.80 m with 109 and 128 wells. Reducing the spacing below about 800 m therefore does not improve the map.

## 4.5. Water table and the drainage network

The water table was shallower closer to collectors (Table 7). Wells within 150 m of a collector had a mean level of 1.95 m; wells more than 800 m away, 3.17 m (ρ = 0.42, 95% CI 0.28–0.54). The relation held in winter and summer (ρ = 0.41 and 0.40). In summer, 39% of the wells nearest to collectors were shallower than 1.5 m, and none of the most distant ones. Network density was more strongly related (ρ = −0.47): each additional kilometre of collectors within 1 km made the water table 0.17 m shallower. The relation was non-linear. Up to about 1,000 m the level deepened by 0.11 m per 100 m and beyond that hardly changed (0.03 m per 100 m; two-segment vs linear model p = 0.022). The breakpoint was uncertain, however (250–1,075 m), because few wells lie far from collectors.

*Table 7. Water table and its change by distance to the nearest collector (screened data)*

| Distance to collector | Wells | Annual mean, m | Jan–Feb, m | Jul–Aug, m | Seasonal rise, m | Wells < 1.5 m in summer, % | Median Sen slope, cm yr^−1^ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 0–150 m | 46 | 1.95 | 2.18 | 1.77 | 0.41 | 39 | +1.8 |
| 150–400 m | 56 | 2.24 | 2.48 | 2.02 | 0.46 | 29 | +2.1 |
| 400–800 m | 32 | 2.37 | 2.68 | 2.13 | 0.56 | 16 | +2.9 |
| > 800 m | 28 | 3.17 | 3.43 | 2.77 | 0.65 | 0 | +6.3 |

Note: seasonal values for 2019–2025 (27 wells in the last group); Sen slopes for 149 wells with at least eight years.

Distance to canals (ρ = −0.16) and elevation (ρ = 0.24; 3% of the variance) were weakly related, and neither was significant once the network variable was included. Together, the three factors explained 19–21% of the variance in water-table depth. The relations with distance and density held under the block bootstrap (95% CI of ρ: 0.28–0.54 and −0.59 to −0.32). With block fixed effects they weakened by only 12–17% and remained significant, so they arise within blocks rather than between them. Within individual blocks, the distance relation was significant in U. Qoraboyev (ρ = 0.61), M. To'jiboyev (0.58) and Z.M. Bobur (0.41) and borderline in Istiqlol (0.39, p = 0.053). It was absent in Mash'al and Paxtakor. Cadastre attributes of the nearest collector (age, design drainage module, specific length) were not related to the water table (ρ = −0.01 to 0.12).

The zone map shows how unevenly the network covers the district (Fig. 6). Only 18% of the district lies within 150 m of a collector, 19% at 150–400 m and 15% at 400–800 m, while 47% lies more than 800 m away, mainly in Y. Oxunboboyev and the foothills. The monitoring network is concentrated near the drainage network: 102 of 162 wells (63%) are within 400 m of a collector and only 28 (17%) more than 800 m away. Thus nearly half of the district, the part outside the reach of drainage, is poorly monitored.

![](maqola_EN/figures/Fig6_collector_zones.png)

*Figure 6. Distance zones around collectors: (a) July–August water-table depth, 2019–2025; (b) rate of water-table change (Sen slope; filled symbols p < 0.05).*

The long-term change also depended on distance (Table 7; Fig. 6b). The median Sen slope was 1.8 cm yr^−1^ within 150 m of a collector and 6.3 cm yr^−1^ beyond 800 m. The difference was 4.5 cm yr^−1^ (95% CI 1.6–8.0, p = 0.0002), and the relation held within blocks (ρ = 0.30 with distance, −0.45 with density).

## 4.6. Synthesis by block

Combining the layers by block (Table 4) shows that the blocks where data are least reliable are not those where waterlogging risk is highest. Mash'al, Z.M. Bobur and Istiqlol have reliable data, dense collector networks and the highest probability of shallow summer water tables. T. Mirzayev and Y. Oxunboboyev have the deepest water tables, the least reliable data and the sparsest networks. Y. Oxunboboyev has no collectors on the map, and only 57% of its area is covered by the summer map. Conclusions for these blocks are therefore conditional.

*Table 4. Block-level indicators from the GIS database*

| Block | Valid records, % | Censored among valid, % | Collector density, m ha^−1^ | Summer map coverage, % | Area with P > 0.3, % | Panel Sen slope, m yr^−1^ |
| --- | --- | --- | --- | --- | --- | --- |
| Istiqlol | 96.8 | 6.5 | 15.9 | 74 | 44 | +0.046 |
| Mash'al | 96.3 | 2.1 | 14.5 | 86 | 66 | +0.037 |
| Paxtakor | 92.3 | 5.9 | 8.0 | 100 | 13 | +0.038 |
| Z.M. Bobur | 89.5 | 6.0 | 10.9 | 85 | 48 | −0.022 (n.s.) |
| M. To'jiboyev | 83.8 | 10.4 | 6.8 | 71 | 16 | +0.033 |
| U. Qoraboyev | 78.9 | 10.6 | 13.3 | 95 | 6 | +0.058 |
| T. Mirzayev | 55.0 | 17.4 | 7.1 | 79 | 24 | +0.058 |
| Y. Oxunboboyev | 52.0 | 34.8 | 0.0 | 57 | 0 | — |
| District | 85.2 | 7.7 | 10.4 | 80 | 34 | +0.037 |

Note: collector density refers to collectors drawn on the map (on-farm drains excluded); Y. Oxunboboyev has no panel wells; n.s. — not significant (p = 0.13).

# 5. Discussion

## 5.1. Paper maps and monitoring wells are enough to build a working GIS

The reconstruction shows that a drainage-network GIS can be built without field surveys or satellite imagery when two common sources exist: a paper map and a coordinate table of observation wells. The wells serve as control points because they appear in both, and 181 such points gave a median residual of one pixel. The fitted pixel size matched the nominal map scale. In practice, the main errors came not from geometry but from label matching: duplicated numbers, merged values and names placed near the wrong line. These errors can be found with simple checks of value ranges and name formats. The limits are those of the source. On a 1:50,000 map a line is 20–30 m wide, so the database supports analyses at the scale of tens of metres, not field-level design. It also includes only what is drawn: on-farm drains, subsurface drains and the collector parts in Kyrgyzstan are missing.

## 5.2. Monitoring defects are systematic and spatial

Monitoring defects were concentrated where the water table is deep and wells are too shallow to reach it. Two opposite biases follow. If constant and censored values are treated as measurements, the mean level appears shallower than it is. If they are simply deleted, deep-groundwater areas drop out of the analysis. In both cases the error has one direction and does not average out (Helsel, 2005). The GIS made the pattern visible: unreliable wells formed a coherent south-eastern cluster, and the margin map pointed to well depth as the cause. The regional comparison shows that this is not a local problem. Across 14 districts, the share of constant records tracked district water-table depth.

A change in network composition is easily mistaken for a change of the water table. Here the unscreened mean exaggerated the rate of deepening by 30% and the depth by up to 0.55 m. A fixed panel of wells removes this effect. However, the panel is biased towards shallower wells, because deep wells dry out more often and leave it. It should therefore be used to estimate change, not the absolute level.

## 5.3. Depth maps hide the shallow water tables that matter

The variogram showed that about 60% of the variance occurs at distances shorter than the well spacing. In such a field kriging can only reproduce the district trend and smooth the rest. Its gain over the district mean was 12–13%, and it removed the shallow tail entirely. A kriged depth map is therefore not a safe basis for identifying waterlogged land: it showed critical summer depths on 0.4% of the area where a quarter of the wells had them. The exceedance-probability map uses the same kriging output but keeps the uncertainty, and the block ranking it produced was stable across thresholds and kriging variants. The absolute area at risk varied by a factor of two between methods. It should be reported as a range, not as a single number.

The density experiment explains why adding wells uniformly would not help. Below about 800 m spacing the error stops decreasing because the short-range variation is not captured until spacing falls to a few hundred metres. New wells are more useful where they answer a specific question: where the kriging error is largest, in blocks with high exceedance probability, and next to collectors scheduled for repair, where their records can measure the effect of the repair.

## 5.4. What the well–network geometry says about drainage

The water table was shallower near collectors and where the network was dense, which is opposite to what drainage should produce. The most likely explanation is reverse causality: collectors were built where groundwater was naturally shallow and waterlogging was a problem (Smedema et al., 2004). The within-block analysis does not contradict this, because collectors are also laid along the lowest and wettest parts within each block. Pre-construction water levels would be needed to test this directly, and they are not available. Two conclusions nevertheless follow. Comparing different places in one year cannot measure drainage performance, and design attributes in the cadastre say nothing about the present condition of a collector. Drainage effects must be estimated over time, by comparing the same wells before and after a change in the network.

The faster deepening far from collectors carries information about the 2016–2018 step. Repair of most state collectors in those years coincided with the step. If the repairs had caused it, deepening should have been strongest near collectors; it was strongest far from them. The step also occurred in 13 of 14 districts. Both observations point to regional factors such as water supply or irrigation practice. Near collectors, the water table may also be held close to the collector bed and therefore change less. A change in measurement practice in 2018 cannot be ruled out either.

## 5.5. Limitations

No field measurements were made to verify individual records or map features. The screening relies on passport well depths, which are themselves inaccurate in some wells (7 had a mean level below the passport depth). For spring 2025, two official sources differed by more than 0.3 m in one third of the records, which shows that new data also need checking. The network factors explained only about a fifth of the variance in water-table depth; the rest is due to local factors, such as irrigation timing, soil permeability and the state of on-farm drains, for which no well-level data exist. Y. Oxunboboyev and T. Mirzayev have few and unreliable wells, so results for these blocks are tentative.

## 5.6. Practical implications

Monitoring agencies can act on these results without new equipment. They should:
(i) keep wells and collectors in a GIS, built from existing maps where no digital map exists;
(ii) apply screening rules before data enter the cadastre;
(iii) record a dry well with a special code instead of a number;
(iv) document every change of the network with its date;
(v) deepen wells where the margin to the well bottom is below 1 m;
(vi) report waterlogging risk as exceedance probability by block rather than as a smoothed depth map.

# 6. Conclusions

1. A drainage-network GIS can be reconstructed from 1:50,000 paper maps by using observation wells as control points: 181 points gave a median residual of 1.9 m, and the fitted pixel size matched the nominal scale.
2. Of 80,636 groundwater-level records, 85.2% passed three physical checks, and 7.7% of the valid records were censored at the well bottom. Defects formed a spatial cluster where the water table is deep, and the same relation held across 14 districts (ρ = 0.82).
3. On a screened panel of 79 wells, the water table deepened by 0.037 m yr^−1^ in 2009–2025, mostly as a step after 2016; unscreened data overstated the rate 1.3-fold because the network changed.
4. Because neighbouring wells differ strongly, kriged depth maps understated the area of critical summer water tables by more than an order of magnitude. Exceedance-probability maps identified the same high-risk blocks under all thresholds and methods tested.
5. Shallower water tables near collectors reflect where collectors were built, not how well they work; drainage performance should be assessed over time at the same wells.

# Statements

**Data availability.** Monitoring data belong to the Andijan regional land reclamation expedition and are available from the authors with the expedition's permission. The reconstructed GIS layers (GeoPackage, File Geodatabase, Shapefile) and the analysis scripts are available from the authors on request.

**Related work.** \[If the results on map reconstruction (Section 3.1) or on exceedance-probability mapping (Section 4.4) appear earlier in a national journal or conference proceedings, cite those publications here and in the text, and state what is new in this paper.\]

**Acknowledgements.** \[The authors thank the Andijan regional land reclamation expedition and the Marhamat district land reclamation unit for providing data.\]

**Use of AI tools.** \[Describe here, according to the journal's policy, whether and how AI tools were used in data analysis or manuscript preparation.\]

**Author contributions.** \[To be agreed among the authors, e.g. using the CRediT taxonomy.\]

**Funding.** \[State the funding source or "This research received no external funding."\]

**Conflict of interest.** The authors declare no conflict of interest.

# References

Benjamini, Y., Hochberg, Y., 1995. Controlling the false discovery rate: a practical and powerful approach to multiple testing. Journal of the Royal Statistical Society: Series B 57, 289–300. https://doi.org/10.1111/j.2517-6161.1995.tb02031.x

Burgess, T.M., Webster, R., 1980. Optimal interpolation and isarithmic mapping of soil properties. I. The semi-variogram and punctual kriging. Journal of Soil Science 31, 315–331. https://doi.org/10.1111/j.1365-2389.1980.tb02084.x

Dukhovny, V., Umarov, P., Yakubov, H., Madramootoo, C.A., 2007. Drainage in the Aral Sea Basin. Irrigation and Drainage 56, S91–S100. https://doi.org/10.1002/ird.367

ESA, 2021. Copernicus DEM — Global and European Digital Elevation Model (COP-DEM), GLO-30. European Space Agency. https://doi.org/10.5270/ESA-c5d3d65

FAO, 2024. Global status of salt-affected soils — Main report. FAO, Rome. https://doi.org/10.4060/cd3044en

Forkutsa, I., Sommer, R., Shirokova, Y.I., et al., 2009. Modeling irrigated cotton with shallow groundwater in the Aral Sea Basin of Uzbekistan. Irrigation Science 27, 331–346. https://doi.org/10.1007/s00271-009-0148-1

Goovaerts, P., 1997. Geostatistics for Natural Resources Evaluation. Oxford University Press, New York.

Hamed, K.H., Rao, A.R., 1998. A modified Mann-Kendall trend test for autocorrelated data. Journal of Hydrology 204, 182–196. https://doi.org/10.1016/S0022-1694(97)00125-X

Helsel, D.R., 2005. Nondetects and Data Analysis: Statistics for Censored Environmental Data. Wiley, Hoboken.

Helsel, D.R., Hirsch, R.M., 1992. Statistical Methods in Water Resources. Elsevier, Amsterdam.

Hengl, T., 2009. A Practical Guide to Geostatistical Mapping, 2nd ed. Amsterdam.

Ibrakhimov, M., Khamzina, A., Forkutsa, I., et al., 2007. Groundwater table and salinity: spatial and temporal distribution and influence on soil salinization in Khorezm region (Uzbekistan, Aral Sea Basin). Irrigation and Drainage Systems 21, 219–236. https://doi.org/10.1007/s10795-007-9033-3

Isaaks, E.H., Srivastava, R.M., 1989. An Introduction to Applied Geostatistics. Oxford University Press, New York.

Karabayev, A., Sirochov, A., 2026. Algorithm for automatic control of the reliability of land reclamation monitoring data. Mashinasozlik ilmiy-texnika jurnali [Machine Building Scientific and Technical Journal] 2, 105–111 (in Uzbek).

Kendall, M.G., 1975. Rank Correlation Methods, 4th ed. Charles Griffin, London.

Kulmatov, R., Alimov, A., Opp, C., 2024. Determination and assessment of the groundwater table and mineralization in irrigated areas (Xojeli district, Republic of Karakalpakstan). BIO Web of Conferences 93, 04014.

Mann, H.B., 1945. Nonparametric tests against trend. Econometrica 13, 245–259. https://doi.org/10.2307/1907187

Matheron, G., 1963. Principles of geostatistics. Economic Geology 58, 1246–1266. https://doi.org/10.2113/gsecongeo.58.8.1246

Moran, P.A.P., 1950. Notes on continuous stochastic phenomena. Biometrika 37, 17–23. https://doi.org/10.1093/biomet/37.1-2.17

Okuda, Y., Onishi, J., Omori, K., et al., 2015. Current status and problems of the drainage system in Uzbekistan. Journal of Arid Land Studies 25, 81–84. https://doi.org/10.14976/jals.25.3_81

Oliver, M.A., Webster, R., 1990. Kriging: a method of interpolation for geographical information systems. International Journal of Geographical Information Systems 4, 313–332. https://doi.org/10.1080/02693799008941549

Oliver, M.A., Webster, R., 2014. A tutorial guide to geostatistics: computing and modelling variograms and kriging. Catena 113, 56–69. https://doi.org/10.1016/j.catena.2013.09.006

Pettitt, A.N., 1979. A non-parametric approach to the change-point problem. Journal of the Royal Statistical Society: Series C 28, 126–135. https://doi.org/10.2307/2346729

Sen, P.K., 1968. Estimates of the regression coefficient based on Kendall's tau. Journal of the American Statistical Association 63, 1379–1389. https://doi.org/10.1080/01621459.1968.10480934

Smedema, L.K., Vlotman, W.F., Rycroft, D.W., 2004. Modern Land Drainage: Planning, Design and Management of Agricultural Drainage Systems. A.A. Balkema, Leiden.

World Meteorological Organization, 2008. Guide to Hydrological Practices, Vol. I, 6th ed. WMO-No. 168. WMO, Geneva.
