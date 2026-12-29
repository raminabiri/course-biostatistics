# M15 — Effect sizes, uncertainty, planning power and clinical relevance

## 1. First report the estimand in its natural unit

If the average biomarker is 54 U/L in arm A and 50 U/L in arm B, Δ̂=A−B=4 U/L. “A four-unit increase” is interpretable only if we understand the assay calibration, baseline variability, biological thresholds and clinical consequences. Never replace the raw difference by Cohen's d without explaining the scale.

For two independent groups with equal-variance standardization:
\[s_p=\sqrt{\frac{(n_A-1)s_A^2+(n_B-1)s_B^2}{n_A+n_B-2}},\quad d=\frac{\bar x_A-\bar x_B}{s_p}.\]
If both n=20, means 54 and 50, and s_A=s_B=8, then s_p=8, d=0.5. Hedges' correction (small sample normal-model approximation) g≈J(df)d, where df=38 and J(df)≈1−3/(4df−1)=0.98013; g≈0.4901. The underlying effect-size CI is not calculated by simply dividing a mean-difference CI by a fixed known SD because the denominator is estimated. Noncentral t inversion or validated software is preferred.

Paired data require an explicit definition: d_z=mean(D)/SD(D), while alternative paired standardizations use different denominators. A meta-analysis must align definitions before pooling.

## 2. Relative and absolute effects answer different questions

For 30/100 events in exposed and 20/100 in unexposed:
- Risk difference 0.30−0.20=0.10 (10 percentage points);
- Risk ratio 0.30/0.20=1.5;
- Odds ratio (30/70)/(20/80)=12/7≈1.714.
RR and OR are not interchangeable, especially for common events. For preventive treatment with events 15/100 vs 25/100, absolute risk reduction 0.10, NNT=1/0.10=10 for the **specified horizon** and setting. If the risk difference CI crosses zero, the reciprocal CI becomes problematic; do not make a falsely precise NNT interval.

## 3. Power depends on a specified alternative

For balanced independent normal groups with a common SD σ and a hypothesized difference Δ*, standardized effect d*=Δ*/σ. At α=0.05 and desired power 0.80, a normal approximation yields per-group n≈2(z_0.975+z_0.8)²/(d*)². If d*=0.5: 2(1.95996+0.84162)²/0.25≈62.8, so ~63 per group by the approximation, before noncentral-t adjustment, attrition, clustering or unequal allocation. Do **not** claim the final exact sample size from this shortcut. Use R `power.t.test` with `type="two.sample"` or a validated noncentral-t solver and round up.

Under a cluster-randomized design, a simple equal-cluster-size design-effect approximation is DEFF=1+(m−1)ICC, where m is observations per cluster. If m=10 and ICC=0.05, DEFF=1.45, so individual-level nominal sample sizes must be inflated and cluster count/power modeled carefully. Merely adding 45% persons cannot replace full cluster-level design planning.

## 4. Critique: observed power and standardized effect labels

Post hoc “observed power” computed from the observed P and estimate is a transform of the same evidence and should not be used to decide whether non-significance reflects an absence of an effect. For interpretation report uncertainty and a clinically justified magnitude. Cohen's heuristic labels small/medium/large are not clinical thresholds, and interpretation varies by discipline and endpoint.

## 5. Full reporting example

“A total of 20 measurements per independent group yielded a mean difference of 4.0 U/L (A−B), pooled SD 8.0 U/L and Cohen's d=0.50 (Hedges' g approximately 0.49). The direction of benefit depends on the biomarker; a confidence interval and a prespecified clinical decision threshold are necessary before drawing a therapeutic conclusion.”

## Sources

- Hedges LV. Distribution theory for Glass's estimator of effect size and related estimators. J Educ Stat (1981). https://doi.org/10.3102/10769986006002107
- Cohen J. A power primer. Psychological Bulletin (1992). https://doi.org/10.1037/0033-2909.112.1.155
- Lakens D. Calculating and reporting effect sizes to facilitate cumulative science (2013). https://doi.org/10.3389/fpsyg.2013.00863
- R power.t.test: https://stat.ethz.ch/R-manual/R-devel/library/stats/html/power.t.test.html
- statsmodels TTestIndPower: https://www.statsmodels.org/stable/generated/statsmodels.stats.power.TTestIndPower.html
