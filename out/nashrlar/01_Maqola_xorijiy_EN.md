---
title: "Screening, mapping and network analysis of groundwater-level monitoring in an irrigated district of the Fergana Valley, Uzbekistan: a GIS-based assessment"
subtitle: "Manuscript prepared for Irrigation and Drainage (Wiley, ICID) — Research Article"
---

**Running title:** GIS assessment of groundwater-level monitoring

**Authors:** Abdumutalib Sirochov^1^ \[ORCID\], \[co-authors to be agreed with the supervisor, e.g. Anvarjon Karabayev^1^\]

^1^ Andijan Institute of Agriculture and Agrotechnologies, Andijan, Uzbekistan

**Correspondence:** Abdumutalib Sirochov, Andijan Institute of Agriculture and Agrotechnologies, \[postal address\], Andijan, Uzbekistan. Email: \[e-mail\]

# Abstract

Groundwater-level records from shallow observation wells are the main basis for assessing waterlogging and drainage on irrigated land in Central Asia. We assessed such records in Marhamat district, Uzbekistan (188 wells, 2009–2025). A GIS of the drainage network was rebuilt from paper maps, with 181 wells as control points (median error 1.9 m). Of 80,636 ten-day records, 85.2% passed screening. Defects clustered where the water table approaches the well bottom: valid records fell from 96–97% in shallow-groundwater blocks to 52–55% in deep ones. On a panel of 79 wells the water table deepened by 0.037 m yr^−1^, mostly after 2016. Unscreened data overstated this rate 1.3-fold because deeper wells joined the network. In summer, 24% of wells were shallower than 1.5 m, but the kriged map showed this on only 0.4% of the area. A map of the probability of exceeding 1.5 m identified the same three high-risk blocks under all methods tested. The water table was shallower near collectors, reflecting where collectors were built rather than how they perform. Records should be screened and placed in a GIS before such assessments, and risk should be mapped as probability.

**Keywords:** collector-drainage network; data quality; exceedance probability; georeferencing; groundwater monitoring; kriging

# Résumé

\[Draft French abstract; ICID provides or checks the French translation after acceptance.\]

En Asie centrale, l'engorgement des terres irriguées est évalué à partir de puits d'observation. Nous avons évalué ces relevés dans le district de Marhamat, Ouzbékistan (188 puits, 2009–2025). Un SIG du réseau de drainage a été reconstitué à partir de cartes papier, avec 181 puits comme points de calage (erreur médiane 1,9 m). Sur 80 636 relevés décadaires, 85,2 % ont été validés. Les défauts se concentrent là où la nappe approche du fond des puits (52–55 % de relevés valides contre 96–97 % ailleurs). Sur un panel de 79 puits, la nappe s'est approfondie de 0,037 m an^−1^, surtout après 2016 ; les données non contrôlées surestiment ce taux de 1,3 fois. En été, 24 % des puits avaient une nappe à moins de 1,5 m, mais la carte krigée n'en montrait que sur 0,4 % de la surface. Une carte de probabilité a désigné les trois mêmes secteurs à risque avec toutes les méthodes. La nappe était moins profonde près des collecteurs, ce qui reflète leur emplacement plutôt que leur efficacité. Les relevés doivent être contrôlés et intégrés dans un SIG avant ces évaluations, et le risque doit être cartographié en probabilité.

**Mots clés :** réseau de collecteurs-drains ; qualité des données ; probabilité de dépassement ; géoréférencement ; surveillance des nappes ; krigeage

# 1 | INTRODUCTION

Waterlogging and secondary salinization affect a large part of the irrigated land in arid regions; about 10% of irrigated cropland worldwide is salt-affected (FAO, 2024). In the Aral Sea Basin, collector-drainage networks were built to control the water table on several million hectares, and their condition has deteriorated since the 1990s (Dukhovny et al., 2007; Okuda et al., 2015). In Uzbekistan, the reclamation status of irrigated land is assessed from groundwater depth, groundwater mineralization and soil salinity. Groundwater depth is measured three times a month in a dense network of shallow observation wells.

