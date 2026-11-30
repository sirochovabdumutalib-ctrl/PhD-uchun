---
title: "Hidden defects in groundwater-level monitoring data bias trend estimates in irrigated lands: evidence from the Fergana Valley, Uzbekistan"
subtitle: "Draft manuscript — for the author's revision before submission"
---

**Authors:** Abdumutalib Sirochov^1^, \[co-authors to be agreed, e.g. Anvarjon Karabayev^1^\]

^1^ Andijan Institute of Agriculture and Agrotechnologies, Andijan, Uzbekistan. Corresponding author: \[e-mail\]

# Abstract

Groundwater-level monitoring networks are the main source of information on the reclamation status of irrigated land in Central Asia, yet the records are rarely checked before they are used. We screened 80,636 decadal (ten-day) groundwater-level records from 188 observation wells in Marhamat district (Andijan region, Uzbekistan) for 2009–2025 using three physically based rules: within-year constancy, unit errors and changes in network composition. Of all records, 85.2% passed screening and 7.7% of the valid records were censored, i.e. the level had reached the well bottom. Defects were not random: in shallow-groundwater blocks 96–97% of records were valid, in deep-groundwater blocks only 52–55%. The probability of a constant record rose sharply as the distance between the water table and the well bottom fell (odds ratio 0.37 per metre of margin, n = 2,059 well-years), showing that most constant records are written for dry wells. The same pattern held across 14 districts of the region (1,973 wells, 914,169 records; Spearman ρ = 0.82 between the share of constant records and district water-table depth). A panel of 79 wells observed in all 14 years showed that the water table deepened from 1.57 m to 2.05 m (Sen slope 0.037 m yr^−1^, 95% CI 0.028–0.045), mostly as a step after 2016. Unscreened data overstated the rate by a factor of 1.3 and the depth by 0.31–0.55 m, mainly because 60 deeper wells joined the network in 2018. Screening rules of this kind need no additional measurements and should precede any trend or reliability assessment of drainage systems.

**Keywords:** groundwater monitoring; data quality; censored data; Mann–Kendall test; drainage; Uzbekistan

# 1. Introduction

Secondary salinization and waterlogging threaten a large part of the irrigated land in arid regions; about 10% of irrigated cropland worldwide is affected by salinity (FAO, 2024). In the Aral Sea Basin, collector-drainage networks were built on 5.35 million hectares, and their deterioration since the 1990s has been linked to reduced funding and weakened institutions (Dukhovny et al., 2007; Okuda et al., 2015). Uzbekistan assesses the reclamation status of irrigated land using three indicators: groundwater depth, groundwater mineralization and soil salinity. The first of these is measured in a dense network of shallow observation wells.

Studies in the region have used these data to map groundwater depth and salinity and to relate them to irrigation (Ibrakhimov et al., 2007; Forkutsa et al., 2009; Kulmatov et al., 2024). Trend analysis of hydrological series usually relies on the Mann–Kendall test and Sen's slope (Mann, 1945; Kendall, 1975; Sen, 1968; Helsel and Hirsch, 1992). These methods assume that the series is homogeneous: the same wells are measured in the same way every year. The WMO guide treats primary data checking as a mandatory step (WMO, 2008), but published studies of irrigated areas in Central Asia rarely report whether the monitoring data were checked.

Two features of shallow-well networks make checking essential. First, when the water table falls below the well bottom, the true level cannot be measured; the record is censored and, if entered as a number, biases the mean towards shallower levels (Helsel, 2005). Second, wells are added, deepened or abandoned over time, so the network mean changes even when the water table does not.

In a previous paper we proposed an algorithm that detects values carried over between reporting periods by means of a uniqueness index (Karabayev and Sirochov, 2026). Here we address other defect types that the uniqueness index does not capture — within-year constant records, censoring at the well bottom and changes in network composition — and quantify their effect on trend estimates. This study asks three questions: (1) how much of a typical district monitoring record passes simple physical checks; (2) whether defects are random or concentrated where the water table is deep; and (3) how much unscreened data distort the estimated long-term change of the water table.

# 2. Study area and data

Marhamat district lies in the south-east of the Fergana Valley (40°27′–40°37′ N, 72°12′–72°24′ E; Fig. 1). The climate is arid continental: annual precipitation is 323 mm against reference evapotranspiration of about 1,185 mm. Irrigated land is divided into eight administrative blocks (massifs). The drainage network comprises 90 state collectors (265.8 km) and 332 on-farm drains (370.7 km).

The regional land reclamation expedition records groundwater level in 188 observation wells three times a month (36 decadal records per year). Wells are mostly 2.5–3.5 m deep (median 3.2 m). We used the records for 2009–2025. No independent observations are available for 2010, 2013 and 2017, so these years were excluded, leaving 14 years. Block subtotal rows in the tables were removed before analysis. For regional comparison, the same tables were analysed for all 14 districts of Andijan region (1,973 wells, 914,169 records; no regional table was available for 2024).

