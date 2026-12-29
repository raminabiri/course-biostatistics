# M16 — Statistical assumptions, alternatives, and study-design-first test selection

## Core thesis

The statistical test follows the **question, estimand, design, independent unit and measurement scale**. A Shapiro–Wilk P-value is not a universal algorithm for choosing Student versus Mann–Whitney.

### Stepwise decision map

| Question and estimand | Data/design | Default modeling family | Check before claiming validity |
|---|---|---|---|
| Estimate one mean | Independent continuous outcome | t confidence interval; consider transformation/robust or bootstrap alternatives | sampling, independence, skew/tails, n, influential observations |
| Compare means, independent arms | Continuous, two groups | Welch t + CI for mean difference | independent units, outliers, within-group distributions |
| Compare paired mean change | Continuous matched pairs | paired t on within-pair differences | correct pairs, shape of differences, missing pairs |
| Compare independent distributions | Ordinal/continuous | rank-sum/permutation approaches matched to the scientific null | distribution shapes; distinguish location shift from stochastic superiority |
| Compare binary event probabilities | Two independent arms | RD/RR/OR with intervals; exact/score methods as appropriate | denominators, sampling, sparse counts, dependencies |
| Compare paired binary results | Pre/post same participants | McNemar family | discordant pair count; not ordinary 2×2 independence |
| Compare three or more independent means | Continuous groups | Welch-type ANOVA or appropriately modeled regression | unequal variances, unequal sample sizes, multiplicity |
| Repeated continuous measurements | Longitudinal participants | mixed model/GEE as indicated by estimand | within-person correlation, time trends, missing data |
| Time to event | Censoring present | survival estimands/Kaplan–Meier/Cox or alternatives | risk set, censoring, proportional hazards if Cox |
| Estimate effect with confounding | Observational | prespecified adjusted model / causal design | DAG, exchangeability, positivity, model misspecification |

These are starting points, not automated endorsements; specific tests are taught in later phases.

## 1. Normality: what is assumed?

In a one-sample small-n t procedure, normality concerns the outcome/errors under the specified model; in a paired t test, it concerns **within-pair differences**, not separate baseline and follow-up distributions. In linear regression inference, inspect residual structure conditional on predictors, independence and heteroskedasticity; a Q-Q graph of all pooled outcomes is not an adequate check.

Shapiro–Wilk tests the null that observations come from a normal population under its calibration assumptions. A significant result indicates incompatibility with that null, not a requirement to discard all parametric methods. A nonsignificant result does not prove normality; at small n the test has limited power and at large n it can detect harmless deviations.

Kolmogorov–Smirnov with fully *prespecified* continuous reference CDF does not have the same calibration as a KS normality test estimating μ and σ from the analyzed sample; a Lilliefors-adjusted procedure is relevant. Anderson–Darling gives relatively more emphasis to tails; interpret calibrated versions carefully.

## 2. Equality of variances

The ordinary two-sample pooled t test assumes equal population variances, while Welch uses an unequal-variance standard error and adjusted degrees of freedom. When the primary estimand is the mean difference, Welch is often a sensible prespecified default. A preliminary Levene P>0.05 does not establish homoscedasticity; routing to pooled versus Welch t solely on Levene's result adds selection to the analysis.

Classical F=(s_A²/s_B²) is sensitive to nonnormality. Levene tests variation around group means; Brown–Forsythe uses deviations from group **medians**, generally more robust to skew/outliers. For normal homoscedastic independent groups, ANOVA on absolute deviations around medians produces Brown–Forsythe's variant. Interpretation should consider n, allocation and data quality; a variance ratio also has scientific meaning independent of hypothesis testing.

Example: SD_A=2, SD_B=6, so variance ratio (larger/smaller)=36/4=9. A naive pooled variance can distort standard errors with unbalanced n. Prefer Welch for a mean contrast rather than deciding exclusively by a variance pretest.

## 3. Outliers are not deletion instructions

Using quartiles Q1 and Q3, IQR=Q3−Q1, Tukey outer screening fences Q1−1.5IQR and Q3+1.5IQR identify values for investigation; they do not prove data corruption. A z-score is unstable when SD itself is affected by outliers. Grubbs' test assumes approximately iid normal data and is formulated to test an extreme value, not justify repetitive deletion until P becomes significant. With many correlated gene features, ordinary single-variable outlier tests do not identify global sample quality.

Audit source records, calibration, units, specimen integrity, biological relevance and prespecified exclusion criteria. Compare results with and without defensible exclusions and report both when helpful. If a valid extreme value exists, robust methods or a justified outcome distribution may be better than removal.

## 4. A concrete design error

A laboratory obtains three qPCR wells per donor from five donors. Analysis of n=15 wells as if independent violates donor-level sampling. The correct number of biological units is five; aggregate technical replicates or fit a suitable hierarchical model. The same issue arises with two eyes per patient, multiple tissues per animal, repeated MIC measurements per isolate and multiple cells per biological sample.

## 5. Reporting example

“Analyses targeted the difference in independent-group means. Groups were examined separately using raw plots and Q-Q diagnostics. We used Welch's two-sample t method a priori rather than conditionally selecting a pooled test after a variance pretest. A high value was verified against its original laboratory record; primary and prespecified sensitivity analyses were reported. The independence unit was donor, not technical well.”

## Sources

- Shapiro SS, Wilk MB. An analysis of variance test for normality. Biometrika (1965). https://doi.org/10.1093/biomet/52.3-4.591
- Brown MB, Forsythe AB. Robust tests for the equality of variances. JASA (1974). https://doi.org/10.1080/01621459.1974.10482955
- Welch BL. The generalization of “Student's” problem when several different population variances are involved. Biometrika (1947). https://doi.org/10.1093/biomet/34.1-2.28
- R Shapiro documentation: https://stat.ethz.ch/R-manual/R-devel/library/stats/html/shapiro.test.html
- SciPy levene: https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.levene.html
- GraphPad statistical guides: https://www.graphpad.com/guides/prism/latest/statistics/
