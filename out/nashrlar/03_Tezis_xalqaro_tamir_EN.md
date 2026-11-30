---
title: "Can routine groundwater monitoring detect the effect of collector repair? Evidence from an irrigated district in the Fergana Valley"
subtitle: "Draft conference paper — for the author's revision before submission"
---

**Abdumutalib Sirochov^1^**, \[co-authors to be agreed\]

^1^ Andijan Institute of Agriculture and Agrotechnologies, Andijan, Uzbekistan; \[e-mail\]

**Abstract.** Repair of open collectors is usually reported as kilometres cleaned and money spent, not as a change in groundwater level. We tested whether routine monitoring data can show the effect of collector repair on the water table. In Marhamat district (Andijan region, Uzbekistan), 36 observation wells within 300 m of 28 repaired collectors were compared with 45 wells more than 600 m from any collector, using screened decadal records for 2009–2025 (858 well-years) and a two-way fixed-effects difference-in-differences model. After repair, the water table near repaired collectors did not deepen relative to distant wells (−0.14 m; 95% CI −0.34 to +0.06 m). A placebo test was close to zero (+0.02 m), and there was no difference before repair (p = 0.29). With the present network, an effect of 0.20 m would be detected with a probability of only 0.47; about 95 wells near repaired collectors would be needed. Monitoring networks should be planned together with repair programmes.

**Keywords:** collector-drainage network; repair; groundwater level; difference-in-differences; statistical power; Uzbekistan

# Introduction

Most collector-drainage networks in the Aral Sea Basin were built in the 1950s–1980s and need regular cleaning and repair (Dukhovny et al., 2007; Okuda et al., 2015). In Marhamat district, all 90 state collectors were repaired in 2010–2020, and 55 of them in 2016–2018. The outcome of such programmes is reported as the volume of work, while their effect on the groundwater regime is not measured. A simple before-and-after comparison is not enough, because water supply, weather and irrigation also change between years. We therefore compared changes near repaired collectors with changes at wells far from collectors, a design known as difference-in-differences (Angrist and Pischke, 2009).

# Data and methods

Decadal groundwater-level records from the district monitoring network were screened for within-year constant values, unit errors and network changes; years without independent observations (2010, 2013, 2017) were excluded. The cadastre gives the year of the last repair of each collector; the collectors were located on a georeferenced map. Wells within 300 m of a repaired collector formed the treated group (36 wells, 28 collectors), and wells more than 600 m from any collector formed the comparison group (45 wells). The annual mean level h~it~ of well *i* in year *t* was modelled as

h~it~ = α~i~ + γ~t~ + β D~it~ + ε~it~,

where α~i~ is a well effect, γ~t~ a year effect and D~it~ equals 1 after repair. Standard errors were clustered by well. Robustness checks included summer (July–August) levels, a placebo repair three years earlier, an event-study specification and estimators for staggered treatment timing (Callaway and Sant'Anna, 2021; Borusyak et al., 2024). Statistical power was estimated by resampling the observed well series 1,000 times with an added effect.

# Results

The main estimate was −0.14 m (95% CI −0.34 to +0.06 m; p = 0.16; 858 well-years): the water table near repaired collectors did not deepen relative to distant wells. Results for summer levels (−0.13 m) and for the seasonal rise (+0.03 m) were similar. Before repair, the two groups did not differ (joint test p = 0.29), which supports the main assumption of the design. The placebo estimate was +0.02 m (95% CI −0.09 to +0.13 m), so the method does not create an effect where none exists.

Some estimators for staggered timing gave significant negative values (−0.16 to −0.31 m), i.e. the water table near repaired collectors became relatively shallower. We do not interpret this as an effect of repair: after 2018 the water table deepened faster far from collectors (median 6.3 vs 1.8 cm yr^−1^), which shifts all estimates downwards. For the same reason a positive effect of about 0.2 m cannot be fully excluded.

The power analysis explains why the effect is hard to see. The standard error of the main estimate was 0.10 m, so the smallest effect detectable with 80% probability is about 0.28 m. With the present network, an effect of 0.30 m would be detected with probability 0.82, an effect of 0.20 m with probability 0.47, and an effect of 0.10 m practically never. About 95 wells near repaired collectors would be needed to detect 0.20 m reliably.

# Conclusions

1. Routine monitoring data did not show a deepening of the water table after collector repair; this reflects the limits of the monitoring network rather than proof that repair is ineffective.
2. Regional deepening that is stronger far from collectors biases simple comparisons and must be considered when repair effects are evaluated.
3. To measure repair effects, monitoring should be planned together with repair programmes: paired wells near and far from repaired collectors, repairs carried out in stages, and a repair log recording date, section and type of work.

**Acknowledgements.** \[Andijan regional land reclamation expedition, for data.\]

**Use of AI tools.** \[To be completed according to the conference policy.\]

# References

Angrist, J.D., Pischke, J.-S., 2009. Mostly Harmless Econometrics: An Empiricist's Companion. Princeton University Press, Princeton.

Borusyak, K., Jaravel, X., Spiess, J., 2024. Revisiting event-study designs: robust and efficient estimation. Review of Economic Studies 91, 3253–3285. https://doi.org/10.1093/restud/rdae007

Callaway, B., Sant'Anna, P.H.C., 2021. Difference-in-differences with multiple time periods. Journal of Econometrics 225, 200–230. https://doi.org/10.1016/j.jeconom.2020.12.001

Dukhovny, V., Umarov, P., Yakubov, H., Madramootoo, C.A., 2007. Drainage in the Aral Sea Basin. Irrigation and Drainage 56, S91–S100. https://doi.org/10.1002/ird.367

Okuda, Y., Onishi, J., Omori, K., et al., 2015. Current status and problems of the drainage system in Uzbekistan. Journal of Arid Land Studies 25, 81–84. https://doi.org/10.14976/jals.25.3_81