*Figure 1. Location of Marhamat district, irrigated blocks, drainage network and observation wells.* \[figures/map1_location.png\]

# 3. Methods

## 3.1. Screening rules

Three rules were applied to each well and year.

1. *Within-year constancy.* Groundwater level in irrigated land varies seasonally, so a well-year is rejected if it has more than six records and at least 30 of 36 (or the same proportion) are identical. The proportion criterion also captures dry wells in which a nominal value is written for most of the year and a different value in one or two months.
2. *Units.* Values above 20 m are physically impossible for wells shallower than 6 m; they were recorded in centimetres and divided by 100.
3. *Network composition.* The number of wells observed each year and the share of records deeper than 5 m were tracked. An abrupt change indicates that new wells or new measurement conditions entered the record.

In addition, a valid record was flagged as censored when it was within 0.1 m of the well depth given in the well passport. Defective records were removed, not replaced. Reliability was expressed as the share of valid records, by year, block and well.

## 3.2. Trend estimation

Long-term change was estimated on a panel of wells observed in all 14 years that never produced a constant record. Annual means and July–August means were computed for each well and averaged across the panel. Trend significance was tested with the Mann–Kendall test and the rate with Sen's slope, computed on actual years so that the missing years do not distort it. Because consecutive annual means were strongly autocorrelated (lag-1 coefficient 0.87), the Hamed–Rao correction was also applied (Hamed and Rao, 1998), and the change point was located with the Pettitt test (Pettitt, 1979). Trends of individual wells (≥ 8 valid years) were tested with the Benjamini–Hochberg false-discovery-rate correction (Benjamini and Hochberg, 1995). For comparison, the same statistics were computed on the unscreened mean of all wells.

## 3.3. Drivers of defects

The margin between the well bottom and the mean water level was computed for each well-year. The relationship between margin and the occurrence of a constant record was estimated with logistic regression. At district scale, Spearman correlations between the share of constant records and the median water-table depth were computed with Fisher and bootstrap confidence intervals.

All calculations were done in Python (pandas, statsmodels, pymannkendall); the scripts are available from the author.

# 4. Results

## 4.1. How much of the record is valid

Of 80,636 records, 68,677 (85.2%) passed screening (Table 1). Within-year constancy was the main defect: 350 well-years (11,959 records) carried a single value for practically the whole year; in 270 of them all values were identical. The most frequent constant value was 3.0 m (77 well-years), followed by 2.8, 3.2 and 2.6 m — typical well depths. For wells with a known depth, 53% of constant values were within 0.3 m of the well bottom. Twelve values were recorded in centimetres. Among valid records, 5,307 (7.7%) were censored.

*Table 1. Screening results, Marhamat district, 2009–2025*

| Indicator | Value |
| --- | --- |
| Wells / records | 188 / 80,636 |
| Constant well-years (records) | 350 (11,959) |
| Wells with constant records in ≥ 3 years | 44 |
| Unit errors | 12 |
| Valid records | 68,677 (85.2%) |
| Censored among valid records | 5,307 (7.7%) |
| Wells added in 2018 | 60 |

The network changed abruptly in 2018, when 60 new wells joined and the number of observed wells rose from 128–138 to 188. Before 2018 records deeper than 5 m were almost absent (0–0.1%); from 2018 they made up 3.4–5.3% each year, and censored records rose from 29–137 to 469–848 per year.

## 4.2. Defects are concentrated where groundwater is deep

Data reliability differed sharply between blocks. In the shallow-groundwater blocks Mash'al and Istiqlol, 96–97% of records were valid. In the deep-groundwater blocks T. Mirzayev and Y. Oxunboboyev only 52–55% were valid, and 17–35% of the valid records were censored. Of 38 wells with less than 75% valid records, 32 lay in the south-eastern blocks (Fig. 2).

The margin to the well bottom explained this pattern. When the margin was below 0.5 m, 49% of well-years were constant; at 1.0–1.5 m, only 5%. Each additional metre of margin reduced the odds of a constant record by a factor of 0.37 (p < 0.001; n = 2,059 well-years). Wells with a margin below 1 m had 82.6% valid records on average, the others 96.1%. A residual 9–15% of constant records in wells with a margin above 1.5 m points to reporting practice as a secondary cause.

The same relation held across the 14 districts of the region. The share of constant records ranged from 0% to 37.5% and was strongly correlated with district median water-table depth (ρ = 0.82, 95% CI 0.43–0.95); the share of valid records was inversely correlated (ρ = −0.81).

*Figure 2. Share of valid records by well (a) and margin between the well bottom and the 2019–2025 mean water level (b).* \[figures/map2_data_quality.png\]

