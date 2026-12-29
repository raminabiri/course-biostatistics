# M17 — Mathematical foundations and worked example (rewrite supplement)

> Status: numerical example independently executed in Python/SciPy; SPSS/Prism/R/Excel application execution not independently verified. Existing lesson files are preserved.

## Research question and estimand
In a hypothetical outpatient sample, is the **population mean wait time** different from 50 minutes? Independent observational units must be patients/visits selected according to a defensible sampling design, not repeated rows assumed independent. Let $\mu=E(X)$ and $\mu_0=50$. Two-sided $H_0:\mu=\mu_0$ versus $H_1:\mu\neq\mu_0$; for a one-sided question specify direction **before** observing results.

## Sampling model and derivation
For IID $X_i\sim N(\mu,\sigma^2)$, $\bar X\sim N(\mu,\sigma^2/n)$, so $Z=(\bar X-\mu)/(\sigma/\sqrt n)\sim N(0,1)$ for **known population $\sigma$**. With $S^2=\sum (X_i-\bar X)^2/(n-1)$, $(n-1)S^2/\sigma^2\sim\chi^2_{n-1}$, independent of $Z$. Their ratio $T=Z/\sqrt{[(n-1)S^2/\sigma^2]/(n-1)}=(\bar X-\mu)/(S/\sqrt n)\sim t_{n-1}$. The denominator's estimation uncertainty creates heavier t tails. Large $n$ alone **does not make the population SD known**.

## Raw synthetic example
Eight wait times (minutes): 47, 50, 51, 53, 55, 56, 59, 61. The data are educational, not patient records. $n=8$, $\sum x_i=432$, $\bar x=54$, $\sum (x_i-54)^2=154$, $s^2=154/7=22$, $s=4.69041576$, $SE=s/\sqrt8=1.65831240$. Thus $t=(54-50)/1.65831240=2.41209076$, $df=7$, two-sided $p=0.04663059$. Two-sided 95% CI for the **population difference from 50** is $4\pm t_{.975,7}\,1.65831240=[0.0787143,7.9212857]$ minutes. The population-mean CI is $[50.0787143,57.9212857]$ minutes. Cohen's one-sample $d=(54-50)/4.69041576=0.85280287$; do not treat this standardized effect as a clinical threshold. At a pre-specified one-sided right-tail test, $p=0.02331530$; post-hoc switching is invalid.

## Model checks and limitations
- Review sampling and clustering independently of any normality test. Eight selected outpatient observations do not automatically represent all clinic hours.
- Examine dotplot and QQ plot; at $n=8$ normality cannot be conclusively certified by a nonsignificant Shapiro–Wilk test.
- Outliers should be checked against raw records and domain plausibility before any exclusion. Robust or resampling alternatives may target different estimands and require their own assumptions.
- A small p-value is not the probability that the null is true. Do not equate significance with an important wait-time reduction; this is a single-sample comparison, not a causal estimate.

## Reproducible calculation
```python
import numpy as np
from scipy import stats
x = np.array([47, 50, 51, 53, 55, 56, 59, 61], dtype=float)
reference = 50.
out = stats.ttest_1samp(x, popmean=reference)
difference = x.mean() - reference
se = stats.sem(x)
ci_difference = stats.t.interval(.95, df=len(x)-1, loc=difference, scale=se)
print(dict(n=len(x), mean=x.mean(), sd=x.std(ddof=1),
           difference=difference, t=out.statistic, df=out.df,
           p_two_sided=out.pvalue, ci_difference=ci_difference))
```
```r
x <- c(47, 50, 51, 53, 55, 56, 59, 61)
result <- t.test(x, mu = 50, alternative = "two.sided")
print(result)
```
R example is documented but **not independently run** here. Excel sample values in A2:A9: `=AVERAGE(A2:A9)`, `=STDEV.S(A2:A9)`, `=(AVERAGE(A2:A9)-50)/(STDEV.S(A2:A9)/SQRT(COUNT(A2:A9)))`; if the t is in C2, `=T.DIST.2T(ABS(C2),COUNT(A2:A9)-1)`. The spreadsheet has **not** been run in Microsoft Excel. In IBM SPSS, use Analyze > Compare Means > One-Sample T Test, set Test Value 50; in Prism use a Column table and its one-sample t test. These are documented routes, not claimed executed sessions.

## Reporting template
“In eight independently sampled hypothetical visits, mean waiting time was 54.0 minutes (SD 4.69). Compared with the prespecified 50-minute standard, the estimated mean difference was 4.00 minutes (95% CI 0.079 to 7.921); one-sample t(7)=2.412, two-sided p=0.0466. Generalizability and clinical importance were not established.”

## Reference URLs
- SciPy official API: https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.ttest_1samp.html
- R stats t.test documentation: https://stat.ethz.ch/R-manual/R-devel/library/stats/html/t.test.html
- IBM SPSS one-sample t: https://www.ibm.com/docs/en/spss-statistics/32.0.0?topic=tests-one-sample-t-test
- GraphPad one-sample t: https://www.graphpad.com/quickcalcs/onesamplet1/