These records are widely used to map groundwater depth and to relate it to irrigation and drainage (Ibrakhimov et al., 2007; Forkutsa et al., 2009; Kulmatov et al., 2024). Three assumptions behind such use are rarely tested. The first is that the records are valid. When the water table falls below the well bottom, the level cannot be measured; a number entered instead is a censored value and biases the mean towards shallower levels (Helsel, 2005). Wells are also added and abandoned, so the network mean can change when the water table does not. Trend tests such as Mann–Kendall and Sen's slope assume a homogeneous series and detect neither problem (Helsel & Hirsch, 1992). The second assumption is that points can be turned into reliable maps. Kriging smooths the field, and where neighbouring wells differ strongly it loses the shallowest values (Isaaks & Srivastava, 1989; Goovaerts, 1997). The third is that the position of wells relative to collectors is known. In many districts the network exists only on paper maps, and the cadastre lists collectors without geometry.

In an earlier paper we proposed an algorithm that detects values carried over between reporting periods (Karabayev & Sirochov, 2026). Here we combine data screening with a GIS rebuilt from paper maps and ask: (1) can a usable network GIS be rebuilt using the monitoring wells as control points; (2) how much of a district record is valid, and where are the defects; (3) how much do unscreened data and kriging distort the estimated change and extent of shallow water tables; and (4) what does well–network geometry tell about drainage?

# 2 | STUDY AREA AND DATA

Marhamat district lies in the south-east of the Fergana Valley (40°27′–40°37′ N, 72°12′–72°24′ E; Figure 1). Annual precipitation is 323 mm and reference evapotranspiration about 1185 mm. The district covers 329 km²; its northern and central parts are an irrigated plain at 550–650 m a.s.l., and the south rises towards the foothills on the border with Kyrgyzstan. Irrigated land is divided into eight administrative blocks. The reclamation cadastre (2021) lists 90 state collectors (265.8 km) and 332 on-farm drains (370.7 km).

![](maqola_EN/figures/Figure1_study_area.png)

*FIGURE 1 (a) Andijan region in Central Asia; (b) Marhamat district in Andijan region; (c) relief, irrigated blocks, collectors, canals and observation wells from the reconstructed GIS*

Four sources were available. A table exported from an earlier GIS holds the coordinates of 205 well points, and it is the only source with coordinates. Two 1:50,000 map sheets of the regional reclamation expedition show wells, collectors, canals and block boundaries, with labels for well numbers, the level and mineralization on 1 April 2024, and collector names, but they have no coordinates. The cadastre (well passports, collector attributes) and the monitoring tables have no location data. The tables record the groundwater level in 188 wells, mostly 2.5–3.5 m deep (median 3.2 m), 36 times a year. No independent observations are available for 2010, 2013 and 2017; these years were excluded, leaving 14 years and 80,636 records. Block and district subtotal rows were removed. For comparison, the same tables were analysed for all 14 districts of Andijan region (1973 wells, 914,169 records). Relief was taken from the Copernicus GLO-30 model (ESA, 2021).

# 3 | METHODS

## 3.1 | Reconstruction of the GIS

Each well appears in two sources: in the coordinate table with its coordinates and on the map with its number, so the wells can serve as control points. The map PDF was split into its text layer (each label with text, colour and position) and an image rendered without labels at 300 dpi (4.23 m per pixel). Well symbols (light-blue circles of 150–2500 pixels) were detected by colour, and the nearest black and red labels within about 380 m were attached as the well number and measured value. Wells whose number matched the coordinate table were used to fit an affine transformation from pixel coordinates to WGS 84 / UTM zone 43N by least squares; points with large residuals were removed and the fit repeated. Collectors (green) and canals (blue) were separated by colour, thinned to one-pixel skeletons and converted to polylines; spurs shorter than 40 m were dropped. Collector name labels were translated from the Uzbek abbreviations of the map to the Russian ones of the cadastre, attached to the nearest segment within 220 m, propagated through straight continuations at nodes (direction change < 40°) and joined to cadastre records. Block boundaries were completed by a cost-distance allocation in which the visible fragments of the red boundary line were 400 times more costly to cross than open ground. For each well, the GIS gives the distance to the nearest collector and canal, the collector length within 1 km and the elevation (Figure S1).

## 3.2 | Screening and trend estimation