## 4.3. Long-term change of the water table

The panel of 79 wells showed a clear deepening of the water table: from 1.57 m in 2009 to 2.05 m in 2025 (Mann–Kendall τ = 0.80, p = 0.0001; Sen slope 0.037 m yr^−1^, 95% CI 0.028–0.045; Fig. 3). The July–August level, when the drainage load is highest, deepened at the same rate (1.41 to 1.87 m; 0.037 m yr^−1^). The change was mainly a step: the mean was 1.60 m in 2009–2016 and 1.93 m in 2018–2025 (difference 0.33 m, p < 0.001; Pettitt change point after 2016, p = 0.018). Within 2009–2016 there was no significant trend, whereas in 2018–2025 the deepening continued (0.033 m yr^−1^, p = 0.035).

The result was robust. The Hamed–Rao correction kept the trend significant (p = 0.0001); pre-whitening gave p = 0.10, as expected for a 14-year series with a step. Excluding censored records reduced the rate to 0.030 m yr^−1^ (p = 0.0005), so the true rate lies between 0.030 and 0.037 m yr^−1^.

Unscreened data gave a different picture: the mean of all wells moved from 1.89 m to 2.53 m, a rate of 0.044 m yr^−1^, 1.3 times the panel estimate, and the mean level itself was 0.31–0.55 m deeper every year. The main reason was the inclusion of deeper wells in 2018.

*Figure 3. Water-table depth: (a) annual mean of all wells without screening and of the panel of 79 screened wells; (b) mean seasonal course by decade.* \[figures/ch3_dynamics.png\]

The district mean hid different behaviour of the blocks (Table 2). Six blocks deepened at 0.033–0.058 m yr^−1^, while in Z.M. Bobur the water table rose to 1.29–1.75 m in 2019–2024 and returned to 1.87 m in 2025, with no significant change over the whole period (p = 0.13). Of 163 wells with at least eight valid years, 42 deepened and 3 became shallower after the false-discovery-rate correction.

*Table 2. Water-table change by block (panel wells)*

| Block | Wells | 2009, m | 2025, m | 2009–2016, m | 2018–2025, m | τ | p | Sen slope, m yr^−1^ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Istiqlol | 15 | 1.51 | 2.29 | 1.76 | 2.23 | 0.648 | 0.002 | +0.046 |
| M. To'jiboyev | 10 | 1.79 | 1.85 | 1.62 | 1.88 | 0.626 | 0.002 | +0.033 |
| Mash'al | 15 | 1.36 | 1.78 | 1.36 | 1.74 | 0.670 | 0.001 | +0.037 |
| Paxtakor | 8 | 1.82 | 2.39 | 1.89 | 2.32 | 0.692 | 0.0007 | +0.038 |
| T. Mirzayev | 6 | 1.46 | 2.38 | 1.48 | 1.91 | 0.824 | 0.0001 | +0.058 |
| U. Qoraboyev | 8 | 1.61 | 2.07 | 1.55 | 2.07 | 0.714 | 0.0005 | +0.058 |
| Z.M. Bobur | 8 | 1.84 | 1.87 | 1.83 | 1.61 | −0.319 | 0.13 | −0.022 |
| District | 79 | 1.57 | 2.05 | 1.60 | 1.93 | 0.802 | 0.0001 | +0.037 |

In the region, the water table deepened significantly in 13 of 14 districts (median 3.1 cm yr^−1^); Marhamat (3.5 cm yr^−1^) was close to the median. The fastest rates were found in districts with the deepest water table and the least reliable data, so district rates should be compared with caution (Fig. 4).

*Figure 4. Districts of Andijan region: (a) share of valid records; (b) rate of water-table change and summer median depth.* \[figures/fig312_region.png\]

# 5. Discussion

The main finding is that monitoring defects are systematic. They are concentrated where the water table is deep and wells are too shallow to reach it. Two opposite biases follow. If constant and censored values are treated as measurements, the mean water level appears shallower than it is. If they are simply deleted, deep-groundwater areas drop out of the analysis. In both cases the error has one direction, which is why such data cannot be corrected by averaging (Helsel, 2005).

The second finding concerns network change. A change in network composition is easy to mistake for a change of the water table. In our case the unscreened mean exaggerated the rate of deepening by 30% and the depth by up to 0.55 m. A fixed panel of wells removes this effect, but it is biased towards shallower wells, because deep wells dry out more often and leave the panel. The panel should therefore be used to estimate change, not the absolute level.

The causes of the 2016–2018 step cannot be separated with the available data. Repair of 55 of the 90 collectors in 2016–2018 coincided with the step, but the deepening was stronger far from collectors and occurred in 13 of 14 districts, which points to regional factors such as water supply. A change in measurement practice in 2018 cannot be ruled out either.

