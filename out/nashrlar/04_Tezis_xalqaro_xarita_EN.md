---
title: "Kriged groundwater-depth maps hide shallow water tables: a probability-based alternative for reclamation assessment"
subtitle: "Draft conference paper — for the author's revision before submission"
---

**Abdumutalib Sirochov^1^**, \[co-authors to be agreed\]

^1^ Andijan Institute of Agriculture and Agrotechnologies, Andijan, Uzbekistan; \[e-mail\]

**Abstract.** Maps of groundwater depth interpolated by kriging are widely used to assess the reclamation status of irrigated land. We examined how well such maps represent shallow water tables in Marhamat district (Andijan region, Uzbekistan), using screened July–August levels for 2019–2025 at 161 observation wells. Neighbouring wells differed strongly: the variogram at 0.5–1.0 km already reached about 60% of the total variance. Ordinary kriging reduced the cross-validation error by only 13% compared with the district mean (0.78 vs 0.90 m for annual levels). In summer, the water table was shallower than the critical depth of 1.5 m in 24% of wells, but in only 0.4% of the kriged map area; in leave-one-out tests kriging did not predict any well as shallower than 1.5 m. We therefore mapped the probability that the summer level is shallower than 1.5 m. Blocks where this probability exceeded 0.3 over 44–66% of the area were the same under all thresholds and kriging variants tested. Increasing the network beyond about 90 wells (spacing about 800 m) did not improve map accuracy.

**Keywords:** groundwater depth; kriging; probability map; critical depth; monitoring network design; Uzbekistan

# Introduction

Kriging is the standard method for mapping groundwater depth because it gives an estimate and its error at every point (Goovaerts, 1997; Webster and Oliver, 2007). For reclamation, however, the question is not the average depth but where the water table becomes shallower than a critical depth at which salts rise to the surface by capillary flow; in Uzbekistan about 1.5 m is commonly used (Ibrakhimov et al., 2007). Kriging smooths the field, so extremes are lost (Isaaks and Srivastava, 1989), and its advantage over simpler methods depends on sampling density (Li and Heap, 2011). We asked how strongly this affects the assessment of shallow water tables and whether a probability map is a better tool.

# Data and methods

Groundwater levels from the district network were screened for constant values, unit errors and network changes. For each well, the mean annual level and the mean July–August level for 2019–2025 were computed (162 and 161 wells; median spacing 608 m). Empirical variograms were fitted with spherical, exponential and Gaussian models; accuracy was assessed by leave-one-out cross-validation (ME, RMSE, RMSSE). Ordinary kriging was compared with universal kriging, regression kriging with drainage-network covariates, nearest-well values and the district mean. The probability of a summer level shallower than 1.5 m was computed in every cell from the kriging estimate and its standard error. Sensitivity was tested for critical depths of 2.0 and 2.5 m, for kriging of log-transformed levels and for indicator kriging. The effect of network density was assessed by repeatedly thinning the network (40 repetitions) and predicting 34 hold-out wells.

# Results

Neighbouring wells were weakly similar: at 0.5–1.0 km the semivariance was 0.47–0.48 m², about 60% of the total variance (0.80 m²). Ordinary kriging gave a cross-validation RMSE of 0.78 m against 0.90 m for the district mean, a gain of only 13%; adding a regional trend or drainage-network covariates changed the error by no more than 0.01 m. The nearest-well value was worse than the district mean (1.00 m), i.e. a single well does not represent the surrounding field.

Smoothing strongly reduced the shallow area. In summer, 39 of 161 wells (24%) had a water table shallower than 1.5 m (21–25% after spatial declustering), while the kriged map showed such depths in only 0.4% of the area. In leave-one-out tests kriging did not predict any of the 161 wells as shallower than 1.5 m. The underestimation is therefore a property of the method, not of well placement.

The probability map identified three blocks — Mash'al, Z.M. Bobur and Istiqlol — where the probability of a summer level shallower than 1.5 m exceeded 0.3 over 66%, 48% and 44% of the area; in the other blocks it was 0–25%. The percentages depended on the threshold (with 2.0 m, 54% of wells and 71% of the district), and indicator kriging gave about half the area (18% vs 34%), but the same three blocks ranked first in all variants.

In the thinning experiment, the error fell to 0.79 m when the network reached about 90 wells (median spacing about 810 m) and did not decrease further (0.78–0.80 m with 109–128 wells).

# Conclusions

1. Where neighbouring wells differ strongly, kriged depth maps underestimate the area of shallow water tables by an order of magnitude and should not be used alone to assess reclamation status.
2. A map of the probability that the summer level is shallower than the critical depth ranks areas consistently across thresholds and methods and is a better basis for prioritising drainage work.
3. Adding wells uniformly beyond about 90 does not improve the map; new wells should be placed where they answer a specific question, such as near collectors scheduled for repair or in high-probability areas.

**Acknowledgements.** \[Andijan regional land reclamation expedition, for data.\]

**Use of AI tools.** \[To be completed according to the conference policy.\]

# References

Goovaerts, P., 1997. Geostatistics for Natural Resources Evaluation. Oxford University Press, New York.

Ibrakhimov, M., Khamzina, A., Forkutsa, I., et al., 2007. Groundwater table and salinity: spatial and temporal distribution and influence on soil salinization in Khorezm region (Uzbekistan, Aral Sea Basin). Irrigation and Drainage Systems 21, 219–236. https://doi.org/10.1007/s10795-007-9033-3

Isaaks, E.H., Srivastava, R.M., 1989. An Introduction to Applied Geostatistics. Oxford University Press, New York.

Li, J., Heap, A.D., 2011. A review of comparative studies of spatial interpolation methods in environmental sciences: performance and impact factors. Ecological Informatics 6, 228–241. https://doi.org/10.1016/j.ecoinf.2010.12.003

Webster, R., Oliver, M.A., 2007. Geostatistics for Environmental Scientists, 2nd ed. Wiley, Chichester.