Three rules were applied to each well-year: (i) *within-year constancy* — a well-year with more than six records was rejected if at least 30 of 36 (or the same proportion) were identical, since the water table under irrigation varies seasonally; (ii) *units* — values above 20 m, impossible in wells shallower than 6 m, were divided by 100; (iii) *network composition* — the number of wells and the share of records deeper than 5 m were tracked by year. A valid record within 0.1 m of the passport depth was flagged as censored. For each well, the margin between the passport depth and the mean 2019–2025 level was computed, and its effect on the occurrence of a constant record was estimated by logistic regression.

Long-term change was estimated on a panel of wells observed in all 14 years without constant records, using the Mann–Kendall test and Sen's slope on actual years (Mann, 1945; Sen, 1968). Because annual means were autocorrelated (lag-1 coefficient 0.87), the Hamed–Rao correction was applied (Hamed & Rao, 1998), and the change point was located with the Pettitt test (Pettitt, 1979). Trends of individual wells were tested with the Benjamini–Hochberg correction (Benjamini & Hochberg, 1995).

## 3.3 | Mapping and its uncertainty

The screened mean level of 2019–2025 (162 wells) and the July–August mean of the same years (161 wells) were mapped by ordinary kriging. Spherical, exponential and Gaussian variograms were fitted and evaluated by leave-one-out cross-validation using RMSE and the root-mean-square standardised error (RMSSE), which is close to 1 when the kriging variance matches the real error (Oliver & Webster, 2014). Ordinary kriging was compared with universal kriging, regression kriging with network covariates, the nearest-well value and the district mean. Maps were restricted to areas within 1.5 km of a well. Because kriging smooths extremes, we also mapped the probability that the summer level is shallower than the critical depth z~c~ = 1.5 m, P = Φ((z~c~ − ẑ)/σ~K~), where ẑ is the kriged level, σ~K~ its standard error and Φ the standard normal distribution function. The share of each block's area with P > 0.3 was used to rank blocks, and the ranking was checked for z~c~ = 2.0 and 2.5 m, for log-kriging and for indicator kriging (Goovaerts, 1997). To test the effect of network density, 34 wells were held out and predicted from random subsets of 25–100% of the remaining 128 wells (40 repetitions each).

## 3.4 | Water table and the drainage network

Spearman correlations were computed between the mean 2019–2025 level of 162 wells and distance to the nearest collector, collector length within 1 km, distance to the nearest canal and elevation. A multiple regression with log-transformed distances and HC3 standard errors separated the factors, and a two-segment regression located the distance beyond which the level no longer changes. Because neighbouring wells are not independent, correlations were recomputed with a block bootstrap over 2 × 2 km cells, residuals were tested with Moran's I (Moran, 1950), and regressions were repeated with block fixed effects. Distance zones of 0–150, 150–400, 400–800 and > 800 m were drawn around all digitised collectors. Computations used Python (geopandas, shapely, pyproj, scikit-image, pykrige, statsmodels, pymannkendall).

# 4 | RESULTS

## 4.1 | Accuracy of the GIS

Of 202 well symbols detected on the map, 190 matched the coordinate table. Nine points with large residuals were removed; all resulted from label-matching errors such as duplicated numbers. With the remaining 181 points, the median residual was 1.9 m and the RMSE 11.9 m; 91% of residuals were below 5 m, i.e. one or two pixels (Table 1). The fitted pixel size (4.232 m) matched the theoretical value for a 1:50,000 map at 300 dpi (4.233 m), so the map scale is undistorted.

TABLE 1 Accuracy and content of the reconstructed GIS

| Indicator | Value |
| --- | --- |
| Well symbols detected / matched to coordinate table | 202 / 190 |
| Control points retained | 181 |
| Median residual / RMSE | 1.9 m / 11.9 m |
| Residuals below 5 m | 91% |
| Fitted / theoretical pixel size | 4.232 / 4.233 m |
| Collector segments | 332 (214.6 km) |
| Canal segments | 426 (170.9 km) |
| Collectors linked to the cadastre | 60 (114.8 km of map length) |
| Blocks | 8 (32,872 ha; irrigated 20,662 ha) |
| Distance from well to nearest collector | median 291 m (IQR 130–600 m) |

