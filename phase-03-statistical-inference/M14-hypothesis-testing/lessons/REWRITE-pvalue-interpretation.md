# M14 — Hypothesis tests, design-dependent P-values, and false interpretations

## Learning goals

Specify an estimand, null and alternative models, tail direction, type-I error, type-II error, test statistic, reference distribution, and a clinically interpretable alternative. Derive the statistic manually, then relate the test to its confidence interval. This chapter is an editorial extension, not a replacement for existing lessons.

## 1. Evidence is not a binary property

Suppose an assay is benchmarked against μ₀=50, with n=25 independent runs, mean 54 and s=10. Define H₀: μ=50 and a two-sided H₁: μ≠50 **before** observing results. The standard error is 10/√25=2. Compute t=(54−50)/2=2, df=24. Under the null model the two-sided P-value is P(|T₂₄|≥2)≈0.0569. At a prespecified α=0.05, do not reject H₀. However a result P=0.0569 is not qualitatively different evidence from P=0.049, and it is not evidence that μ=50.

The same data with a *prespecified* directional alternative H₁: μ>50 have a right-tail P≈0.02845. Switching tails after seeing the sign is selective analysis. If the outcome goes in the unexpected direction, a one-sided test planned in the other direction cannot be treated as positive evidence for that unexpected effect.

## 2. What does P mean?

A P-value measures the probability, **assuming the null model and the test assumptions**, of a test statistic at least as incompatible with that model as the observed statistic, for the specified tail ordering. It is not:

- the probability H₀ is true;
- the chance that the published finding is false;
- the probability of “results due to chance alone”;
- an effect size or measure of biological importance;
- the chance the result would replicate.

Its calibration also depends on the specified design: stopping rules, multiplicity, measurement reliability, model assumptions, missingness and selection can influence validity.

## 3. Error rates, power and the decision context

Type-I error is rejection when H₀ is true; a level-α procedure controls this probability over the intended repeated-sampling experiment. Type-II error β(θ) is failing to reject under a specific non-null θ, and power is 1−β(θ). There is **no single power** independent of the assumed true effect, variance, sample size, test direction and α. Choosing α=0.01 rather than 0.05 generally reduces type-I error but can reduce power for the same design. A post hoc computation using the observed effect and observed P provides little additional information; evaluate precision and clinically relevant effects instead.

## 4. Link confidence intervals to tests

For a two-sided t-test at α=0.05, the corresponding 95% CI for μ−50 is 4 ±2.0639×2=[−0.128,8.128]. Since zero lies in the interval, H₀ is not rejected at 0.05. This equivalence presumes the same model, estimator and test inversion; it does not automatically hold between mismatched procedures (e.g. comparing a rank-test P to an ordinary mean CI). The CI makes the range of compatible effect sizes visible.

## 5. Clinical importance versus statistical significance

Suppose a new intensive-care intervention reduces an adverse-event probability by 0.2 percentage points, 95% CI [0.1,0.3] percentage points, P<0.001 in an enormous study. The small P does not establish a meaningful benefit once harms, costs and a prespecified minimal important difference (MID) are assessed. Conversely, an effect estimate of 5 percentage points with CI [−1,11] may be clinically important yet imprecise. The correct interpretation is that the study cannot settle benefit versus no benefit; it is not “no effect.”

A non-significant superiority test **cannot** establish equivalence or noninferiority. Equivalence requires a clinically justified margin and a suitable prespecified procedure such as two one-sided tests (TOST); noninferiority similarly requires a prespecified margin, direction and estimand. See dedicated treatment in M29.

## 6. Manual one-sample example with all reporting fields

Synthetic hospital waiting-time sample n=25, mean=54, SD=10, reference=50:
- Population target: mean waiting time among independently sampled patients meeting eligibility criteria.
- H₀ μ=50, H₁ μ≠50; two-sided α=0.05 defined before analysis.
- Test: one-sample Student t under independent normal sampling (or reasonable robustness assessment).
- Formula: t=(54−50)/(10/√25)=2.00; df=24.
- P=0.0569 two-sided; 95% CI for difference [−0.13,8.13] minutes.
- Effect: raw difference +4 minutes, optionally standardized against SD=10 as d=0.40, explicitly naming the denominator.
- Power: not determined by the observed summary alone without an assumed clinically relevant alternative and a chosen planning model.
- Reporting: “The sample mean was 54 minutes (SD 10; n=25), 4 minutes above the prespecified reference (95% CI for the difference −0.13 to 8.13; t(24)=2.00, two-sided P=0.0569). The interval does not exclude either a negligible difference or a clinically relevant increase.”

## 7. Advanced cautions

Under dependence, a naive t standard error is miscalibrated. Multiple outcomes and repeated looks at results inflate familywise false-positive risk if ignored. Missing-not-at-random outcomes can bias even a carefully computed P. Selection of the most extreme subgroup can invalidate the unadjusted interval. P-values do not correct confounding in observational studies and cannot establish causation.

## Selected sources

- Wasserstein RL, Lazar NA. The ASA's Statement on p-Values: Context, Process, and Purpose (2016). https://doi.org/10.1080/00031305.2016.1154108
- Greenland S et al. Statistical tests, P values, confidence intervals, and power: a guide to misinterpretations. Eur J Epidemiol (2016). https://doi.org/10.1007/s10654-016-0149-3
- Amrhein V, Greenland S, McShane B. Scientists rise up against statistical significance. Nature (2019). https://doi.org/10.1038/d41586-019-00857-9
- R one-sample t-test manual: https://stat.ethz.ch/R-manual/R-devel/library/stats/html/t.test.html
- SciPy ttest_1samp manual: https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.ttest_1samp.html
