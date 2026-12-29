# M13 — Estimation, confidence intervals, and the estimand

## Learning contract

Starting from an independent sampling model, the learner should derive point and interval estimators for a mean, one proportion, independent and paired differences, explain coverage, and identify when conventional intervals fail. This supplementary chapter does **not** replace the existing L1–L3 material or certify their exercise banks.

## 1. What are we estimating?

The **estimand** is a well-defined population quantity (e.g., difference in mean log2 gene expression between randomized arms at day 7). The **estimator** is a rule that maps observed data to a number. The **estimate** is the number observed for one dataset. The distinction matters because a precise estimate of the wrong quantity is not useful. Define the target population, outcome, measurement scale, time point, intervention contrast, missing-data strategy, and unit of independence.

### Bias, sampling variance, and mean squared error

For estimator T of θ, Bias(T)=E(T)−θ and MSE(T)=Var(T)+Bias(T)². If X_i are iid with E(X_i)=μ and Var(X_i)=σ², then E(X̄)=μ and Var(X̄)=σ²/n because the independent covariances vanish. Replace σ by sample s for SE(X̄)=s/√n. Independence is a modeling claim, not established by distinct row identifiers. Twelve wells from two donors are not twelve biological replicates.

## 2. Derive a one-sample t interval

If X_i are independent normal measurements with common μ and σ², (X̄−μ)/(s/√n) follows t_(n−1). The pivotal probability P(−t*. ≤ (X̄−μ)/SE ≤ t*)=0.95 leads algebraically to

\[ CI_{95\%}(\mu)=\bar X \pm t_{0.975,n-1}\,s/\sqrt n.\]

Worked case: n=25, sample mean 50 minutes, s=10 minutes. SE=10/5=2; df=24; t*=2.0639; margin=4.1278; CI=[45.8722,54.1278] minutes. This is a confidence interval for the **population mean**, not a prediction interval for a future patient. The 95% describes repeated procedure coverage under the assumptions. After observing the data, the interval and fixed frequentist parameter are not random.

For a new independent observation from the same normal population, a prediction interval uses s√(1+1/n) rather than s/√n. At n=25, the half-width is approximately 2.0639×10×√1.04=21.05 minutes, far wider than the mean CI. If the waiting-time distribution is heavily right-skewed, both intervals may be poor without a more suitable model.

## 3. Proportions: why the Wald interval is fragile

For X~Binomial(n,p), p̂=X/n. The textbook Wald CI p̂±z√[p̂(1−p̂)/n] can be too narrow, may extend beyond [0,1], and collapses to zero width when X=0. The Wilson score interval inverts the score test and is generally preferable for teaching small/moderate samples:

\[ c=\frac{\hat p+z^2/(2n)}{1+z^2/n},\quad
 h=\frac{z}{1+z^2/n}\sqrt{\frac{\hat p(1-\hat p)}n+\frac{z^2}{4n^2}},\quad CI=[c-h,c+h].\]

For 2 positives among 20 independent specimens, p̂=0.10; with z=1.959964, c≈0.1645 and h≈0.1366, Wilson CI≈[0.0279,0.3010]. Interpret as an interval for population detection probability under a binomial sampling assumption, not the probability that a given patient's test is positive. Clopper–Pearson inverts exact binomial tails and is generally conservative. Jeffreys intervals use a beta posterior and must be clearly labeled Bayesian if presented as credible intervals.

## 4. Two independent means

Define Δ=μ_A−μ_B and Δ̂=X̄_A−X̄_B. Without assuming equal population variances, Welch's interval uses SE=√(s_A²/n_A+s_B²/n_B) and Satterthwaite df

\[ \nu=\frac{(s_A^2/n_A+s_B^2/n_B)^2}{(s_A^2/n_A)^2/(n_A-1)+(s_B^2/n_B)^2/(n_B-1)}.\]

Example: n_A=20, X̄_A=41, s_A=7; n_B=25, X̄_B=38, s_B=9. Δ̂=3; SE=√(49/20+81/25)=√5.69=2.38537; ν≈42.98. With t*≈2.017, CI approximately [−1.81,7.81]. This interval is consistent with small negative as well as appreciable positive differences; it does not establish zero effect.

For a **paired** design, analyze within-pair differences D_i=A_i−B_i: Δ̂=D̄, SE=s_D/√n, df=n−1. Ignoring pairing loses the correlation structure; treating repeated measurements as independent understates uncertainty in other designs.

## 5. Two proportions

Risk difference RD=p_A−p_B, risk ratio RR=p_A/p_B, and odds ratio OR=[p_A/(1−p_A)]/[p_B/(1−p_B)] answer different questions. For independent groups, an approximate RD SE is √[p̂_A(1−p̂_A)/n_A+p̂_B(1−p̂_B)/n_B]; Wald difference intervals can have poor coverage near boundaries. Favor Newcombe's Wilson-based interval for RD and appropriately constructed log-scale or score-based intervals for RR/OR. Report follow-up horizon, denominators, event definition, and whether units were randomized or clustered. For zero cells, do not insert an arbitrary continuity correction without disclosing its influence.

## 6. Five recurring conceptual failures

1. A 95% CI is not a 95% probability statement about a fixed parameter under frequentist inference.
2. A CI covering zero does not establish exact equality or clinically negligible effect.
3. Two individual 95% CIs overlapping does not by itself determine the P-value for their difference.
4. A 95% CI is not guaranteed to contain 95% of individual observations.
5. The nominal coverage is conditional on validity of the sampling design, error structure and preplanned analysis; selection and multiplicity can invalidate it.

## Expert-level case

In a CRISPR experiment, six independent donors each contribute three technical wells. The estimand is a population donor-level mean paired contrast. There are six independent donor units. Average technical wells within each donor and compute six paired differences; a naive n=18 test on wells is pseudoreplication. When donor and batch effects require modeling, use an appropriately specified mixed model with diagnostic checks rather than applying a t-test blindly.

## Research reporting template

“Among 20 independent treated and 25 independent control observations, mean outcome differed by 3.0 units (treated minus control; Welch 95% CI −1.81 to 7.81). The interval is too wide to rule out either a modest benefit or a meaningful detriment; the clinical decision threshold was prespecified at 2 units.” This is a synthetic teaching dataset; never describe it as a clinical trial.

## Cross-method documentation

- Wilson EB. Probable inference, the law of succession, and statistical inference. JASA (1927). DOI: https://doi.org/10.1080/01621459.1927.10502953
- Agresti A, Coull BA. Approximate is better than “exact” for interval estimation of binomial proportions. The American Statistician (1998). DOI: https://doi.org/10.1080/00031305.1998.10480550
- Newcombe RG. Interval estimation for the difference between independent proportions. Statistics in Medicine (1998). DOI: https://doi.org/10.1002/(SICI)1097-0258(19980430)17:8%3C873::AID-SIM779%3E3.0.CO;2-I
- R stats documentation: https://stat.ethz.ch/R-manual/R-devel/library/stats/html/t.test.html
- SciPy ttest_ind: https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.ttest_ind.html