The digitised collectors were 19% shorter than the state collectors in the cadastre. Not all collectors are drawn, collectors beside canals merge into one line, and parts of inter-state collectors lie outside the map in Kyrgyzstan; on-farm drains are not drawn at all. The median ratio of map length to cadastre length for the 60 linked collectors was 0.85. Each of the eight block names fell inside its reconstructed block, and all 174 wells with a passport lay in the block given in the passport. Because a line on a 1:50,000 map is 20–30 m wide on the ground, distances from wells to collectors are known to within a few tens of metres.

## 4.2 | Validity of the records and its spatial pattern

Of 80,636 records, 68,677 (85.2%) passed screening. Within-year constancy was the main defect: 350 well-years (11,959 records) in 61 wells, 44 of them in at least three years. The most frequent constant values were 3.0, 2.8, 3.2 and 2.6 m, typical well depths, and 53% of constant values were within 0.3 m of the well bottom. Twelve values had been recorded in centimetres. Among valid records, 5307 (7.7%) were censored. In 2018, 60 new wells joined the network and the number of observed wells rose from 128–138 to 188; records deeper than 5 m rose from 0–0.1% to 3.4–5.3% per year, and censored records from 29–137 to 469–848 per year.

The GIS showed that defects were spatially clustered (Figure 2a). Of 38 wells with less than 75% valid records, 32 lay in the four south-eastern blocks. The margin map explains why (Figure 2b): 74 of 176 wells had a margin below 1 m, and these had 82.6% valid records against 96.1% in the others. Each additional metre of margin reduced the odds of a constant record by a factor of 0.37 (p < 0.001; n = 2059 well-years). Valid records ranged from 96–97% in the shallow-groundwater blocks Mash'al and Istiqlol to 52–55% in the deep-groundwater blocks T. Mirzayev and Y. Oxunboboyev (Table 2). Across the 14 districts of the region, the share of constant records was strongly correlated with district median water-table depth (ρ = 0.82, 95% CI 0.43–0.95).

![](maqola_EN/figures/Figure2_data_validity.png)

*FIGURE 2 (a) Share of valid records by well, 2009–2025 (block labels: share by block); (b) margin between the well bottom and the mean 2019–2025 level (block labels: median)*

TABLE 2 Block-level indicators from the GIS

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

*Note*: Collector density refers to collectors drawn on the map; Y. Oxunboboyev has no panel wells; n.s., not significant (p = 0.13).

## 4.3 | Long-term change

The panel of 79 wells showed the water table deepening from 1.57 m in 2009 to 2.05 m in 2025 (τ = 0.80, p = 0.0001; Sen slope 0.037 m yr^−1^, 95% CI 0.028–0.045; Figure 3a). The change was mainly a step: 1.60 m in 2009–2016 against 1.93 m in 2018–2025, with a Pettitt change point after 2016 (p = 0.018). The trend remained significant with the Hamed–Rao correction (p = 0.0001). Excluding censored records reduced the rate to 0.030 m yr^−1^, so the true rate lies between 0.030 and 0.037 m yr^−1^. Unscreened data gave 0.044 m yr^−1^, 1.3 times the panel estimate, and levels 0.31–0.55 m deeper in every year, mainly because of the deeper wells added in 2018. Of 163 wells with at least eight valid years, 42 deepened and 3 became shallower after the false-discovery-rate correction. Across the region the water table deepened in 13 of 14 districts (median 3.1 cm yr^−1^).

![](maqola_EN/figures/Figure3_water_table_trend.png)

*FIGURE 3 (a) Annual mean water-table depth: unscreened mean of all wells and screened panel of 79 wells; (b) mean seasonal course by ten-day period*

## 4.4 | Maps and their uncertainty

The median spacing of neighbouring wells was 608 m. At 0.5–1.0 km the semivariance already reached 0.47–0.48 m², about 60% of the total variance (0.80 m²), and beyond this the variogram rose without a sill, indicating a district trend (17% of the variance; deepening of 0.10 m km^−1^ eastwards and 0.05 m km^−1^ southwards). The exponential model fitted by hand (nugget 0.418 m²) gave the smallest error with a correct error estimate (RMSSE 0.98); an automatically fitted model understated the error by nearly half (RMSSE 1.85). All methods performed similarly (Table 3): kriging reduced the error relative to the district mean by only 12–13%, and the nearest-well value was worse than the mean.

TABLE 3 Leave-one-out cross-validation of mapping methods