Limitations: no field measurements were made to verify individual records; the screening relies on the well depths in the passports, which may themselves be inaccurate (7 wells had a mean level below the passport depth); and two official sources for spring 2025 differed by more than 0.3 m in one third of the records, which shows that new data also need checking.

Practical implications are simple. Monitoring agencies should (i) apply screening rules before data enter the cadastre; (ii) record a dry well with a special code instead of a number; (iii) document every change of the network with its date; and (iv) deepen wells in areas where the water table approaches the well bottom.

# 6. Conclusions

1. Of 80,636 groundwater-level records in an irrigated district of the Fergana Valley, 85.2% passed three simple physical checks; 7.7% of the valid records were censored at the well bottom.
2. Defects were concentrated where the water table was deep: valid records ranged from 96–97% in shallow blocks to 52–55% in deep blocks, and the same relation held across 14 districts (ρ = 0.82).
3. On a screened panel of 79 wells, the water table deepened by 0.037 m yr^−1^ in 2009–2025, mostly as a step after 2016; unscreened data overstated the rate 1.3-fold.
4. Data screening should be a mandatory step before trend analysis and before assessing the performance of drainage systems.

# Statements

**Data availability.** Monitoring data belong to the Andijan regional land reclamation expedition and are available from the author with the expedition's permission.

**Acknowledgements.** \[The author thanks the Andijan regional land reclamation expedition and the Marhamat district land reclamation unit for providing data.\]

**Use of AI tools.** \[Describe here, according to the journal's policy, whether and how AI tools were used in data analysis or manuscript preparation.\]

**Author contributions.** \[To be agreed among the authors.\]

**Conflict of interest.** The authors declare no conflict of interest.

# References

Benjamini, Y., Hochberg, Y., 1995. Controlling the false discovery rate: a practical and powerful approach to multiple testing. Journal of the Royal Statistical Society: Series B 57, 289–300.

Dukhovny, V., Umarov, P., Yakubov, H., Madramootoo, C.A., 2007. Drainage in the Aral Sea Basin. Irrigation and Drainage 56, S91–S100. https://doi.org/10.1002/ird.367

FAO, 2024. Global status of salt-affected soils — Main report. FAO, Rome. https://doi.org/10.4060/cd3044en

Forkutsa, I., Sommer, R., Shirokova, Y.I., et al., 2009. Modeling irrigated cotton with shallow groundwater in the Aral Sea Basin of Uzbekistan. Irrigation Science 27, 331–346. https://doi.org/10.1007/s00271-009-0148-1

Hamed, K.H., Rao, A.R., 1998. A modified Mann-Kendall trend test for autocorrelated data. Journal of Hydrology 204, 182–196. https://doi.org/10.1016/S0022-1694(97)00125-X

Helsel, D.R., 2005. Nondetects and Data Analysis: Statistics for Censored Environmental Data. Wiley, Hoboken.

Helsel, D.R., Hirsch, R.M., 1992. Statistical Methods in Water Resources. Elsevier, Amsterdam.

Ibrakhimov, M., Khamzina, A., Forkutsa, I., et al., 2007. Groundwater table and salinity: spatial and temporal distribution and influence on soil salinization in Khorezm region (Uzbekistan, Aral Sea Basin). Irrigation and Drainage Systems 21, 219–236. https://doi.org/10.1007/s10795-007-9033-3

Karabayev, A., Sirochov, A., 2026. Algorithm for automatic control of the reliability of land reclamation monitoring data. Mashinasozlik ilmiy-texnika jurnali [Machine Building Scientific and Technical Journal] 2, 105–111 (in Uzbek).

Kendall, M.G., 1975. Rank Correlation Methods, 4th ed. Charles Griffin, London.

Kulmatov, R., Alimov, A., Opp, C., 2024. Determination and assessment of the groundwater table and mineralization in irrigated areas (Xojeli district, Republic of Karakalpakstan). BIO Web of Conferences 93, 04014.

Mann, H.B., 1945. Nonparametric tests against trend. Econometrica 13, 245–259. https://doi.org/10.2307/1907187

Okuda, Y., Onishi, J., Omori, K., et al., 2015. Current status and problems of the drainage system in Uzbekistan. Journal of Arid Land Studies 25, 81–84. https://doi.org/10.14976/jals.25.3_81

Pettitt, A.N., 1979. A non-parametric approach to the change-point problem. Journal of the Royal Statistical Society: Series C 28, 126–135. https://doi.org/10.2307/2346729

Sen, P.K., 1968. Estimates of the regression coefficient based on Kendall's tau. Journal of the American Statistical Association 63, 1379–1389. https://doi.org/10.1080/01621459.1968.10480934

World Meteorological Organization, 2008. Guide to Hydrological Practices, Vol. I, 6th ed. WMO-No. 168. WMO, Geneva.