| Method | Annual: RMSE, m | RMSSE | July–August: RMSE, m | RMSSE |
| --- | --- | --- | --- | --- |
| District mean | 0.899 | — | 0.824 | — |
| Nearest well | 1.004 | — | 0.923 | — |
| Ordinary kriging | 0.778 | 0.98 | 0.727 | 1.00 |
| Universal kriging | 0.787 | 1.01 | 0.735 | 1.02 |
| Regression kriging (network covariates) | 0.768 | 0.99 | 0.718 | 1.00 |

Smoothing was decisive for the summer map (Figure 4a). In July–August, 39 of 161 wells (24%) were shallower than 1.5 m, yet the kriged map showed such depths on only 0.4% of the area. Cell declustering left 21–25% of wells shallower than 1.5 m, so this is not a sampling artefact, and in cross-validation kriging predicted no well shallower than 1.5 m. The probability map gave a different picture (Figure 4b): P > 0.3 covered 34% of the mapped area and, in particular, 66% of Mash'al, 48% of Z.M. Bobur and 44% of Istiqlol, which together held 31 of the 39 shallow wells. In U. Qoraboyev, 35% of the area had an estimated summer depth shallower than 2.0 m but only 6% had P > 0.3: there the water table usually stays at 1.5–2.0 m. The percentages depended on the threshold (P > 0.3 on 71% of the area for z~c~ = 2.0 m and 91% for 2.5 m) and on the method (18% with indicator kriging, 31% with log-kriging), but the same three blocks ranked highest in every case.

![](maqola_EN/figures/Figure4_kriging_probability.png)

*FIGURE 4 July–August water-table depth, 2019–2025: (a) ordinary kriging estimate; (b) probability of depth < 1.5 m (black line, P = 0.3; block labels: share of area with P > 0.3)*

Network density limited map accuracy. With 32 wells (1.2 km spacing) the hold-out error was 0.84 m, close to that of the district mean; with 90 wells (810 m) it fell to 0.79 m and with 109–128 wells it stayed at 0.78–0.80 m.

## 4.5 | Water table and the drainage network

The water table was shallower closer to collectors (Table 4): 1.95 m within 150 m against 3.17 m beyond 800 m (ρ = 0.42, 95% CI 0.28–0.54). Network density was more strongly related (ρ = −0.47); each additional kilometre of collectors within 1 km made the water table 0.17 m shallower. The level deepened by 0.11 m per 100 m up to about 1000 m and hardly changed beyond (breakpoint CI 250–1075 m). Distance to canals and elevation were weak and not significant once the network variable was included; together the factors explained 19–21% of the variance. The relations held under the block bootstrap and weakened by only 12–17% with block fixed effects. Cadastre attributes of the nearest collector (age, design drainage module) were unrelated to the water table (ρ = −0.01 to 0.12).

TABLE 4 Water table and its change by distance to the nearest collector (screened data)

| Distance | Wells | Annual mean, m | Jul–Aug, m | Seasonal rise, m | Wells < 1.5 m in summer, % | Median Sen slope, cm yr^−1^ |
| --- | --- | --- | --- | --- | --- | --- |
| 0–150 m | 46 | 1.95 | 1.77 | 0.41 | 39 | +1.8 |
| 150–400 m | 56 | 2.24 | 2.02 | 0.46 | 29 | +2.1 |
| 400–800 m | 32 | 2.37 | 2.13 | 0.56 | 16 | +2.9 |
| > 800 m | 28 | 3.17 | 2.77 | 0.65 | 0 | +6.3 |

*Note*: Seasonal values for 2019–2025; Sen slopes for 149 wells with at least eight years.

Only 18% of the district lies within 150 m of a collector, whereas 47% lies more than 800 m away (Figure 5). The monitoring network follows the drainage network: 63% of wells are within 400 m of a collector and only 17% beyond 800 m, so nearly half of the district is poorly monitored. The long-term deepening also depended on distance (Figure 5b): the median Sen slope was 1.8 cm yr^−1^ within 150 m and 6.3 cm yr^−1^ beyond 800 m (difference 4.5 cm yr^−1^, 95% CI 1.6–8.0, p = 0.0002).

![](maqola_EN/figures/Figure5_collector_zones.png)

*FIGURE 5 Distance zones around collectors: (a) July–August water-table depth, 2019–2025; (b) rate of water-table change (Sen slope; filled symbols, p < 0.05)*

# 5 | DISCUSSION

**A working GIS from existing sources.** A drainage-network GIS could be built without field surveys from a paper map and a coordinate table of wells. The wells served as control points because they appear in both, and the fitted pixel size matched the nominal scale. The main errors came from label matching, not geometry, and were found by simple checks of value ranges and name formats. The GIS inherits the limits of its source: it supports analyses at the scale of tens of metres and lacks on-farm and subsurface drains.

**Monitoring defects are systematic.** Defects clustered where the water table approaches the well bottom, and the same relation held across 14 districts. Treating constant and censored values as measurements makes the water table appear shallower than it is, whereas deleting them drops deep-groundwater areas from the analysis; in both cases the error has one direction and does not average out (Helsel, 2005). A change in network composition was easily mistaken for a change of the water table. A fixed panel removes this effect, but it is biased towards shallower wells and should be used for change, not for absolute level.

**Depth maps hide the shallow water tables that matter.** About 60% of the variance occurs at distances shorter than the well spacing, so kriging can reproduce only the district trend. It removed the shallow tail almost entirely. The probability map uses the same kriging output but retains the uncertainty, and its block ranking was stable, whereas the area at risk varied by a factor of two between methods and should be reported as a range. Adding wells uniformly would not help below about 800 m spacing. New wells are more useful where the kriging error is largest, in high-risk blocks and next to collectors scheduled for repair.

**What well–network geometry says about drainage.** The water table was shallower near collectors, the opposite of what drainage should produce. The likely explanation is that collectors were built where groundwater was naturally shallow (Smedema et al., 2004). One-year comparisons between places therefore cannot measure drainage performance, and cadastre design attributes say nothing about present condition; drainage effects must be estimated over time at the same wells. Most state collectors were repaired in 2016–2018, together with the step in the water table, but deepening was strongest far from collectors and occurred in 13 of 14 districts, which points to regional factors such as water supply. A change in measurement practice in 2018 cannot be excluded.

**Limitations.** No field checks of individual records or map features were made. Passport depths are themselves inaccurate in some wells (7 wells had a mean level below the passport depth), and two official sources for spring 2025 differed by more than 0.3 m in one third of the records. The network factors explained only about a fifth of the variance. Results for Y. Oxunboboyev and T. Mirzayev, with few and unreliable wells, are tentative.

**Practical implications.** Monitoring agencies can (i) keep wells and collectors in a GIS, built from existing maps where necessary; (ii) screen records before they enter the cadastre; (iii) record a dry well with a special code instead of a number; (iv) document network changes with dates; (v) deepen wells where the margin is below 1 m; and (vi) report waterlogging risk as exceedance probability by block.

# 6 | CONCLUSIONS

1. A drainage-network GIS can be reconstructed from 1:50,000 paper maps using observation wells as control points (median residual 1.9 m).
2. Of 80,636 records, 85.2% passed three physical checks; defects clustered where the water table is deep, in Marhamat and across 14 districts.
3. The water table deepened by 0.037 m yr^−1^ in 2009–2025, mostly after 2016; unscreened data overstated the rate 1.3-fold.
4. Kriged depth maps understated the area of critical summer water tables by more than an order of magnitude; exceedance-probability maps identified the same high-risk blocks under all methods.
5. Shallower water tables near collectors reflect where collectors were built; drainage performance should be assessed over time at the same wells.

# ACKNOWLEDGEMENTS

\[The authors thank the Andijan regional land reclamation expedition and the Marhamat district land reclamation unit for providing data.\]

# CONFLICT OF INTEREST STATEMENT

The authors declare no conflicts of interest.

# DATA AVAILABILITY STATEMENT

Monitoring data belong to the Andijan regional land reclamation expedition and are available from the corresponding author with the expedition's permission. The reconstructed GIS layers and analysis scripts are available from the corresponding author on reasonable request.

\[Also to complete according to the journal's submission form: funding statement; author contributions (CRediT); statement on the use of AI tools; earlier publications of related results (if the map reconstruction or the probability mapping appear first in national journals or conference proceedings, cite them here).\]

# SUPPORTING INFORMATION

Figure S1. Structure of the reconstructed GIS: layers, geometry type, number of features and attributes.

# REFERENCES

Benjamini, Y. & Hochberg, Y. (1995) Controlling the false discovery rate: a practical and powerful approach to multiple testing. *Journal of the Royal Statistical Society: Series B*, 57, 289–300. https://doi.org/10.1111/j.2517-6161.1995.tb02031.x

Dukhovny, V., Umarov, P., Yakubov, H. & Madramootoo, C.A. (2007) Drainage in the Aral Sea Basin. *Irrigation and Drainage*, 56, S91–S100. https://doi.org/10.1002/ird.367

ESA (2021) *Copernicus DEM — Global and European Digital Elevation Model (COP-DEM), GLO-30*. European Space Agency. https://doi.org/10.5270/ESA-c5d3d65

FAO (2024) *Global status of salt-affected soils — Main report*. Rome: FAO. https://doi.org/10.4060/cd3044en

Forkutsa, I., Sommer, R., Shirokova, Y.I., Lamers, J.P.A., Kienzler, K., Tischbein, B. et al. (2009) Modeling irrigated cotton with shallow groundwater in the Aral Sea Basin of Uzbekistan. *Irrigation Science*, 27, 331–346. https://doi.org/10.1007/s00271-009-0148-1

Goovaerts, P. (1997) *Geostatistics for natural resources evaluation*. New York: Oxford University Press.

Hamed, K.H. & Rao, A.R. (1998) A modified Mann-Kendall trend test for autocorrelated data. *Journal of Hydrology*, 204, 182–196. https://doi.org/10.1016/S0022-1694(97)00125-X

Helsel, D.R. (2005) *Nondetects and data analysis: statistics for censored environmental data*. Hoboken: Wiley.

Helsel, D.R. & Hirsch, R.M. (1992) *Statistical methods in water resources*. Amsterdam: Elsevier.

Ibrakhimov, M., Khamzina, A., Forkutsa, I., Paluasheva, G., Lamers, J.P.A., Tischbein, B. et al. (2007) Groundwater table and salinity: spatial and temporal distribution and influence on soil salinization in Khorezm region (Uzbekistan, Aral Sea Basin). *Irrigation and Drainage Systems*, 21, 219–236. https://doi.org/10.1007/s10795-007-9033-3

Isaaks, E.H. & Srivastava, R.M. (1989) *An introduction to applied geostatistics*. New York: Oxford University Press.

Karabayev, A. & Sirochov, A. (2026) Algorithm for automatic control of the reliability of land reclamation monitoring data. *Mashinasozlik ilmiy-texnika jurnali*, 2, 105–111 (in Uzbek).

Kulmatov, R., Alimov, A. & Opp, C. (2024) Determination and assessment of the groundwater table and mineralization in irrigated areas (Xojeli district, Republic of Karakalpakstan). *BIO Web of Conferences*, 93, 04014.

Mann, H.B. (1945) Nonparametric tests against trend. *Econometrica*, 13, 245–259. https://doi.org/10.2307/1907187

Moran, P.A.P. (1950) Notes on continuous stochastic phenomena. *Biometrika*, 37, 17–23. https://doi.org/10.1093/biomet/37.1-2.17

Okuda, Y., Onishi, J., Omori, K. et al. (2015) Current status and problems of the drainage system in Uzbekistan. *Journal of Arid Land Studies*, 25, 81–84. https://doi.org/10.14976/jals.25.3_81

Oliver, M.A. & Webster, R. (2014) A tutorial guide to geostatistics: computing and modelling variograms and kriging. *Catena*, 113, 56–69. https://doi.org/10.1016/j.catena.2013.09.006

Pettitt, A.N. (1979) A non-parametric approach to the change-point problem. *Journal of the Royal Statistical Society: Series C*, 28, 126–135. https://doi.org/10.2307/2346729

Sen, P.K. (1968) Estimates of the regression coefficient based on Kendall's tau. *Journal of the American Statistical Association*, 63, 1379–1389. https://doi.org/10.1080/01621459.1968.10480934

Smedema, L.K., Vlotman, W.F. & Rycroft, D.W. (2004) *Modern land drainage: planning, design and management of agricultural drainage systems*. Leiden: A.A. Balkema.
